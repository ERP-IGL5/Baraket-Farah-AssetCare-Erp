"""Génère les 5 CSV fictifs de powerbi/donnees/ de façon reproductible.

    python scripts/generer_donnees.py                       # référence fixe : sortie identique à chaque exécution
    python scripts/generer_donnees.py --ref "2026-12-01 08:00:00"   # dates recalées sur « maintenant » avant une démo

Toutes les dates sont calculées *en arrière* depuis --ref : aucune n'est postérieure à la référence, et
les tickets « Haute » en attente depuis plus de 24 h (test de relance, T08) le restent quelle que soit la référence.
"""
from __future__ import annotations
import argparse, csv, random, datetime as dt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FMT = '%Y-%m-%d %H:%M:%S'
PATH = ['Brouillon', "En attente d'approbation", 'Approuvé', 'Affecté', 'En cours', 'Résolu', 'Clôturé']
CATS = [('Ordinateur', 34), ('Ecran', 18), ('Imprimante', 15), ('Scanner', 8), ('Serveur', 5)]
NOUN = {'Ordinateur': 'ordinateur', 'Ecran': 'écran', 'Imprimante': 'imprimante', 'Scanner': 'scanner', 'Serveur': 'serveur'}
# statut -> nombre de tickets (total 48)
STATUS_COUNT = {'Brouillon': 4, "En attente d'approbation": 6, 'Refusé': 3, 'Approuvé': 3, 'Affecté': 4,
                'En cours': 4, 'Résolu': 6, 'Clôturé': 18}
# tickets « En attente » : (priorité, heures depuis la soumission). Deux « Haute » > 24 h pour tester la relance.
PENDING = [('Haute', 52), ('Haute', 30), ('Haute', 5), ('Normale', 40), ('Basse', 70), ('Normale', 10)]
# écart (heures) entre deux étapes consécutives, tirées au hasard dans [min, max]
GAPS = [(0.2, 6), (1, 30), (0.5, 6), (1, 24), (1, 48), (2, 48)]
# âge (heures) du dernier événement selon le statut
LAST_AGE_H = {'Brouillon': (1, 72), 'Approuvé': (1, 48), 'Affecté': (2, 72), 'En cours': (4, 96),
              'Résolu': (24, 192), 'Clôturé': (72, 1560), 'Refusé': (48, 960)}


def fmt(t): return t.strftime(FMT)


