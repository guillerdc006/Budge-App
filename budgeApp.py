class Category:
    def __init__(self,name):
        self.ledger = []
        self.name = name

    def deposit(self,amount,description=""):
        objec = {'amount': amount ,'description': description}
        self.ledger.append(objec)

    def withdraw(self,amount,description=""):
        objec = {'amount': -amount ,'description': description}
        if self.check_funds(amount):
            self.ledger.append(objec)
            print('Withdraw Successful')
            return True
        else:
            print('Withdraw Not Successful')
            return False

    def get_balance(self):
        balance = 0
        for dic in self.ledger:
            balance += dic['amount']
        return balance
    
    def transfer(self,amount,category):
        if self.check_funds(amount):
            self.withdraw(amount,f"Transfer to {category.name}")
            category.deposit(amount,f"Transfer from {self.name}")
            print('Transfer Successful')
            return True
        else:
            print('Transfer Not Successful')
            return False
            
    def check_funds(self,amount):
        if self.get_balance() >= amount:
            return True
        else:
            return False

    def __str__(self):
        string = []
        string.append(self.name.center(30,"*"))
        for transaction in self.ledger:
            string.append (f"\n{transaction['description']:<23.23}{round(transaction['amount'],2):>7.2f}")
        string.append(f'\nTotal: {self.get_balance():.2f}')
        return "".join(string)

def create_spend_chart(categories):
    chart = 'Percentage spent by category\n'

    percentages = []
    spends = []
    total_spend = 0

    # Calcular gastos
    for category in categories:
        category_spend = 0
        for amount in category.ledger:
            if amount['amount'] > 0:
                total_spend += amount['amount']
                category_spend += amount['amount']
        spends.append(category_spend)

    # Calcular porcentajes redondeados a múltiplos de 10
    for spend in spends:
        percentage = int((spend / total_spend) * 100)
        percentages.append(percentage)

    # Chart vertical
    for y in range(100, -1, -10):
        line = f'{y:>3}|'

        for percentage in percentages:
            if percentage >= y:
                line += ' o '
            else:
                line += '   '

        line += ' \n'
        chart += line

    # Línea horizontal
    chart += '    ' + '-' * (len(categories) * 3 + 1) + '\n'

    # Nombres de categorías verticalmente
    names = [category.name for category in categories]
    max_length = max(len(name) for name in names)

    for i in range(max_length):
        line = '     '

        for name in names:
            if i < len(name):
                line += name[i] + '  '
            else:
                line += '   '

        line += '\n'
        chart += line

    return chart.rstrip('\n')


if __name__ == '__main__':
    categoria1 = Category('Comida')
    categoria1.deposit(500)
    categoria1.withdraw(400)

    categoria2 = Category('Ocio')
    categoria2.deposit(150.52, "Primer deposito")
    categoria2.withdraw(40)
    categoria2.withdraw(30)

    categoria1.transfer(20, categoria2)

    print(create_spend_chart([categoria1, categoria2]))