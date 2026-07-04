# 💰 Personal Finance Tracker

A command-line personal finance tracker built in Python — created as a **practice/learning project** to explore CSV-based data persistence, date filtering with `pandas`, and data visualization with `matplotlib`.

> 🧪 **Status:** Practice Project — built for learning purposes, not a production-grade financial management tool.

---

## 📸 Preview

```
1. Add a new transaction
2. View transactions and summary
3. Exit
Enter your choice (1-3): 1
Enter the date (dd-mm-yyyy) or press Enter for today: 04-04-2026
Enter the amount: 5000
Enter category ('I' for Income, 'E' for Expense): I
Enter description: Gambling
Entry added successfully

1. Add a new transaction
2. View transactions and summary
3. Exit
Enter your choice (1-3): 2
Enter start date (dd-mm-yyyy): 01-01-2025
Enter end date (dd-mm-yyyy): 31-12-2026

Transactions from 01-01-2025 to 31-12-2026
      date   amount category description
01-02-2025  12500.0   Income       Wages
01-04-2026   1200.0  Expense       Shoes
01-04-2026    500.0   Income         gig
04-04-2026   5000.0   Income   Gambling

Summary:
Total Income: ₹18000.00
Total Expense: ₹1200.00
Net Savings: ₹16800.00

Show plot? (y/n): y
```

*(Selecting "y" opens a Matplotlib window plotting Income vs. Expense over time.)*

---

## ✨ Features

| Feature | Description |
|---|---|
| ➕ **Add Transactions** | Log income or expense entries with a date, amount, category, and description |
| 📅 **Smart Date Handling** | Press Enter to default to today's date, or enter a custom `dd-mm-yyyy` date |
| 💾 **CSV Persistence** | All transactions are stored in a simple `finance_data.csv` file — auto-created on first run |
| 🔍 **Date Range Filtering** | View all transactions between any two dates |
| 📊 **Automatic Summary** | Instantly calculates Total Income, Total Expense, and Net Savings for the selected range |
| 📈 **Visual Trends** | Optionally plot Income vs. Expense over time as a line chart using `matplotlib` |
| ✅ **Input Validation** | Every prompt (date, amount, category) rejects invalid input and re-asks until it's valid |
| 🔁 **Menu-Driven Loop** | Simple numbered menu to add entries, view summaries, or exit — runs until you choose to quit |

---

## 🛠️ How It Works

The program flows through a repeating menu cycle:

```
┌─────────────────┐     ┌──────────────────────┐     ┌───────────────────────┐
│   Main Menu      │ ──▶ │   Add Transaction     │ ──▶ │   Save to CSV          │
│   (main.py)       │     │  (data_entry.py)     │     │   (CSV class)          │
└─────────────────┘     └──────────────────────┘     └───────────────────────┘
         │
         ▼
┌─────────────────┐     ┌──────────────────────┐     ┌───────────────────────┐
│  View Summary     │ ──▶ │  Filter by Date Range │ ──▶ │  Optional Plot         │
│  (get_transactions)│    │  (pandas mask)        │     │  (matplotlib)          │
└─────────────────┘     └──────────────────────┘     └───────────────────────┘
```

### 1. `data_entry.py`
Handles all user input collection, each with built-in validation and recursive re-prompting on bad input:
- **`get_date(prompt, allow_default)`** — Validates a `dd-mm-yyyy` date, or defaults to today's date if the input is left blank (only when adding a new entry).
- **`get_amount()`** — Ensures the entered amount is a valid, positive number.
- **`get_category()`** — Maps shorthand input (`I` / `E`) to full category names (`Income` / `Expense`) via the `CATEGORIES` dictionary.
- **`get_description()`** — Captures a free-text description for the transaction.

### 2. `CSV` class (in `main.py`)
A small class that wraps all CSV file operations using `pandas` and Python's built-in `csv` module:
- **`initialize_csv()`** — Creates `finance_data.csv` with the correct headers (`date`, `amount`, `category`, `description`) if it doesn't already exist.
- **`add_entry()`** — Appends a new transaction row to the CSV file.
- **`get_transactions(start_date, end_date)`** — Loads the CSV into a DataFrame, converts the `date` column to proper datetime objects, filters rows within the given date range using a boolean mask, prints the filtered table, and calculates income/expense/savings totals.

### 3. `add()`
Orchestrates a full "add transaction" flow — initializes the CSV if needed, then walks the user through date, amount, category, and description prompts before saving the entry.

### 4. `plot_transactions(df)`
- Sets the `date` column as the DataFrame index.
- Resamples Income and Expense entries by day (`resample("D")`) and sums them, so multiple same-day transactions are combined into a single point.
- Plots both series as line charts on the same graph using `matplotlib`, labeled and gridded for readability.

### 5. `main()`
- Initializes the CSV on startup.
- Runs a menu loop with three options: **Add a transaction**, **View transactions and summary**, or **Exit**.
- For option 2, prompts for a start and end date, fetches the filtered transactions, and offers to show the income vs. expense plot.

---

## 📦 Requirements

- Python 3.6+
- [`pandas`](https://pypi.org/project/pandas/) — CSV handling, date filtering, and aggregation
- [`matplotlib`](https://pypi.org/project/matplotlib/) — plotting income vs. expense trends

Install dependencies:

```bash
pip install pandas matplotlib
```

---

## 🚀 Usage

```bash
python main.py
```

Then just follow the menu:
1. **Add a new transaction** — log an income or expense entry
2. **View transactions and summary** — enter a date range to see filtered entries, totals, and an optional chart
3. **Exit** — quit the program

---

## 🗂️ Data Format

All transactions are stored in `finance_data.csv` with the following columns:

| Column | Description |
|---|---|
| `date` | Transaction date in `dd-mm-yyyy` format |
| `amount` | Transaction amount (positive number) |
| `category` | Either `Income` or `Expense` |
| `description` | Free-text note about the transaction |

The file is created automatically the first time you run the program, so no manual setup is required.

---

## 🧠 What This Project Demonstrates (Learning Goals)

This project was built to practice:
- ✅ Using `pandas` DataFrames for reading, filtering, and aggregating tabular data
- ✅ Working with dates: parsing, formatting, and range-based filtering with `datetime` and `pandas.to_datetime`
- ✅ Persisting structured data to disk using CSV files with the `csv` module
- ✅ Building recursive input-validation functions that keep prompting until valid data is given
- ✅ Organizing code with a class (`CSV`) to group related file operations together
- ✅ Visualizing time-series data with `matplotlib`, including resampling for daily aggregation
- ✅ Designing a simple menu-driven CLI application loop

---

## ⚠️ Disclaimer

This is a **practice/educational project**. It's a great sandbox for learning `pandas` and `matplotlib`, but it hasn't been built with the validation, security, or backup safeguards you'd want in a real personal finance tool — treat the CSV file as sample data, not your actual financial records.

---

## 📄 License

Free to use for learning and practice purposes.
