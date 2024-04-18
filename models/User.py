import mysql.connector


class User:
    def __init__(self, username, password, email):
        self.username = username
        self.password = password
        self.email = email


# Créer un nouvel utilisateur
user1 = User('john_doe', 'password123', 'john.doe@example.com')


def get_user_by_username(username):
    # Connexion à la base de données MySQL
    conn = mysql.connector.connect(
        host='localhost',
        user='myuser',
        password='mypassword',
        database='mydatabase'
    )
    cursor = conn.cursor()

    # Requête SQL pour récupérer l'utilisateur à partir de son nom d'utilisateur
    query = 'SELECT * FROM users WHERE username = %s'
    cursor.execute(query, (username,))

    # Récupérer le résultat de la requête
    result = cursor.fetchone()

    # Fermer la connexion à la base de données
    conn.close()

    # Vérifier si un utilisateur a été trouvé
    if result:
        # Créer un objet User à partir des données de la base de données
        user = User(result[0], result[1], result[2])
        return user
    else:
        return None


def login(username, password):
    # Vérifier si l'utilisateur existe dans la base de données
    user = get_user_by_username(username)
    if user and user.password == password:
        return user
    else:
        return None


# Connexion d'un utilisateur
user = login('john_doe', 'password123')
if user:
    print('Connexion réussie')
else:
    print("Nom d'utilisateur ou mot de passe incorrect")


def logout():
    # Here you can add the logic to logout a user
    print('User logged out')
