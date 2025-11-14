# Système Expert – Chaînage Avant et Arrière

## Description du projet
Ce projet implémente un **système expert** capable de raisonner à partir d’une base de faits et d’une base de règles.  
Il intègre deux modes d’inférence :
- **Chaînage avant (Forward Chaining)**
en régime irrévocable et monotone. Il utilisera une stratégie de recherche en 
profondeur d’abord et une stratégie de résolution de conflits privilégiant la règle la plus 
prioritaire où la priorité des règles est fournit en entrée. En cas d’égalité, la règle ayant le 
plus petit indice sera sélectionnée en priorité.
- **Chaînage arrière (Backward Chaining)**  
avec un régime de contrôle par irrévocable, et monotone. Il suivra une 
stratégie de recherche en profondeur d’abord et utilisera une stratégie de résolution de 
conflits qui choisit la règle ayant le plus petit indice. 
- **Une interface utilisateur** permet de poser des questions et d’observer les étapes du raisonnement.



## Structure du projet
/project/
│
├── __pycache__/              # Fichiers de cache Python (automatiquement générés)
├── .dist/                    # Répertoire de distribution (exécutables, fichiers générés)
│
├── base_de_connaissances.txt # Base de connaissances : faits et règles du système expert
│
├── db_class.py               # Gestion de la base de données (lecture/écriture)
├── reasoning_class.py        # Classe principale du moteur d’inférence (avant/arrière)
├── ui_class.py               # Interface utilisateur (Tkinter ou autre)
├── utils.py                  # Fonctions utilitaires partagées
├── main.py                   # Point d’entrée principal du programme
│
└── README.md                 # Documentation du projet

## Technologies utilisées
Python
La bibliothèque Tikinter
MySQL
