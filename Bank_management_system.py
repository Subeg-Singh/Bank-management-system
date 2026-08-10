import time
import random

gap = "\n" * 6


class Account:
    def __init__(self, name, age, income, acc_no, pin, balance):

        self.name = name
        self.age = age
        self.income = income
        self.acc_no = acc_no
        self.pin = pin
        self.balance = balance

    def display_details(self):

        check = self.check_pin()
        if not check:
            print("⚠️  Pin verification failed. Cannot view customer details.", end=gap)
            return None

        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Income: {self.income}")
        print(f"Account Number: {self.acc_no}")
        print(f"Balance: {self.balance}", end=gap)

    def deposit(self, amount):

        check = self.check_pin()

        if not check:
            print("⚠️  Pin verification failed. Cannot deposit money.", end=gap)
            return

        if amount <= 0:
            print("Deposit amount must be greater than zero.", end=gap)
            return

        self.balance += amount

        with open("bank.txt", "r") as f:
            lines = f.readlines()

        with open("bank.txt", "w") as f:
            for line in lines:
                if line.split(",")[3].strip() == str(self.acc_no):
                    f.write(
                        f"{self.name},{self.age},{self.income},{self.acc_no},{self.pin},{self.balance}\n"
                    )
                else:
                    f.write(line)

    def withdraw(self, amount):

        check = self.check_pin()

        if not check:
            print("⚠️  Pin verification failed. Cannot withdraw money.", end=gap)
            return

        if amount > self.balance:
            print("⚠️  Insufficient balance.", end=gap)
            return

        if amount <= 0:
            print("⚠️  Withdrawal amount must be greater than zero.", end=gap)
            return

        self.balance -= amount

        with open("bank.txt", "r") as f:
            lines = f.readlines()

        with open("bank.txt", "w") as f:
            for line in lines:
                if line.split(",")[3].strip() == str(self.acc_no):
                    f.write(
                        f"{self.name},{self.age},{self.income},{self.acc_no},{self.pin},{self.balance}\n"
                    )
                else:
                    f.write(line)

    def check_balance(self):

        check = self.check_pin()
        if not check:
            print("⚠️  Pin verification failed. Cannot check balance.", end=gap)
            return

        print(f"Balance for account number {self.acc_no} is {self.balance}.", end=gap)

    def dlt_customer(self):

        check = self.check_pin()

        if not check:
            print("⚠️  Pin verification failed. Cannot delete customer.", end=gap)
            return

        with open("bank.txt", "r") as f:

            lines = f.readlines()
            new_lines = []
            found = False

            for line in lines:

                if line.split(",")[3].strip() == str(self.acc_no):
                    found = True

                else:
                    new_lines.append(line)

            if not found:
                print(f"⚠️  Customer with account number {self.acc_no} not found.", end=gap)
                return

        with open("bank.txt", "w") as f:
            f.writelines(new_lines)

        print(
            f"Customer with account number {self.acc_no} has been deleted successfully.",
            end=gap,
        )

    def save_to_file(self):

        with open("bank.txt", "a") as f:
            f.write(
                f"{self.name},{self.age},{self.income},{self.acc_no},{self.pin},{self.balance}\n"
            )

    def calculate_income_tax(self):

        check = self.check_pin()
        if not check:
            print("⚠️  Pin verification failed. Cannot calculate income tax.", end=gap)
            return None

        taxable_income = self.income - 75000

        if taxable_income < 0:
            taxable_income = 0

        tax = 0

        # Slab-wise tax calculation
        if taxable_income <= 400000:
            tax = 0

        elif taxable_income <= 800000:
            tax = (taxable_income - 400000) * 0.05

        elif taxable_income <= 1200000:
            tax = (400000 * 0.05) + (taxable_income - 800000) * 0.10

        elif taxable_income <= 1600000:
            tax = (400000 * 0.05) + (400000 * 0.10) + (taxable_income - 1200000) * 0.15

        elif taxable_income <= 2000000:
            tax = (
                (400000 * 0.05)
                + (400000 * 0.10)
                + (400000 * 0.15)
                + (taxable_income - 1600000) * 0.20
            )

        elif taxable_income <= 2400000:
            tax = (
                (400000 * 0.05)
                + (400000 * 0.10)
                + (400000 * 0.15)
                + (400000 * 0.20)
                + (taxable_income - 2000000) * 0.25
            )

        else:
            tax = (
                (400000 * 0.05)
                + (400000 * 0.10)
                + (400000 * 0.15)
                + (400000 * 0.20)
                + (400000 * 0.25)
                + (taxable_income - 2400000) * 0.30
            )

        # Section 87A Rebate
        if self.income <= 1275000:
            tax = 0

        # Marginal Relief
        elif self.income <= 1294118:
            excess_income = self.income - 1275000

            if tax > excess_income:
                tax = excess_income

        # 4% Health & Education Cess
        tax += tax * 0.04

        return round(tax, 2)

    def check_pin(self):

        tries = 0

        while tries < 3:

            try:

                pin = int(input("Enter your pin again:"))

            except ValueError:
                print("⚠️  PIN must contain only numbers.", end=gap)
                continue

            if pin == self.pin:
                print("== Pin verification successful ==")
                return True

            tries += 1
            print(f"Incorrect pin. You have {3-tries} tries left.")

        print(
            "⚠️  You have exceeded the maximum number of tries. Please try again later.",
            end=gap,
        )
        time.sleep(300)
        return False


