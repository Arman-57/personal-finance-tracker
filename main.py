import pandas as pd
import csv
from datetime import datetime
from data_entry import get_amount, get_category, get_date, get_deascription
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
            df.to_csv(cls.CSV_FILE, index = False)
            
    @classmethod
    
    def add_entry(cls, date, amount, category, description):
        new_entry = {
            "date" : date,
            "amount" : amount,
            "category" : category,
            "description" : description
        }
        with open(cls. CSV_FILE, "a", newline="") as csvfile:
            write = csv.DictWriter(csvfile, fieldnames=cls.COLUMNS)
            write.writerow(new_entry)
            print("Entry added successfully")  
        
        
    @classmethod
    
    def get_transaction(cls, start_date, end_date):
        df = pd.read_csv(cls.CSV_FILE)
        df["date"] = pd.to_datetime(df["date"], format=CSV.FORMAT)
        df["amount"] = pd.to_numeric(df["amount"])
        start_date = datetime.strptime(start_date, CSV.FORMAT)
        end_date    = datetime.strptime(end_date, CSV.FORMAT)
        
        mask = (df["date"] >= start_date) & (df["date"] <= end_date)
        filtered_df = df.loc[mask]
        
        if filtered_df.empty:
            print("No transaction found in the given date enough")
        else:
            print(f"Transaction from {start_date.strftime(CSV.FORMAT)} to {end_date.strftime(CSV.FORMAT)}")
        print(filtered_df.to_string(index=False, formatters={"date" : lambda x: x.strftime(CSV.FORMAT)}
                )
              )
        
        total_income = filtered_df[filtered_df["category"] == "Income"] ["amount"].sum()
        total_expense= filtered_df[filtered_df["category"] == "Expense"] ["amount"].sum()
        print("\n Smmary")
        print(f"Total Income: ${total_income:.2f}")
        print(f"Total Expense: ${total_expense:.2f}")
        print(f"Net Savings: ${(total_income - total_expense):.2f}")
        return filtered_df
    
def add():
    
    CSV.initialize_csv()
    date = get_date("Enter the date of the transaction (dd-mm-yyyy) or enter for today's date: ", allow_default=True)
    amount = get_amount()
    category = get_category()
    description = get_deascription()
    CSV.add_entry(date,amount,category,description)


def plot_transactions(df):
    df = df.copy()

    df["date"] = pd.to_datetime(df["date"])
    df["amount"] = pd.to_numeric(df["amount"])

    df.set_index("date", inplace=True)

    # Create a complete daily date range
    date_range = pd.date_range(df.index.min(), df.index.max(), freq="D")

    income_df = (
        df[df["category"] == "Income"]["amount"]
        .resample("D")
        .sum()
        .reindex(date_range, fill_value=0)
    )

    expense_df = (
        df[df["category"] == "Expense"]["amount"]
        .resample("D")
        .sum()
        .reindex(date_range, fill_value=0)
    )

    plt.figure(figsize=(10, 5))

    plt.plot(date_range, income_df.values, label="Income", color="green")
    plt.plot(date_range, expense_df.values, label="Expense", color="red")

    plt.xlabel("Date")
    plt.ylabel("Amount")
    plt.title("Income and Expense Over Time")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.show()

    
        
def main():
    while True:
        print("\n1. Add a new Transaction")
        print("2. View transaction and summary within a date range")
        print("3. Exit")
        Choice = input("Enter your choice(1-3) ")
        
        if Choice == "1":
            add()
        elif Choice == "2":
            start_date = get_date("Enter the start date (dd-mm-yyyy)")
            end_date = get_date("Enter the end date (dd-mm-yyyy)")
            df = CSV.get_transaction(start_date, end_date)
            if input("Do you want to see a plot? (y/n)" ).lower() =="y":
                plot_transactions(df)
        elif Choice == "3":
            print("Existing.....")
            break
        else:
            print("Incvalid choice. Enter 1, 2, 3.")
            
if __name__ == "__main__":
    main()
 
 
    
