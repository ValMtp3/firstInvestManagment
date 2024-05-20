import mysql.connector

from views import user_login, logout, investment_add, update_investment, delete_investment, add_transaction, \
    update_transaction, delete_transaction

mydb = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="admin",
    password="password",
    database="investManagment"
)

curseur = mydb.cursor()


def test_database_connection():
    try:
        curseur.execute("SELECT DATABASE()")  # utiliser le curseur spécifié précédemment
        result = curseur.fetchone()
        if result:
            print("Connecté à la base de données :", result[0])
        else:
            print("Pas de base de données sélectionnée ou connexion non réussie.")
    except mysql.connector.Error as err:
        print("Une erreur s'est produite :", err)


# Code principal pour exécuter l'application
if __name__ == '__main__':
    # Test de la connexion à la base de données
    test_database_connection()
    # Exécuter la fonction de connexion
    user = user_login('john_doe', 'password')
    if user:
        print('Connexion réussie')
        # Ajouter un nouvel investissement
        investment1 = investment_add('Action Apple', 1000, '2022-01-01')
        # Modifier un investissement
        update_investment(investment1, 'Action Amazon', 2000, '2022-02-01')
        # Supprimer un investissement
        delete_investment(investment1)
        # Ajouter une nouvelle transaction
        transaction1 = add_transaction('achat', 100, '2022-01-01')
        # Modifier une transaction
        update_transaction(transaction1, 'vente', 200, '2022-02-01')
        # Supprimer une transaction
        delete_transaction(transaction1)
        # Exécuter la fonction de déconnexion
        logout()
    else:
        print("Nom d'utilisateur ou mot de passe incorrect")
