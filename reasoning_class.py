from utils import choisi_une_premisse, ensemble_de_conflits, resolution_de_conflits, appliquer_regles_choisie,E_conflits, regle_petit_indice, Extraire_premisses, regles_non_choisies,verifier_sans_regle
import tkinter as tk

class InferenceEngine:
    def __init__(self, db, ui):
        self.db = db
        self.ui = ui

    def chainage_avant(self):
        # Méthode pour effectuer le chainage avant (forward chaining)
        BR = self.db.get_rules() # Récupération des règles
        BF = self.db.get_facts() # Récupération des faits
        goal = self.ui.get_goal() # But à prouver
        trace = [] # Pour enregistrer le tracé des cycles
        cycle = 0
        self.ui.clear_table() # Nettoyer l'affichage
        while goal not in BF and BR: # Tant que le but n'est pas prouvé et qu'il reste des règles
            res = ensemble_de_conflits(BR, BF) # Identifier l'ensemble des conflits
            choix = resolution_de_conflits(res) # Résoudre le conflit
            actions = appliquer_regles_choisie(choix) # Appliquer les actions des règles choisies
            for a in actions:
                if a not in BF:
                    BF.append(a); # Ajouter le fait prouvé
                    self.db.insert_fact(a)
            reg = next(iter(choix), None)
            if reg: 
                del BR[reg] # Supprimer la règle appliquée

            # Enregistrer le cycle dans le trace
            trace.append((cycle, list(res.keys()), list(choix.keys()), BF.copy()))
            cycle += 1
        result = f"Le but {goal} prouvé" if goal in BF and goal else f"Le but {goal} non prouvé"
        self.ui.show_forward_trace(trace, result) # Afficher le résultat

    def chainage_arriere(self):
            # Méthode pour effectuer le chainage arrière (backward chaining)
            self.ui.clear_table()
            but_saisi = self.ui.get_goal()
            if not but_saisi:
                self.ui.append_to_backward_trace("Il faut entrer le but\n")
                return

            nbr_cycle = 0
            BR_data = self.db.get_rules()
            BF_data = self.db.get_facts()
            regles_selectionnees = E_conflits(BR_data, but_saisi)
            but = but_saisi
            LDP = [but] # Liste des buts à prouver
            goal_proven = False

            while LDP:
                BF_data = self.db.get_facts()
                self.ui.append_to_backward_trace(f"\n--- Cycle {nbr_cycle} ---\n")
                self.ui.append_to_backward_trace(f"Règles sélectionnées: {regles_selectionnees}\n")

                choix = regle_petit_indice(regles_selectionnees) # Choisir règle avec plus petit indice

                if choix and choix[1]["Action_R"].strip() == but_saisi.strip():
                    goal_proven = True
                    if but_saisi not in BF_data:
                        BF_data.append(but_saisi)
                        self.db.insert_fact(but_saisi)
                        self.ui.append_to_backward_trace(f"Le but {but_saisi} a été prouvé.\n")
                    else:
                        self.ui.append_to_backward_trace(f"Le but {but_saisi} est déjà prouvé.\n")

                nonChoix = regles_non_choisies(regles_selectionnees)
                self.ui.append_to_backward_trace(f"choix = {choix}\n")

                if but in LDP:
                    LDP.remove(but)

                premisses = Extraire_premisses(choix)
                
                # Vérifie si une prémisse peut être prouvée par les actions des règles
                def premise_in_rule_actions(prem, BR_data):
                    for rule, details in BR_data.items():
                        if "Action_R" in details and details["Action_R"]:
                            actions = [act.strip() for act in details["Action_R"].split(",")]
                            if prem in actions:
                                return True
                    return False

                au_moins_une_non_valide = any(
                    not premise_in_rule_actions(prem, BR_data) and prem not in BF_data
                    for prem in premisses
                )

                if au_moins_une_non_valide:
                    self.ui.append_to_backward_trace(f"Certaines prémisses ne peuvent pas être prouvées: {premisses}\n")
                    regles_selectionnees = nonChoix.copy()
                    self.ui.append_to_backward_trace(f"Changement de règle. Les règles restantes à considérer sont: {list(regles_selectionnees.keys())}\n")
                    nbr_cycle += 1
                    continue
                else:
                    valid_premisses = premisses.copy()

                for j in valid_premisses:
                    if j in BF_data:
                        self.ui.append_to_backward_trace(f"La prémisse {j} a été déjà prouvée\n")
                    else:
                        if not verifier_sans_regle(j, BR_data):
                            BF_data.append(j)
                            self.db.insert_fact(j)
                            self.ui.append_to_backward_trace(f"La prémisse {j} a été prouvée\n")

                for i, premisse in enumerate(valid_premisses):
                    LDP.insert(i, premisse) # Ajouter les prémisses à LDP

                self.ui.append_to_backward_trace(f"LDP = {LDP}\n")
                nbr_cycle += 1
                but = choisi_une_premisse(LDP)
                regles_selectionnees = E_conflits(BR_data, but)

            self.ui.append_to_backward_trace("\n========= Fin de l'inférence =========\n")
            if goal_proven:
                self.ui.append_to_backward_trace(f"\nLe but {but_saisi} prouvé\n")
            else:
                self.ui.append_to_backward_trace(f"\nLe but {but_saisi} non prouvé\n")