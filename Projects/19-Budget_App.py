

    class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def get_balance(self):
        total = 0
        for item in self.ledger:
            total += item["amount"]
        return total

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {category.name}")
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def __str__(self):
        title = self.name.center(30, "*") + "\n"
        items = ""
        for item in self.ledger:
            desc = item["description"][:23].ljust(23)
            amt = "{:.2f}".format(item["amount"])[:7].rjust(7)
            items += f"{desc}{amt}\n"
        total = f"Total: {self.get_balance():.2f}"
        return title + items + total


def create_spend_chart(categories):
    chart = "Percentage spent by category\n"
    
    spendings = []
    for cat in categories:
        spent = 0
        for item in cat.ledger:
            if item["amount"] < 0:
                spent += abs(item["amount"])
        spendings.append(spent)

    total_spent = sum(spendings)
    
    percentages = []
    if total_spent == 0:
        percentages = [0 for _ in categories]
    else:
        for spent in spendings:
            percent = int((spent / total_spent) * 100)
            percentages.append((percent // 10) * 10)

    # Build the bar chart rows from 100 down to 0
    for i in range(100, -1, -10):
        row = f"{i:3}| "
        for p in percentages:
            if p >= i:
                row += "o  "
            else:
                row += "   "
        chart += row + "\n"

    # Horizontal line generation (matches exact spacing: 4 spaces + hyphens extending 2 chars past)
    dash_line = "    " + "-" * (len(categories) * 3 + 1)
    chart += dash_line + "\n"

    # Category names vertically below the bar
    max_len = max(len(cat.name) for cat in categories)
    names = [cat.name.ljust(max_len) for cat in categories]

    for i in range(max_len):
        row = "     "
        for name in names:
            row += name[i] + "  "
        chart += row + "\n"

    # Strip trailing newline if any, to match strict test formatting expectations
    return chart.rstrip("\n")
    