def build(ref: dt.datetime, seed: int):
    rnd = random.Random(seed)
    users = [(f'EMP-{i:03d}', f'Employé démo {i:02d}', 'EMPLOYE', f'employe{i:02d}@example.invalid') for i in range(1, 9)]
    users += [(f'TECH-{i:03d}', f'Technicien démo {i:02d}', 'TECHNICIEN', f'technicien{i:02d}@example.invalid') for i in range(1, 5)]
    users += [(f'MAN-{i:03d}', f'Responsable démo {i:02d}', 'RESPONSABLE_IT', f'responsable{i:02d}@example.invalid') for i in range(1, 3)]
    emps = [u[0] for u in users if u[2] == 'EMPLOYE']
    techs = [u[0] for u in users if u[2] == 'TECHNICIEN']
    mans = [u[0] for u in users if u[2] == 'RESPONSABLE_IT']

    assets = []
    n = 0
    for cat, count in CATS:
        for _ in range(count):
            n += 1
            assets.append({'AssetID': f'AST-{n:03d}', 'Label': f'{cat} démonstration {n:03d}', 'Category': cat,
                           'Location': f'Bureau {rnd.choice([112, 120, 204, 210, 305, 318])}', 'Condition': 'Actif'})
    for k, a in enumerate(assets):
        a['AssignedUserID'] = emps[k % len(emps)]
    # un équipement par ticket : un seul ticket ouvert par équipement
    pool = rnd.sample(assets, sum(STATUS_COUNT.values()))

    statuses = [s for s, c in STATUS_COUNT.items() for _ in range(c)]
    rnd.shuffle(statuses)
    pending = list(PENDING)
    tickets, interventions, events = [], [], []
    for k, (status, asset) in enumerate(zip(statuses, pool), start=1):
        tid = f'TCK-{k:03d}'
        req = asset['AssignedUserID']
        prio = rnd.choices(['Basse', 'Normale', 'Haute'], [2, 6, 1.5])[0]
        t = {c: '' for c in ('CreatedAt', 'SubmittedAt', 'ApprovedAt', 'AssignedAt', 'ResolvedAt', 'ClosedAt')}
        approver = tech = reason = ''
        if status == "En attente d'approbation":
            prio, age = pending.pop(0)
            times = [ref - dt.timedelta(hours=age)]
            times.insert(0, times[0] - dt.timedelta(hours=rnd.uniform(*GAPS[0])))
            steps = 2
        elif status == 'Refusé':
            decided = ref - dt.timedelta(hours=rnd.uniform(*LAST_AGE_H['Refusé']))
            submitted = decided - dt.timedelta(hours=rnd.uniform(*GAPS[1]))
            times = [submitted - dt.timedelta(hours=rnd.uniform(*GAPS[0])), submitted]
            steps = 2
            approver = rnd.choice(mans)
            reason = 'Motif de refus démonstration'
        else:
            steps = PATH.index(status) + 1
            times = [ref - dt.timedelta(hours=rnd.uniform(*LAST_AGE_H[status]))]
            for j in range(steps - 2, -1, -1):          # on remonte le temps depuis le dernier événement
                times.insert(0, times[0] - dt.timedelta(hours=rnd.uniform(*GAPS[j])))
        keys = ['CreatedAt', 'SubmittedAt', 'ApprovedAt', 'AssignedAt', 'ResolvedAt', 'ClosedAt']
        if status in ('Approuvé', 'Affecté', 'En cours', 'Résolu', 'Clôturé'):
            approver = rnd.choice(mans)
        if status in ('Affecté', 'En cours', 'Résolu', 'Clôturé'):
            tech = rnd.choice(techs)
        # PATH : Brouillon, En attente, Approuvé, Affecté, En cours, Résolu, Clôturé
        # champs datés : Created, Submitted, Approved, Assigned, (Started = intervention), Resolved, Closed
        started = None
        if status == "En attente d'approbation" or status == 'Refusé':
            t['CreatedAt'], t['SubmittedAt'] = fmt(times[0]), fmt(times[1])
        else:
            slots = {0: 'CreatedAt', 1: 'SubmittedAt', 2: 'ApprovedAt', 3: 'AssignedAt', 5: 'ResolvedAt', 6: 'ClosedAt'}
            for idx, ts in enumerate(times):
                if idx == 4:
                    started = ts
                else:
                    t[slots[idx]] = fmt(ts)
        tickets.append({'TicketID': tid, 'AssetID': asset['AssetID'], 'RequesterID': req, 'ApproverID': approver,
                        'AssignedTechnicianID': tech, 'Priority': prio, 'Status': status,
                        'Description': f"Incident de démonstration {k:03d} : {NOUN[asset['Category']]} à diagnostiquer",
                        **t, 'RefusalReason': reason})
        # ----- historique : une ligne par transition réellement atteinte
        chain = [('', 'Brouillon', req, times[0])]
        if status == 'Refusé':
            chain += [('Brouillon', "En attente d'approbation", req, times[1]),
                      ("En attente d'approbation", 'Refusé', approver, decided)]
        else:
            actors = {1: req, 2: approver, 3: approver, 4: tech, 5: tech, 6: approver}
            ts_by_state = {i: ts for i, ts in enumerate(times)}
            if started is not None:
                ts_by_state[4] = started
            for i in range(1, steps):
                chain.append((PATH[i - 1], PATH[i], actors[i], ts_by_state[i]))
        for old, new, actor, ts in chain:
            events.append({'TicketID': tid, 'ActorID': actor, 'OldStatus': old, 'NewStatus': new,
                           'ChangedAt': fmt(ts), 'Comment': 'Transition démo'})
        # ----- intervention
        if status in ('En cours', 'Résolu', 'Clôturé'):
            done = status != 'En cours'
            interventions.append({'TicketID': tid, 'TechnicianID': tech, 'StartedAt': fmt(started),
                                  'FinishedAt': t['ResolvedAt'] if done else '',
                                  'WorkSummary': 'Réparation effectuée (démonstration)' if done else 'Diagnostic en cours (démonstration)',
                                  'CostDT': f'{rnd.uniform(40, 450):.2f}' if done else '0.00'})
            if status == 'En cours':
                asset['Condition'] = 'En réparation'   # D10 : état de l'équipement
    for i, it in enumerate(interventions, 1):
        it['InterventionID'] = f'INT-{i:03d}'
    for i, ev in enumerate(events, 1):
        ev['EventID'] = f'EVT-{i:04d}'
    return users, assets, tickets, interventions, events


def write(path, rows, fields):
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--ref', default='2026-11-23 08:00:00', help='date/heure de référence « maintenant » (YYYY-MM-DD HH:MM:SS)')
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--out', type=Path, default=ROOT / 'powerbi' / 'donnees')
    a = ap.parse_args()
    ref = dt.datetime.strptime(a.ref, FMT)
    users, assets, tickets, interventions, events = build(ref, a.seed)
    a.out.mkdir(parents=True, exist_ok=True)
    write(a.out / 'utilisateurs.csv', [dict(zip(('UserID', 'DisplayName', 'Role', 'Email'), u)) for u in users],
          ['UserID', 'DisplayName', 'Role', 'Email'])
    write(a.out / 'equipements.csv', assets, ['AssetID', 'Label', 'Category', 'Location', 'Condition', 'AssignedUserID'])
    write(a.out / 'tickets.csv', tickets, ['TicketID', 'AssetID', 'RequesterID', 'ApproverID', 'AssignedTechnicianID', 'Priority',
                                           'Status', 'Description', 'CreatedAt', 'SubmittedAt', 'ApprovedAt', 'AssignedAt',
                                           'ResolvedAt', 'ClosedAt', 'RefusalReason'])
    write(a.out / 'interventions.csv', interventions, ['InterventionID', 'TicketID', 'TechnicianID', 'StartedAt', 'FinishedAt',
                                                       'WorkSummary', 'CostDT'])
    write(a.out / 'historique_statuts.csv', events, ['EventID', 'TicketID', 'ActorID', 'OldStatus', 'NewStatus', 'ChangedAt', 'Comment'])
    print(f'Généré dans {a.out} (référence {a.ref}, seed {a.seed}) : {len(users)} utilisateurs, {len(assets)} équipements, '
          f'{len(tickets)} tickets, {len(interventions)} interventions, {len(events)} événements')


if __name__ == '__main__':
    main()
