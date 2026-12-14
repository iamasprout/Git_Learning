expenses = []

def add_expense(name, amount):
    expenses.append({
        "name": name,
        "amount": amount
    })

add_expense("Transport", 2500)
add_expense("Food", 3500)

print(expenses)