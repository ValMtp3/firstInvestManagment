from main import mydb

cursor = mydb.cursor()

from models.User import login as user_login, logout as user_logout
from models.Investment import add_investment as investment_add, update_investment as investment_update, \
    delete_investment as investment_delete
from models.Transaction import add_transaction as transaction_add, update_transaction as transaction_update, \
    delete_transaction as transaction_delete

def user_login(username, password):
    query = "SELECT * FROM users WHERE username=%s AND password=%s"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()
    if result:
        return result
    else:
        return None

def logout():
    user_logout()
    print('Déconnexion réussie')

def investment_add(name, amount, date):
    query = "INSERT INTO investments (name, amount, date) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, amount, date))
    mydb.commit()
    return cursor.lastrowid

def update_investment(investment, new_name, new_amount, new_date):
    investment_update(investment, new_name, new_amount, new_date)
    print('Investissement mis à jour')

def delete_investment(investment):
    investment_delete(investment)
    print('Investissement supprimé')

def add_transaction(type, amount, date):
    transaction = transaction_add(type, amount, date)
    print('Transaction ajoutée')
    return transaction

def update_transaction(transaction, new_type, new_amount, new_date):
    transaction_update(transaction, new_type, new_amount, new_date)
    print('Transaction mise à jour')

def delete_transaction(transaction):
    transaction_delete(transaction)
    print('Transaction supprimée')
