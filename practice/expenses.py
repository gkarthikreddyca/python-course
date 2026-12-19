from collections import Counter, defaultdict, namedtuple


expenses = [
    ("2026-12-01", "food", 450),
    ("2026-12-02", "travel", 1200),
    ("2026-12-02", "food", 300),
    ("2026-12-03", "rent", 15000),
    ("2026-12-05", "food", 80),
    ("2026-12-05", "shopping", 2500),
]

#List comprehension: all amounts over 1000.
amounts_over_1000 = [amount for _, _, amount in expenses if amount > 1000]
print(amounts_over_1000)

#Set comprehension: all unique categories, printed sorted.
unique_categories = {expense_type for _, expense_type, _ in expenses}
print(unique_categories)
print(sorted(unique_categories))

#Function plus dict comprehension: category_totals(expenses) returns {category: total}.
#  Hint: a comprehension over the categories set, using sum(...) over a filtered generator inside.

def category_totals_loops(expenses):
    # Step 1: collect unique categories (replaces the set comprehension)
    unique_categories = {category for _, category, _ in expenses}

    # Step 2: for each category, add up its amounts (replaces the dict comprehension + sum)
    result = {}
    for category in unique_categories:
        total = sum(amount for _, expense_category, amount in expenses if expense_category == category)
        result[category] = total
    return result

def category_totals(expenses):
    unique_categories = {category for _, category, _ in expenses}
    return {category: sum(amount for _, expense_category, amount in expenses if expense_category == category) for category in unique_categories}

print(category_totals(expenses))


def category_totals_single_pass(expenses):
    result = {}
    for _, category, amount in expenses:
        result[category] = result.get(category, 0) + amount
    return result

print(category_totals_single_pass(expenses))

def category_totals_single_pass_defaultdict(expenses):
    result = defaultdict(int)
    for _, category, amount in expenses:
        result[category] += amount
    return dict(result)

print(f"category_totals_single_pass_defaultdict: {category_totals_single_pass_defaultdict(expenses)}")

def expenses_by_date(expenses):
    result = defaultdict(list)
    for date, category, _ in expenses:
        result[date].append(category)
    return dict(result)

print(f"expenses_by_date: {expenses_by_date(expenses)}")

def expenses_count_by_category(expenses):
    categories = [category for _, category, _ in expenses]
    return Counter(categories).most_common()[0]

print(f"expenses_count_by_category: {expenses_count_by_category(expenses)}")

#namedtuple, plus revision of sorted with a lambda: define Expense = namedtuple("Expense", ["date", "category", "amount"]). 
# Convert the list with a list comprehension, then sort by e.amount instead of item[2], and print each as 2026-12-03 rent: 15000 using the field names.
Expense = namedtuple("Expense", ["date", "category", "amount"])
def sort_named_tuple(expenses):
    #expenses_list = [Expense(date, category, amount) for date, category, amount in expenses]
    expenses_list = [Expense(*e) for e in expenses]
    sorted_expenses = sorted(expenses_list, key=lambda item:item.amount, reverse=True)
    biggest_expense = max(expenses_list, key=lambda item:item.amount)
    print(biggest_expense)
    for e in sorted_expenses:
        print(f"{e.date} {e.category}: {e.amount}")
    return {e.category: e.amount for e in expenses_list if e.amount == biggest_expense.amount}

print(sort_named_tuple(expenses))

#Step 5: using the namedtuple list, find the biggest expense with max(..., key=lambda e: e.amount), 
# and return e.category, e.amount. Expected: ('rent', 15000).


#Revision, sorted with a lambda: print the expenses sorted by amount, highest first, formatted as 2026-12-03 rent: 15000. Unpack the tuple in the for.
def sort_expenses(expenses):
  sorted_expenses = sorted(expenses, key=lambda item: item[2], reverse=True)
  for date, category, amount in sorted_expenses:
      print(f"{date} {category}: {amount}")

sort_expenses(expenses)

#Revision, tuple return: biggest_expense(expenses) returns (category, amount) using max with a key. Unpack it when printing.
def biggest_expense(expenses):
    _, category, amount = max(expenses, key=lambda item: item[2])
    return category, amount

print(biggest_expense(expenses))


def over_budget(expenses, limit=5000):
    return any(amount > limit for _, _, amount in expenses)

print(over_budget(expenses))
print(over_budget(expenses, limit=20000))

#Write total_for(expenses, *categories), returning the total spent across only the given categories:
def total_for(expenses, *categories):
    return sum(amount for _, expense_category, amount in expenses if expense_category in categories)
    total = 0
    for category in categories:
        total = total + sum(amount for _, expense_category, amount in expenses if expense_category == category)
    return total

print(total_for(expenses, "food", "travel"))
print(total_for(expenses, "rent"))