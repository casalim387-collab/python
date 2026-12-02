expenses = []


def add_expense():
    description = input("Description : ")
    amount = float(input("Montant : "))

    expenses.append({
        "description": description,
        "amount": amount
    })

    print("Depense ajoutee !")


def show_expenses():
    if not expenses:
        print("Aucune depense enregistree.")
        return
    for number, expense in enumerate(expenses, start=1):
        print(f"{number}. {expense['description']} - "
<<<<<<< HEAD
        f"{expense['amount']:.2f}")
        
    def liste():
        carres=[]
    for i in range(1,21):
        carres.append(i**2)
    print(carres)

def fact():
    res=1
    for i in range(2,n+1):
        res*=i
    return res
n=int(input("donner n"))
f=0
for j in range(n+1):
    f+=fact(j)
print(f)    
        
=======
              f"{expense['amount']:.2f}")


>>>>>>> ab900e86d826b8517279a2d9edf30e1f1d805bda
def show_total():
    total = sum(item["amount"] for item in expenses)
    print(f"Total : {total:.2f}")


def delete_expense():
    if not expenses:
        print("No expenses to delete.")
        return
    for number, expense in enumerate(expenses, start=1):
        print(f"{number}. {expense['description']}")
    choice = input("Expense number to delete: ")
    if not choice.isdigit():
        print("Invalid expense number.")
        return
    index = int(choice) - 1
    if 0 <= index < len(expenses):
        removed = expenses.pop(index)
        print(f"Deleted: {removed['description']}")
    else:
        print("Invalid expense number.")


def show_average():
    if not expenses:
        print("No expenses recorded.")
        return
    total = sum(item["amount"] for item in expenses)
    average = total / len(expenses)
    print(f"Average expense: {average:.2f}")


def main():
    while True:
        print("\n===== PERSONAL BUDGET MANAGER =====")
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
