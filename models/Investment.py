class Investment:
    def __init__(self, name, amount, date):
        self.name = name
        self.amount = amount
        self.date = date


# Ajouter un nouvel investissement
investment1 = Investment('Action Apple', 1000, '2022-01-01')


def update_investment(investment, new_name, new_amount, new_date):
    investment.name = new_name
    investment.amount = new_amount
    investment.date = new_date


# Modifier un investissement
update_investment(investment1, 'Action Amazon', 2000, '2022-02-01')


def delete_investment(investment):
    # Supprimer l'investissement de la base de données
    delete_investment_from_db(investment)


# Supprimer un investissement
delete_investment(investment1)

def add_investment(name, amount, date):
    investment = Investment(name, amount, date)
    # Here you can add the logic to add the investment to a database if needed
    print('Investment added')
    return investment