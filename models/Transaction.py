class Transaction:
    def __init__(self, type, amount, date):
        self.type = type
        self.amount = amount
        self.date = date


# Ajouter une nouvelle transaction
transaction1 = Transaction('achat', 100, '2022-01-01')


def update_transaction(transaction, new_type, new_amount, new_date):
    transaction.type = new_type
    transaction.amount = new_amount
    transaction.date = new_date


# Modifier une transaction
update_transaction(transaction1, 'vente', 200, '2022-02-01')


def add_transaction(type, amount, date):
    transaction = Transaction(type, amount, date)
    # Here you can add the logic to add the transaction to a database if needed
    print('Transaction added')
    return transaction
