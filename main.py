records = []
info = []
dues = []
members = []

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
    ["Bills", "Electricity"],
    ["Bills", "Water"],
    ["Bills", "Gas"],
    ["Bills", "Internet"],
    ["Bills", "Mobile"],
    ["House", "Rent"],
    ["House", "Cleaning supplies"],
    ["House", "Furniture"],
    ["Financial", "Installments"],
    ["Financial", "Savings groups"],
    ["Financial", "Charity"],
    ["Occasions", "Gifts"],
    ["Occasions", "Eid and Ramadan"],
    ["Occasions", "Travel"],
    ["Other", "Subscriptions"],
    ["Other", "Pets"],
    ["Other", "Other"],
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
    print("Enter the values from: 1 - keyboard, 2 - file")
    way = input("Choose: ")
    v = []
    names = []
    if way == "2":
        filename = input("File name: ")
        for line in read_lines_from_file(filename, True):
            parts = line.split(",")
            if parts[0] == "info":
                v = parts[1:]
            elif parts[0] == "members":
                names = [p.strip() for p in parts[1:] if p.strip() != ""]
    else:
        for label in ["Family name", "Number of members", "Secret pin"]:
            v.append(input(label + ": "))

    if len(v) != 3 or v[1].isdigit() == False:
        print("Wrong family info")
        return

    if way != "2":
        for i in range(int(v[1])):
            name = input("Name of member " + str(i + 1) + ": ").replace(",", " ").strip()
            names.append(name if name != "" else "Member" + str(i + 1))

    if len(names) != int(v[1]):
        print("Number of names must be", v[1])
        return

    info.clear()
    info.extend(v)
    members.clear()
    members.extend(names)
    f = open("info.txt", "w")
    f.write(",".join(v) + "\n")
    f.close()
    f = open("members.txt", "w")
    for name in members:
        f.write(name + "\n")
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
    print("12 - Expenses per person")
    print("0 - Exit")
    print("=" * 40)

def add_income():
    v = get_inputs([ "Amount", "Month (1-12)"], "income")
    if len(v) == 0:
        return
    amount = validate_amount(v[0])
    month = validate_month(v[1])
    if amount == -1 or month == -1:
        return
    records.append(["income", v[0], amount, month, "Family"])
    save_data()
    print("Income added")

def save_data():
    f = open("data.txt", "w")
    f.write(f"{'Type':<8}| {'Item':<20}| {'Amount':>10} | {'Month':<5} | Person\n")
    f.write("-" * 62 + "\n")
    for r in records:
        item = r[1]
        if r[0] == "income":
            item = "Income"
        f.write(f"{r[0]:<8}| {item:<20}| {r[2]:>10.2f} | {r[3]:<5} | {r[4]}\n")
    f.close()

def load_data():
    members.extend(read_lines_from_file("members.txt", False))
    for line in read_lines_from_file("data.txt", False):
        separator = "|" if "|" in line else ","
        parts = [p.strip() for p in line.split(separator)]
        if parts[0] != "income" and parts[0] != "expense":
            continue
        person = parts[4] if len(parts) > 4 else "Family"
        records.append([parts[0], parts[1], float(parts[2]), int(parts[3]), person])

def choose_person():
    print("Who spent?")
    print("0 - Family (shared)")
    for i in range(len(members)):
        print(i + 1, "-", members[i])
    choice = input("Choose: ")
    if choice.isdigit() == False or int(choice) > len(members):
        print("Invalid choice")
        return ""
    if choice == "0":
        return "Family"
    return members[int(choice) - 1]

def find_person(text):
    for name in members + ["Family"]:
        if name.lower() == text.strip().lower():
            return name
    return ""

def add_person_expenses(person, v):
    month = validate_month(v[0].strip())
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
        new_records.append(["expense", expense_items[i][1], amount, month, person])
    records.extend(new_records)
    save_data()
    print(len(new_records), "expenses added for", person)

def add_expense():
    print("Enter the values from: 1 - keyboard, 2 - file")
    way = input("Choose: ")
    if way == "2":
        filename = input("File name: ")
        for line in read_lines_from_file(filename, True):
            parts = line.split(",")
            if parts[0] != "expense":
                continue
            if len(parts) != len(expense_items) + 3 or find_person(parts[1]) == "":
                print("Bad line or unknown name:", line)
                continue
            add_person_expenses(find_person(parts[1]), parts[2:])
    else:
        person = choose_person()
        if person == "":
            return
        v = [input("Month (1-12): ")]
        print("How much was spent on each item? (press Enter or 0 to skip)")
        for item in expense_items:
            v.append(input(item[0] + " - " + item[1] + ": "))
        add_person_expenses(person, v)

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
    category = input(
        """Category or item (Education, Luxuries, Food, Transportation, 
        Car, Supplements, Health and personal, Hangouts, House, Bills, Financial, Occasions, Other): """).lower()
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

def person_summary():
    month = validate_month(input("Month (1-12): "))
    if month == -1:
        return
    totals = {}
    for r in records:
        if r[0] == "expense" and r[3] == month:
            totals[r[4]] = totals.get(r[4], 0) + r[2]
    if len(totals) == 0:
        print("No expenses found for month", month)
        return
    for person in totals:
        print(person, "spent", round(totals[person], 2))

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
        elif choice == "12":
            person_summary()
        elif choice == "0":
            running = False
            print("Goodbye!")
        else:
            print("Invalid choice")


main()
