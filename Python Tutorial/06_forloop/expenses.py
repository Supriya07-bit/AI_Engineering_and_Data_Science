
#without forloop
expenses = [1200, 1300, 1500, 1700]
total_expenses = expenses[0] +expenses[1] +expenses[2] +expenses[3]
print("Total expenses:", total_expenses)

#with the loop
total_expenses = 0
for expense in expenses:
    total_expenses += expense
print("Total expenses:", total_expenses)

#with range function
total_expenses = 0
for i in range(len(expenses)):
    expense = expenses[i]
    print(f'Month {i+1}, Expense: {expense}')
    total_expenses += expense
print("Total expenses:", total_expenses)

#using enumerate function
total_expenses = 0
for i, expense in enumerate(expenses):
    print(f'Month {i+1}, Expense: {expense}')
    total_expenses += expense
print("Total expenses:", total_expenses)