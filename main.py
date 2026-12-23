records = []
info = []
dues = []


expense_items = [

    ["Education", "School"],
    ["Education", "Private lessons"],
    ["Education", "Training"],
    ["Education", "University"],
    ["Education", "Courses"],
    ["Luxuries", "Games"],
    ["Luxuries", "Toys"],
    ["Food", "Food"],
    ["Food", "Junk food"],
    ["Food", "Healthy food"],
    ["Transportation", "Transportation"],
    ["Car", "Car expenses"],
    ["Car", "Fuel"],
    ["Supplements", "Whey protein"],
    ["Supplements", "Creatine"],
    ["Supplements", "Protein bars"],
    ["Health and personal", "Medicine"],
    ["Health and personal", "Insurance"],
    ["Health and personal", "Doctor fees"],
    ["Health and personal", "Self care"],
    ["Health and personal", "Clothes"],
    ["Health and personal", "Emergency"],
    ["Health and personal", "Kids care"],
    ["Hangouts", "Picnic"],
    ["Hangouts", "Hangouts"],
    ["House", "House expenses"],
    ["House", "Devices"],
    ["House", "Fix"],
    ["House", "Electronics"],
]

def read_lines_from_file(filename, show_error):
    lines = []
    try:
        f = open(filename, "r")
        for line in f:
            if line.strip() != "":
                lines.append(line.strip())
        f.close()
    except:
        if show_error == True:
            print("Cant open the file", filename)
    return lines

def print_and_save(text):
    print(text)
    f = open("output.txt", "a")
    f.write(text + "\n")
    f.close()

def get_inputs(names, label):
    print("Enter the values from: 1 - keyboard, 2 - file")
    way = input("Choose: ")
    values = []
    if way == "2":
        filename = input("File name: ")
        lines = read_lines_from_file(filename, True)
        if len(lines) == 0:
            return []
        for line in lines:
            parts = line.split(",")
            if parts[0] == label:
                values = parts[1:]
        if len(values) != len(names):
            print("Cant find a good line that starts with", label)
            return []
    else:
        for n in names:
            values.append(input(n + ": "))
    return values

def validate_amount(text):
    try:
        amount = float(text)
    except:
        print("Amount must be a number!")
        return -1
    if amount <= 0:
        print("Amount must be more than zero!")
        return -1
    return amount

def validate_month(text):
    if text.isdigit() == False:
        print("Month must be a number!")
        return -1
    month = int(text)
    if month < 1 or month > 12:
        print("Month must be between 1 and 12")
        return -1
    return month

def set_private_info():
    v = get_inputs(["Family name", "Number of members", "Secret pin"], "info")
    if len(v) == 0:
        return
    if v[1].isdigit() == False:
        print("Members must be a number")
        return
    info.clear()
    info.extend(v)
    f = open("info.txt", "w")
    f.write(v[0] + "," + v[1] + "," + v[2] + "\n")
    f.close()
    print("Info saved")

def calculate_loan():
    v = get_inputs(["Loan amount", "Interest rate per year (%)", "Number of years"], "loan")
    if len(v) == 0:
        return
    amount = validate_amount(v[0])
    rate = validate_amount(v[1])
    years = validate_amount(v[2])
    if amount == -1 or rate == -1 or years == -1:
        return
    total_interest = amount * rate / 100 * years
    total = amount + total_interest
    monthly = total / (years * 12)
    print_and_save("=" * 40)
    print_and_save("Loan of " + str(amount) + " for " + str(years) + " years")
    print_and_save("Total interest   = " + str(round(total_interest, 2)))
    print_and_save("Total to pay     = " + str(round(total, 2)))
    print_and_save("Monthly payment  = " + str(round(monthly, 2)))
    print_and_save("=" * 40)

def show_menu():
    print("")
    print("=" * 40)
    print("   Family Expense System")
    print("=" * 40)
    print("1 - Private information")
    print("2 - Add income")
    print("3 - Add expense")
    print("4 - Loan calculator")
    print("5 - show filtered expenses")
    print("6 - budget limit warning")
    print("7 - balance")
    print("8 - compare two months")
    print("9 - monthly summary")
    print("10 - saving tips")
    print("11 - Export report")
    print("0 - Exit")
    print("=" * 40)

def add_income():
    v = get_inputs(["Income source", "Amount", "Month (1-12)"], "income")
    if len(v) == 0:
        return
    amount = validate_amount(v[1])
    month = validate_month(v[2])
    if amount == -1 or month == -1:
        return
    records.append(["income", v[0], amount, month])
    save_data()
    print("Income added")

def save_data():
    f = open("data.txt", "w")
    for r in records:
        f.write(r[0] + "," + r[1] + "," + str(r[2]) + "," + str(r[3]) + "\n")
    f.close()

def load_data():
    for line in read_lines_from_file("data.txt", False):
        parts = line.split(",")
        records.append([parts[0], parts[1], float(parts[2]), int(parts[3])])

def add_expense():
    names = ["Month (1-12)"]
    for item in expense_items:
        names.append(item[0] + " - " + item[1])

    print("How much do you spend on each item? (press Enter or 0 to skip)")
    v = get_inputs(names, "expense")
    if len(v) == 0:
        return

    month = validate_month(v[0])
    if month == -1:
        return

    new_records = []
    for i in range(len(expense_items)):
        text = v[i + 1].strip()
        if text == "" or text == "0":
            continue
        amount = validate_amount(text)
        if amount == -1:
            return
        new_records.append(["expense", expense_items[i][1], amount, month])

    if len(new_records) == 0:
        print("No expenses entered")
        return

    records.extend(new_records)
    save_data()
    print(len(new_records), "expenses added")

