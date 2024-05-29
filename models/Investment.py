from db import mydb, cursor


class Investment:
    def __init__(self, id_utilisateur, nom_entreprise, symbole_boursier, secteur_activite, id_investissement):
        self.id_utilisateur = id_utilisateur
        self.nom_entreprise = nom_entreprise
        self.symbole_boursier = symbole_boursier
        self.secteur_activite = secteur_activite
        self.id_investissement = id_investissement


def update_investment(investment, new_name):
    investment.nom_entreprise = new_name
    query = "UPDATE Investissement SET nom_entreprise=%s WHERE id_investissement=%s"
    cursor.execute(query, (investment.nom_entreprise, investment.id_investissement))
    mydb.commit()


# Ajouter un nouvel investissement
investment1 = Investment(6, 'TotalEnergies', 'TOTB', 'Energie', 7)
# Modifier un investissement
update_investment(investment1, 'Action Amazon')


def add_investment(id_investissement, id_utilisateur, nom_entreprise, symbole_boursier, secteur_activite):
    if not all([id_investissement, id_utilisateur, nom_entreprise, symbole_boursier, secteur_activite]):
        raise ValueError("Tous les paramètres doivent être non nuls et non vides")

    query = "INSERT INTO Investissement (id_investissement, id_utilisateur, nom_entreprise, symbole_boursier, secteur_activite) VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(query, (id_investissement, id_utilisateur, nom_entreprise, symbole_boursier, secteur_activite))
    mydb.commit()
    return cursor.lastrowid

