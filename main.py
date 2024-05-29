from db import mydb, cursor  # Import du curseur depuis db si déjà initialisé là-bas
import tkinter as tk
import mysql.connector
from views import user_login, logout, add_investment, update_investment, add_transaction, update_transaction

# Test de la connexion à la base de données


# Test de la connexion à la base de données
def test_database_connection():
    try:
        cursor.execute("SELECT DATABASE()")
        result = cursor.fetchone()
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
    user = user_login('jean.dupont@example.com', 'password')
    if user:
        print('Connexion réussie')

        # Ajouter un nouvel investissement
        investment_id = add_investment(101, 6, 'TotalEnergies', 'TOTB', 'Energie')

        # Modifier un investissement (en supposant que update_investment prend bien les nouveaux paramètres)
        update_investment(investment_id, 'Action Amazon')

        # Ajouter une nouvelle transaction
        transaction_id = add_transaction(101, 'achat', 100, '2022-01-01')

        # Modifier une transaction (en supposant que update_transaction prend bien les nouveaux paramètres)
        update_transaction(transaction_id, 'vente', 200, '2022-02-01')

        # Exécuter la fonction de déconnexion
        logout()
    else:
        print("Nom d'utilisateur ou mot de passe incorrect")

# Code Tkinter
def on_button_click():
    print("Button clicked!")

# Créez une instance de Tk
window = tk.Tk()

# Créez un bouton
button = tk.Button(window, text="Click me!", command=on_button_click)

# Ajoutez le bouton à la fenêtre
button.pack()

# Démarrez la boucle d'événements
window.mainloop()
