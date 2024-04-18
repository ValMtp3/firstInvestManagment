from views import login, logout, add_investment, update_investment, delete_investment, add_transaction, \
    update_transaction, delete_transaction

# Code principal pour exécuter l'application
if __name__ == '__main__':
    # Exécuter la fonction de connexion
    user = login('john_doe', 'password123')
    if user:
        print('Connexion réussie')
        # Ajouter un nouvel investissement
        investment1 = add_investment('Action Apple', 1000, '2022-01-01')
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
