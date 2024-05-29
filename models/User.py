import mysql.connector


class User:
    def __init__(self, email, password):
        self.email = email
        self.password = password


# Créer un nouvel utilisateur
user1 = User('jean.dupont@example.com', 'password')


def get_user_by_email(email):
    print(f"Getting user with email: {email}")
    conn = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="admin",
        password="password",
        database="investManagment"
    )
    cursor = conn.cursor()

    query = 'SELECT * FROM utilisateur WHERE email = %s'
    cursor.execute(query, (email,))

    result = cursor.fetchone()

    conn.close()

    if result:
        print(f"Found user: {result}")
        user = User(result[3], result[4])
        return user
    else:
        print("No user found")
        return None


def login(email, password):
    print(f"Logging in with email: {email} and password: {password}")
    user = get_user_by_email(email)
    if user and user.password == password:
        return user
    else:
        return None

# Connexion d'un utilisateur
user = login('jean.dupont@example.com', 'password')
if user:
    print('Connexion réussie')
else:
    print("Nom d'utilisateur ou mot de passe incorrect")


def logout():
    # Here you can add the logic to logout a user
    print('User logged out')
