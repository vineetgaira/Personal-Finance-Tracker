import pandas as pd
import csv
from datetime import datetime
from data_entry import get_amount, get_category, get_date, get_description
import matplotlib.pyplot as plt


class CSV:
    CSV_FILE = "finance_data.csv"
    COLUMNS = ["date", "amount", "category", "description"]
    FORMAT = "%d-%m-%Y"  
    @classmethod
    def initialize_csv(cls):
        try:
            pd.read_csv(cls.CSV_FILE)
        except FileNotFoundError:
            df = pd.DataFrame(columns=cls.COLUMNS)
            df.to_csv(cls.CSV_FILE, index=False)

    @classmethod
    def add_entry(cls, date, amount, category, description):
        new_entry = {
            "date": date,
            "amount": amount,
            "category": category,
            "description": description,
        }
        with open(cls.CSV_FILE, "a", newline="") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=cls.COLUMNS)
            writer.writerow(new_entry)
        print("Entry added successfully")

    @classmethod
    def get_transactions(cls, start_date, end_date):
        df = pd.read_csv(cls.CSV_FILE)

        if df.empty:
            print("No data available.")
            return df

        
        df["date"] = pd.to_datetime(df["date"], format=cls.FORMAT)

        
        start_date = datetime.strptime(start_date, cls.FORMAT)
        end_date = datetime.strptime(end_date, cls.FORMAT)

        
        mask = (df["date"] >= start_date) & (df["date"] <= end_date)
        filtered_df = df.loc[mask].copy()

        if filtered_df.empty:
            print("No transactions found in the given date range.")
            return filtered_df

        print(
            f"\nTransactions from {start_date.strftime(cls.FORMAT)} to {end_date.strftime(cls.FORMAT)}"
        )

        print(
            filtered_df.to_string(
                index=False,
                formatters={"date": lambda x: x.strftime(cls.FORMAT)},
            )
        )

       
        total_income = filtered_df[filtered_df["category"] == "Income"]["amount"].sum()
        total_expense = filtered_df[filtered_df["category"] == "Expense"]["amount"].sum()

        print("\nSummary:")
        print(f"Total Income: ₹{total_income:.2f}")
        print(f"Total Expense: ₹{total_expense:.2f}")
        print(f"Net Savings: ₹{(total_income - total_expense):.2f}")

        return filtered_df


def add():
    CSV.initialize_csv()

    date = get_date(
        "Enter the date (dd-mm-yyyy) or press Enter for today: ",
        allow_default=True,
    )
    amount = get_amount()
    category = get_category()
    description = get_description()

    CSV.add_entry(date, amount, category, description)


def plot_transactions(df):
    if df.empty:
        print("No data to plot.")
        return

    df = df.copy()
    df.set_index("date", inplace=True)

    
    income_df = df[df["category"] == "Income"].resample("D")["amount"].sum()
    expense_df = df[df["category"] == "Expense"].resample("D")["amount"].sum()

    plt.figure(figsize=(10, 5))
    plt.plot(income_df.index, income_df.values, label="Income")
    plt.plot(expense_df.index, expense_df.values, label="Expense")

    plt.xlabel("Date")
    plt.ylabel("Amount")
    plt.title("Income vs Expense Over Time")
    plt.legend()
    plt.grid(True)
    plt.show()


def main():
    CSV.initialize_csv()

    while True:
        print("\n1. Add a new transaction")
        print("2. View transactions and summary")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            add()

        elif choice == "2":
            start_date = get_date("Enter start date (dd-mm-yyyy): ")
            end_date = get_date("Enter end date (dd-mm-yyyy): ")

            df = CSV.get_transactions(start_date, end_date)

            if not df.empty:
                if input("\nShow plot? (y/n): ").lower() == "y":
                    plot_transactions(df)

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()