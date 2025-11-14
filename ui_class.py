import tkinter as tk
from tkinter import ttk, messagebox

class UI:
    def __init__(self, root):
        self.root = root
        self.root.title("System Expert")
        self.root.geometry("1200x600")
        
        # Titre principal
        self.title_label = tk.Label(root, text="Bienvenue sur notre SE", font=("Arial", 20, "bold"), fg="white", bg="blue", height=2)
        self.title_label.pack(fill="x")

        # Barre latérale pour la saisie des règles et faits
        self.frame_sidebar = tk.Frame(root, bd=2, relief="solid")
        self.frame_sidebar.place(x=920, y=80, width=270, height=500)


        # Champs pour la règle
        self.Nom_R_var     = self._create_entry(self.frame_sidebar, "Nom_R :")
        self.Indice_R_var  = self._create_entry(self.frame_sidebar, "Indice_R :")
        self.Priorite_R_var= self._create_entry(self.frame_sidebar, "Priorite_R :")
        self.Premisse_R_var= self._create_entry(self.frame_sidebar, "Premisse_R :")
        self.Action_R_var  = self._create_entry(self.frame_sidebar, "Action_R :")
        self.insert_rule_btn = tk.Button(self.frame_sidebar, text="Ajouter règle", bg="blue", fg="white")
        self.insert_rule_btn.pack(pady=5, fill="x", padx=5)

        # Champ pour le fait
        self.Nom_F_var    = self._create_entry(self.frame_sidebar, "Nom_F :")
        self.insert_fact_btn  = tk.Button(self.frame_sidebar, text="Ajouter fait", bg="blue", fg="white")
        self.insert_fact_btn.pack(pady=5, fill="x", padx=5)

        # Boutons d'opérations supplémentaires
        self.clear_facts_btn   = tk.Button(self.frame_sidebar, text="Vider BF", bg="yellow", fg="black")
        self.clear_rules_btn   = tk.Button(self.frame_sidebar, text="Vider BR", bg="yellow", fg="black")
        self.delete_fact_btn   = tk.Button(self.frame_sidebar, text="Supprimer un fait", bg="green", fg="white")
        self.delete_rule_btn   = tk.Button(self.frame_sidebar, text="Supprimer une règle", bg="green", fg="white")
        self.clear_fields_btn  = tk.Button(self.frame_sidebar, text="Effacer les champs", bg="blue", fg="white")
        self.quit_btn          = tk.Button(self.frame_sidebar, text="Quittez", bg="red", fg="white")
        for btn in [
            self.clear_facts_btn, self.clear_rules_btn,
            self.delete_fact_btn, self.delete_rule_btn,
            self.clear_fields_btn, self.quit_btn
        ]:
            btn.pack(pady=3, fill="x", padx=5)
        
        # Zone de saisie du but et choix de chainage
        self.frame_input = tk.Frame(root, bd=2, relief="solid")
        self.frame_input.place(x=10, y=400, width=900, height=180)
        self.radio_var = tk.StringVar(value="Avant")
        tk.Radiobutton(self.frame_input, text="Chainage Avant",  variable=self.radio_var, value="Avant") .grid(row=0, column=0, padx=10, pady=5)
        tk.Radiobutton(self.frame_input, text="Chainage Arriere",variable=self.radio_var, value="Arriere").grid(row=1, column=0, padx=10, pady=5)
        self.But_entry  = tk.Entry(self.frame_input, width=28, font=("Arial", 30))
        self.But_entry.grid(row=0, column=1, rowspan=2, padx=10, pady=10, ipady=50)
        self.execute_btn= tk.Button(self.frame_input, text="Executer MI", width=12, bg="blue", fg="white")
        self.execute_btn.grid(row=0, column=2, rowspan=2, padx=10, pady=5, ipady=45)

        # Tableau pour afficher le trace
        self.table_frame = tk.Frame(root, bd=2, relief="solid")
        self.table_frame.place(x=10, y=80, width=900, height=300)

    def _create_entry(self, parent, label_text):
        # Créer un champ d'entrée avec un label
        frame = tk.Frame(parent)
        frame.pack(fill="x", pady=2)
        tk.Label(frame, text=label_text, width=10, anchor="w").pack(side="left", padx=5)
        entry = tk.Entry(frame, width=20)
        entry.pack(side="right", fill="x", expand=True, padx=5)
        return entry

    def get_rule_inputs(self):
        # Récupérer les valeurs saisies pour la règle
        return (
            self.Nom_R_var.get().strip(),
            self.Indice_R_var.get().strip(),
            self.Priorite_R_var.get().strip(),
            self.Premisse_R_var.get().strip(),
            self.Action_R_var.get().strip()
        )

    def get_fact_input(self):
        # Récupérer le fait saisi
        return self.Nom_F_var.get().strip()

    def get_goal(self):
        # Récupérer le but saisi pour l'inférence
        return self.But_entry.get().strip()

    def clear_table(self):
        # Supprimer tout contenu de la zone tableau
        for w in self.table_frame.winfo_children():
            w.destroy()

    def show_forward_trace(self, trace_rows, result_text):
        # Afficher la trace du chainage avant dans le tableau
        self.clear_table()
        tree = ttk.Treeview(self.table_frame,
                            columns=("cycle","conflits","choix","faits"),
                            show="headings")
        headings = [
            ("cycle",   "Nombre de cycle"),
            ("conflits","Ensemble de conflit"),
            ("choix",   "Choix"),
            ("faits",   "Base de faits")
        ]
        for col, text in headings:
            tree.heading(col, text=text)
            tree.column(col, width=200, anchor="center")
        tree.pack(fill="both", expand=True)
        for row in trace_rows:
            tree.insert("", "end", values=row)
        tk.Label(self.table_frame, text=result_text, font=("Arial", 14, "bold")).pack(pady=5)

    def append_to_backward_trace(self, line):
        # Ajouter du texte pour le chainage arrière
        text_widgets = [w for w in self.table_frame.winfo_children() if isinstance(w, tk.Text)]
        if not text_widgets:
            text = tk.Text(self.table_frame, wrap="word")
            text.pack(fill="both", expand=True)
        else:
            text = text_widgets[0]
        text.insert("end", line)
        text.see("end")


    # Méthodes pour lier les boutons aux fonctions externes
    def bind_insert_rule(self,   cmd): self.insert_rule_btn.config(command=cmd)
    def bind_insert_fact(self,   cmd): self.insert_fact_btn.config(command=cmd)
    def bind_clear_facts(self,   cmd): self.clear_facts_btn.config(command=cmd)
    def bind_clear_rules(self,   cmd): self.clear_rules_btn.config(command=cmd)
    def bind_delete_fact(self,   cmd): self.delete_fact_btn.config(command=cmd)
    def bind_delete_rule(self,   cmd): self.delete_rule_btn.config(command=cmd)
    def bind_clear_fields(self,  cmd): self.clear_fields_btn.config(command=cmd)
    def bind_quit(self,          cmd): self.quit_btn.config(command=cmd)
    def bind_execute(self,       cmd): self.execute_btn.config(command=cmd)
