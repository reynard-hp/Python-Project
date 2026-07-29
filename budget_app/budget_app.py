# Build a Budget App - freeCodeCamp Python Project
# Implements a budget tracking system using Python classes.

class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        else:
            return False

    def get_balance(self):
        balance = 0
        for transaction in self.ledger:
            balance += transaction['amount']
        return balance
    
    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {category.name}")
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        else:
            return False
    
    def check_funds(self, amount):
        balance = self.get_balance()
        if amount > balance:
            return False
        else: 
            return True
    
    def __str__(self):
        stars = 30 - len(self.name)
        left = stars // 2
        right = stars - left
        output = "*"*left + self.name + "*"* right
        for transaction in self.ledger:
            description = transaction['description'][:23]
            amount = transaction['amount']
            output += f"\n{description:<23}{amount:>7.2f}"
        output += f"\nTotal: {self.get_balance()}"
        return output

def create_spend_chart(categories):
    #Get Chart Data
    total_spent = 0
    chart_data = []
    for category in categories:
        spent_per_category = 0.0
        for transaction in category.ledger:
            if transaction['amount'] < 0:
                total_spent += (transaction['amount'] * -1)
                spent_per_category += (transaction['amount'] * -1)
        chart_data.append({"category": category.name, "spent": spent_per_category})

    for item in chart_data:
        percentages = item['spent'] / total_spent * 100
        #Round down to nearest 10
        percentages = percentages // 10 * 10
        item['spent'] = percentages
    
    #Build Chart
    chart = "Percentage spent by category"

    for i in range(100, -1, -10):
        chart += f"\n{i:>3}|"
        for item in chart_data:
            if item['spent'] >= i:
                chart += " o "
            else:
                chart += "   "
        chart += ' '
    
    chart += "\n    " + "-" * (len(categories) * 3 + 1)

    # Vertical category names
    max_length = max(len(item["category"]) for item in chart_data)

    for i in range(max_length):
        chart += "\n     "
        for item in chart_data:
            if i < len(item["category"]):
                chart += item["category"][i] + "  "
            else:
                chart += "   "
    return chart

food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
clothing = Category('Clothing')
food.transfer(50, clothing)
auto = Category('Auto')
auto.deposit(200, 'initial deposit')
auto.withdraw(100, 'oil change')

list_categories = [food, clothing, auto]
print(create_spend_chart(list_categories))