def generate_acc_no():

    while True:
        acc_no = random.randint(10000000, 99999999)

        try:
            with open("bank.txt", "r") as f:
                lines = f.readlines()

        except FileNotFoundError:
            return (
                acc_no  # If the file doesn't exist, return the generated account number
            )

        exists = False

        for line in lines:
            if line.split(",")[3].strip() == str(acc_no):
                exists = True
                break

        if not exists:
            return acc_no


def generate_pin():
    return random.randint(1000, 9999)


def create_account():

    name = input("Enter name: ")

    try:
        age = int(input("Enter age: "))
    except ValueError:
        print("⚠️  Age must be a number.", end=gap)
        return None

    if age < 18:
        print("⚠️  You must be at least 18 years old to create an account.", end=gap)
        return None

    try:
        income = int(input("Enter income: "))
    except ValueError:
        print("⚠️  Income must be a number.", end=gap)
        return None

    balance = 0

    acc_no = generate_acc_no()
    pin = generate_pin()

    customer = Account(name, age, income, acc_no, pin, balance)

    print("\nAccount created successfully!")
    print("Account Number:", acc_no)
    print("PIN:", pin, end=gap)

    return customer


def read_data(acc_no):

    try:
        with open("bank.txt", "r") as f:
            lines = f.readlines()

    except FileNotFoundError:
        lines = []

    for line in lines:

        data = line.strip().split(",")
        if data[3].strip() == str(acc_no):
            return Account(
                data[0],
                int(data[1]),
                int(data[2]),
                int(data[3]),
                int(data[4]),
                int(data[5]),
            )

    return None


while True:

    try:

        choice = int(
            input(
                """========= BANK MANAGEMENT SYSTEM =========
1. Create Customer Account
2. Deposit Money
3. Withdraw Money
4. Check Balance
5. Calculate Income Tax
6. View Customer Details
7. Delete Customer
8. Exit 

Enter your choice:"""
            )
        )

    except ValueError:
        print("⚠️  Invalid input. Please enter a number between 1 and 8.", end=gap)
        continue

    if choice == 1:

        customer = create_account()

        if customer is None:
            print("⚠️  Failed to create customer account.", end=gap)
        else:
            customer.save_to_file()

    elif choice == 2:

        acc_no = int(input("Enter your account number to deposit money:"))
        amount = int(input("Enter the amount to deposit:"))
        customer = read_data(acc_no)

        if customer is None:
            print(f"⚠️  Customer with account number {acc_no} not found.", end=gap)

        else:
            old_balance = customer.balance

            customer.deposit(amount)

            if customer.balance > old_balance:
                print(
                    f"Amount {amount} deposited successfully. New balance is {customer.balance}.",
                    end=gap,
                )

    elif choice == 3:

        acc_no = int(input("Enter your account number to withdraw money:"))
        customer = read_data(acc_no)
        amount = int(input("Enter the amount to withdraw:"))

        if customer is None:

            print(f"⚠️  Customer with account number {acc_no} not found.", end=gap)
            continue

        else:
            old_balance = customer.balance

            customer.withdraw(amount)

            if customer.balance < old_balance:
                print(
                    f"Amount {amount} withdrawn successfully. New balance is {customer.balance}.",
                    end=gap,
                )

    elif choice == 4:

        acc_no = int(input("Enter your account number to check balance:"))
        customer = read_data(acc_no)
        if customer is None:
            print(f"⚠️  Customer with account number {acc_no} not found.", end=gap)
        else:
            customer.check_balance()

    elif choice == 5:

        acc_no = int(input("Enter your account number to calculate income tax:"))
        customer = read_data(acc_no)
        if customer is None:
            print(f"⚠️  Customer with account number {acc_no} not found.", end=gap)
        else:
            tax = customer.calculate_income_tax()
            print(
                f"Calculated income tax for account number {acc_no} is {tax}.", end=gap
            )

    elif choice == 6:

        acc_no = int(input("Enter your account number to view details:"))
        customer = read_data(acc_no)
        if customer is None:
            print(f"⚠️  Customer with account number {acc_no} not found.", end=gap)
        else:
            customer.display_details()

    elif choice == 7:

        acc_no = int(input("Enter the account number of the customer to delete:"))
        customer = read_data(acc_no)
        if customer is None:
            print(f"⚠️  Customer with account number {acc_no} not found.", end=gap)
        else:
            customer.dlt_customer()

    elif choice == 8:
        print("Thank you for using Bank Management System.", end=gap)
        break

    elif choice >= 8:
        print('⚠️  Please enter a choice between 1 to 8.',end=gap)