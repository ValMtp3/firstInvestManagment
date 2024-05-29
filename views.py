from db import mydb

cursor = mydb.cursor()

from models.User import login as user_login, logout as user_logout
from models.Investment import add_investment as investment_add, update_investment as investment_update
from models.Transaction import add_transaction as transaction_add, update_transaction as transaction_update


def user_login(email, password):
    query = "SELECT * FROM utilisateur WHERE email=%s AND password=%s"
    cursor.execute(query, (email, password))
    result = cursor.fetchone()
    if result:
        return result
    else:
        return None


def logout():
    user_logout()
    print('Déconnexion réussie')


def add_investment(id_investissement, id_utilisateur, nom_entreprise, symbole_boursier, secteur_activite):
    if not all([id_investissement, id_utilisateur, nom_entreprise, symbole_boursier, secteur_activite]):
        raise ValueError("Tous les paramètres doivent être non nuls et non vides")

    query = "INSERT INTO Investissement (id_investissement, id_utilisateur, nom_entreprise, symbole_boursier, secteur_activite) VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(query, (id_investissement, id_utilisateur, nom_entreprise, symbole_boursier, secteur_activite))
    mydb.commit()
    return cursor.lastrowid



def update_investment(investment, new_name, new_amount, new_date):
    investment_update(investment, new_name, new_amount, new_date)
    print('Investissement mis à jour')


def add_transaction(type, amount, date):
    transaction = transaction_add(type, amount, date)
    print('Transaction ajoutée')
    return transaction


def update_transaction(transaction, new_type, new_amount, new_date):
    transaction_update(transaction, new_type, new_amount, new_date)
    print('Transaction mise à jour')