def get_category_totals():
    totals = {}
    for r in records:
        if r[0] == "expense":
            if r[1] in totals:
                totals[r[1]] = totals[r[1]] + r[2]
            else:
                totals[r[1]] = r[2]
    return totals

def export_report():
    if len(records) == 0:
        print("Nothing to export")
        return
    income = 0
    expense = 0
    f = open("report.txt", "w")
    f.write("Family Expense Report\n")
    f.write("=" * 30 + "\n")
    for r in records:
        f.write(r[0] + " | " + r[1] + " | " + str(r[2]) + " | month " + str(r[3]) + "\n")
        if r[0] == "income":
            income = income + r[2]
        else:
            expense = expense + r[2]
    f.write("=" * 30 + "\n")
    f.write("Total income: " + str(income) + "\n")
    f.write("Total expense: " + str(expense) + "\n")
    f.write("Balance: " + str(income - expense) + "\n")
    f.close()
    print("Report saved in report.txt")


def filter_by_category(category):
    target = category.strip().lower()
    group_of = {}
    for item in expense_items:
        group_of[item[1]] = item[0]

    results = []
    for r in records:
        if r[0] != "expense":
            continue
        name = r[1].lower()
        group = group_of.get(r[1], "").lower()
        if name == target or group == target:
            results.append(r)
    return results


def show_filtered_expenses():
    category = input("""Category or item (Education, Luxuries, Food, Transportation, Car, Supplements, Health and personal, Hangouts, House): """).lower()
    results = filter_by_category(category)

    if len(results) == 0:
        print("No expense found for:", category)
        return

    print("\n--- Expenses:", category, "---")
    total = 0
    n = 1
    for r in results:
        print(n, "-", r[1], ":", r[2], "(month", r[3], ")")
        total = total + r[2]
        n = n + 1
    print("Total:", round(total, 2))


def category_total(category):
    total = 0.0
    for r in filter_by_category(category):
        total = total + r[2]
    return total


def budget_limit_warning():
    category = input("Category or item (Education, Luxuries, Food, ...): ")
    limit = validate_amount(input("Budget limit: "))
    if limit == -1:
        return

    total = category_total(category)

    if total == 0:
        print("No expense found for:", category)
    elif total > limit:
        print("WARNING:", category, "exceeded budget (", round(total, 2), "/", round(limit, 2), ")")
    elif total >= limit * 0.8:
        print("CAUTION:", category, "reached 80%+ of budget (", round(total, 2), "/", round(limit, 2), ")")
    else:
        print("OK:", category, "is within budget (", round(total, 2), "/", round(limit, 2), ")")

def balance():
    total_income = 0
    total_expense = 0
    for k in records:
        if k[0] == "income":
            total_income = total_income + k[2]
        elif k[0] == "expense":
            total_expense = total_expense + k[2]
    print("Total income :", round(total_income, 2))
    print("Total expense:", round(total_expense, 2))
    print("Balance      :", round(total_income - total_expense, 2))



def compare_months():
    month1 = validate_month(input("First month (1-12): "))
    month2 = validate_month(input("Second month (1-12): "))
    if month1 == -1 or month2 == -1:
        return

    total1 = 0
    total2 = 0
    for r in records:
        if r[0] == "expense":
            if r[3] == month1:
                total1 = total1 + r[2]
            if r[3] == month2:
                total2 = total2 + r[2]

    print("Month", month1, "expenses:", round(total1, 2))
    print("Month", month2, "expenses:", round(total2, 2))


def monthly_summary():
    month = validate_month(input("Month (1-12): "))
    if month == -1:
        return

    income = 0
    expense = 0
    for r in records:
        if r[3] == month:
            if r[0] == "income":
                income = income + r[2]
            else:
                expense = expense + r[2]

    print("Income  :", round(income, 2))
    print("Expenses:", round(expense, 2))
    print("Saved   :", round(income - expense, 2))


def saving_tips():
    month = validate_month(input("Month (1-12): "))
    if month == -1:
        return

    group_of = {}
    for item in expense_items:
        group_of[item[1]] = item[0]

    totals = {}
    for r in records:
        if r[0] == "expense" and r[3] == month:
            group = group_of.get(r[1], r[1])
            totals[group] = totals.get(group, 0) + r[2]

    if len(totals) == 0:
        print("No expenses found for month", month)
        return

    biggest = ""
    biggest_amount = 0
    for group in totals:
        if totals[group] > biggest_amount:
            biggest = group
            biggest_amount = totals[group]

    print("You spent the most on", biggest, "(", round(biggest_amount, 2), ")")
    print("Try to spend less on", biggest)



def main():
    load_data()
    print("Welcome to the Family Expense System")
    running = True
    while running == True:
        show_menu()
        choice = input("Choose: ")
        if choice == "1":
            set_private_info()
        elif choice == "2":
            add_income()
        elif choice == "3":
            add_expense()
        elif choice == "4":
            calculate_loan()
        elif choice =="5":
            show_filtered_expenses()
        elif choice == "6":
            budget_limit_warning()
        elif choice == "7":
            balance()
        elif choice == "8":
            compare_months()
        elif choice == "9":
            monthly_summary()
        elif choice == "10":
            saving_tips()
        elif choice == "11":
            export_report()
        elif choice == "0":
            running = False
            print("Goodbye!")
        else:
            print("Invalid choice")


main()
