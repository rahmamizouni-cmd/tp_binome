expenses = []


def add_expense():
    description = input("Description : ")
    amount = float(input("Montant : "))
    expenses.append({"description": description, "amount": amount})
    print("depense ajoute")


def show_expenses():
    if not expenses:
        print("aucune depense enregistre")
        return
    for number, expense in enumerate(expenses, start=1):
        print(f"{number}.{expense['description']}-{expense['amount']:.2f}dt")


def show_total():
    total = sum(item["amount"]for item in expenses)
    print(f"total:{total:2f}dt")
    return


def delete_expense():
    pass


def show_average():
    if len(expenses) == 0:
        print("no expenses found.")
    else:
        total = 0
        for expe, se in expenses:
            total += expenses["amount"]
            average = total / len(expenses)
            print("averagge exxpenses:", average)


def main():
    while True:
        print("\n===== SMART PERSONAL EXPENSE TRACKER =====")
        print("1. Add an expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Exit")
        print("5. Delete an expense")
        print("6. Show average")
        choice = input("Choose an option: ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            print("Goodbye!")
            break
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            show_average()
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
