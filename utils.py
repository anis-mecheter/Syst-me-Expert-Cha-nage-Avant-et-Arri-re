
def ensemble_de_conflits(BR, BF):
    # Retourne l'ensemble des règles dont toutes les prémisses sont dans la base de faits (BF)
    res = {}
    for r, d in BR.items():
        if all(cond.strip() in BF for cond in d.get("Premise_R","").split(",")):
            res[r] = d
    return res

def resolution_de_conflits(res):
    # Résolution des conflits : choisir la règle avec la priorité la plus haute et l'indice le plus petit
    if not res: return {}
    r, d = max(res.items(), key=lambda x: (x[1]["Priorite_R"], -x[1]["Indice_R"]))
    return {r: d}

def choisi_une_premisse(premisses):
    # Choisir une prémisse à traiter (la première de la liste)
    return premisses[0] if premisses else None


def appliquer_regles_choisie(ch):
    # Appliquer les actions des règles choisies et retourner la liste des faits ajoutés
    acts = []
    for _, d in ch.items(): acts += [a.strip() for a in d["Action_R"].split(",")]
    return acts

# Sélectionner les règles dont l'action correspond au but
def E_conflits(BR, goal): return {r:d for r,d in BR.items() if d.get("Action_R","").strip()==goal}

# Retourner la règle avec le plus petit indice dans un ensemble de règles
def regle_petit_indice(sel): return min(sel.items(), key=lambda x: x[1]["Indice_R"]) if sel else None

# Extraire les prémisses d'une règle choisie
def Extraire_premisses(ch): return [c.strip() for c in ch[1].get("Premise_R","").split(",")] if ch else []

# Retourner les règles non choisies (tout sauf celle avec le plus petit indice)
def regles_non_choisies(sel):
    mi = regle_petit_indice(sel)
    return {r:d for r,d in sel.items() if r!=mi[0]} if sel else {}

# Vérifier si un fait peut exister sans règle correspondante (True si aucune règle ne le produit)
def verifier_sans_regle(p, BR): return not bool(E_conflits(BR, p))