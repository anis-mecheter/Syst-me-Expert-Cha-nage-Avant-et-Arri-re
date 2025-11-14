import pymysql

class DBManager:
    def __init__(self, host="localhost", user="root", password="", database="base_de_connaissance"):
        # Connexion à la base de données MySQL
        self.conn = pymysql.connect(host=host, user=user, password=password, database=database)
        self.cursor = self.conn.cursor()

    def insert_rule(self, nom, indice, priorite, premisse, action):
        # Insérer une nouvelle règle dans la table 'br'
        query = """
        INSERT INTO br (Nom_R, Indice_R, Priorite_R, Premise_R, Action_R)
        VALUES (%s, %s, %s, %s, %s)
        """
        self.cursor.execute(query, (nom, indice, priorite, premisse, action))
        self.conn.commit()

    def insert_fact(self, nom_fait):
        # Insérer un fait dans la table 'bf' si il n'existe pas déjà
        self.cursor.execute("INSERT IGNORE INTO bf (Nom_Fait) VALUES (%s)", (nom_fait,))
        self.conn.commit()

    def get_rules(self):
        # Récupérer toutes les règles sous forme de dictionnaire
        self.cursor.execute("SELECT Nom_R, Indice_R, Priorite_R, Premise_R, Action_R FROM br")
        rows = self.cursor.fetchall()
        return {nom: {"Indice_R": idx, "Priorite_R": pr, "Premise_R": prem, "Action_R": act}
                for nom, idx, pr, prem, act in rows}

    def get_facts(self):
        # Récupérer tous les faits existants
        self.cursor.execute("SELECT Nom_Fait FROM bf")
        return [row[0] for row in self.cursor.fetchall()]

    def clear_facts(self):
        # Supprimer tous les faits de la table 'bf'
        self.cursor.execute("DELETE FROM bf"); self.conn.commit()
    def clear_rules(self):
        # Supprimer toutes les règles de la table 'br'
        self.cursor.execute("DELETE FROM br"); self.conn.commit()

    def delete_fact(self, nom):
        # Supprimer un fait spécifique
        self.cursor.execute("DELETE FROM bf WHERE Nom_Fait = %s", (nom,)); self.conn.commit()

    def delete_rule(self, nom, indice):
        # Supprimer une règle spécifique en utilisant le nom et l'indice
        self.cursor.execute("DELETE FROM br WHERE Nom_R = %s AND Indice_R = %s", (nom, indice)); self.conn.commit()

    def close(self):
        # Fermer la connexion et le curseur de la base de données
        self.cursor.close()
        self.conn.close()