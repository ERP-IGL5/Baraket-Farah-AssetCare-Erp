"""Vérification autonome du jeu fictif AssetCare. Exécuter depuis le dépôt : python scripts/verifier_donnees.py
Option : --ref "YYYY-MM-DD HH:MM:SS" (par défaut : date la plus récente du jeu)."""
from __future__ import annotations
from pathlib import Path
import argparse, csv, collections, datetime as dt
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'powerbi' / 'donnees'
FMT = '%Y-%m-%d %H:%M:%S'

def load(name):
    with (DATA/name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def check_unique(rows, field):
    keys = [r[field] for r in rows]
    assert all(keys), f'{field} : clé vide'
    assert len(keys) == len(set(keys)), f'{field} : clé dupliquée'
    return set(keys)

def parse(v):
    return dt.datetime.strptime(v, FMT) if v else None

ap = argparse.ArgumentParser()
ap.add_argument('--ref', help='date de référence « maintenant »')
args = ap.parse_args()

u, a, t, i, h = [load(f) for f in ('utilisateurs.csv','equipements.csv','tickets.csv','interventions.csv','historique_statuts.csv')]
uid, aid, tid, iid, hid = [check_unique(rows,key) for rows,key in [(u,'UserID'),(a,'AssetID'),(t,'TicketID'),(i,'InterventionID'),(h,'EventID')]]
roles = {x['UserID']:x['Role'] for x in u}
assert set(roles.values()) == {'EMPLOYE','TECHNICIEN','RESPONSABLE_IT'}
owner = {x['AssetID']:x['AssignedUserID'] for x in a}
for row in a:
    assert row['AssignedUserID'] in uid
    assert roles[row['AssignedUserID']] == 'EMPLOYE'
    assert row['Condition'] in {'Actif','En réparation'}, 'Condition équipement hors valeurs (D10)'
allowed={'Brouillon',"En attente d'approbation",'Refusé','Approuvé','Affecté','En cours','Résolu','Clôturé'}
# Machine d'états (docs/03) : transitions autorisées
transitions={('','Brouillon'),('Brouillon',"En attente d'approbation"),("En attente d'approbation",'Approuvé'),
             ("En attente d'approbation",'Refusé'),('Approuvé','Affecté'),('Affecté','En cours'),
             ('En cours','Résolu'),('Résolu','Clôturé')}
statuses=collections.Counter()
for x in t:
    statuses[x['Status']]+=1
    assert x['Status'] in allowed
    assert x['Priority'] in {'Basse','Normale','Haute'}
    assert x['AssetID'] in aid
    assert x['RequesterID'] in uid and roles[x['RequesterID']]=='EMPLOYE'
    assert x['RequesterID']==owner[x['AssetID']], 'Demandeur différent du propriétaire dans le jeu fictif'
    assert x['ApproverID']=='' or roles[x['ApproverID']]=='RESPONSABLE_IT'
    assert x['AssignedTechnicianID']=='' or roles[x['AssignedTechnicianID']]=='TECHNICIEN'
    if x['Status'] in {'Affecté','En cours','Résolu','Clôturé'}: assert x['AssignedTechnicianID']
    if x['Status'] in {'Résolu','Clôturé'}: assert x['ResolvedAt']
    if x['Status']=='Clôturé': assert x['ClosedAt']
    if x['Status']=='Refusé': assert x['RefusalReason'] and x['ApproverID']
    if x['Status']!='Brouillon': assert x['SubmittedAt']
    times=[parse(x[k]) for k in ('CreatedAt','SubmittedAt','ApprovedAt','AssignedAt','ResolvedAt','ClosedAt')]
    assert all(y>=times[0] for y in times if y)
    assert all(times[k]<=times[k+1] for k in range(len(times)-1) if times[k] and times[k+1])
ticket_tech={x['TicketID']:x['AssignedTechnicianID'] for x in t}
ticket_status={x['TicketID']:x['Status'] for x in t}
for x in i:
    assert x['TicketID'] in tid
    assert x['TechnicianID'] in uid and roles[x['TechnicianID']]=='TECHNICIEN'
    assert ticket_tech[x['TicketID']]==x['TechnicianID']
    assert parse(x['StartedAt'])
    if x['FinishedAt']: assert parse(x['FinishedAt'])>=parse(x['StartedAt'])
    assert float(x['CostDT'])>=0
# Chaque ticket En cours/Résolu/Clôturé a une intervention ; l'état de l'équipement suit le ticket (D10)
with_int={x['TicketID'] for x in i}
for x in t:
    if x['Status'] in {'En cours','Résolu','Clôturé'}: assert x['TicketID'] in with_int, f"{x['TicketID']} sans intervention"
cond={x['AssetID']:x['Condition'] for x in a}
en_cours={x['AssetID'] for x in t if x['Status']=='En cours'}
for aid_, c in cond.items():
    assert (c=='En réparation')==(aid_ in en_cours), f'{aid_} : état équipement incohérent avec ses tickets (D10)'
# Historique : transitions valides, ordonnées, et dernier état = statut courant du ticket
by_ticket=collections.defaultdict(list)
for x in h:
    assert x['TicketID'] in tid and x['ActorID'] in uid
    assert x['NewStatus'] in allowed and parse(x['ChangedAt'])
    assert (x['OldStatus'],x['NewStatus']) in transitions, f"transition interdite {x['OldStatus']}→{x['NewStatus']}"
    by_ticket[x['TicketID']].append(x)
for k, evs in by_ticket.items():
    evs.sort(key=lambda e: e['ChangedAt'])
    assert evs[0]['OldStatus']=='' and evs[0]['NewStatus']=='Brouillon'
    assert all(evs[n]['NewStatus']==evs[n+1]['OldStatus'] for n in range(len(evs)-1)), f'{k} : chaîne d\'états rompue'
    assert evs[-1]['NewStatus']==ticket_status[k], f'{k} : historique ≠ statut courant'
assert set(by_ticket)==tid, 'ticket sans historique'
# Cas de test de la relance (T08 / MET-07) : au moins un ticket Haute en attente depuis plus de 24 h
all_times=[parse(v) for r in (t,i,h) for x in r for v in x.values() if v and v[:2]=='20' and len(v)==19]
ref=dt.datetime.strptime(args.ref,FMT) if args.ref else max(all_times)
assert all(x<=ref+dt.timedelta(seconds=1) for x in all_times), 'date postérieure à la référence'
late=[x['TicketID'] for x in t if x['Status']=="En attente d'approbation" and x['Priority']=='Haute'
      and ref-parse(x['SubmittedAt'])>dt.timedelta(hours=24)]
assert late, 'aucun ticket Haute en attente > 24 h : T08 / MET-07 non testables'
print('VALIDATION OK : jeu de données synthétique AssetCare')
print(f'{len(u)} utilisateurs | {len(a)} équipements | {len(t)} tickets | {len(i)} interventions | {len(h)} événements')
print('Statuts : ' + ', '.join(f'{k}: {v}' for k,v in sorted(statuses.items())))
print('Tickets terminés :', statuses['Résolu']+statuses['Clôturé'])
print('Coût interventions terminées : {:.2f} DT'.format(sum(float(x['CostDT']) for x in i if x['FinishedAt'])))
print('Tickets de test de la relance (Haute, en attente > 24 h) :', ', '.join(late))
