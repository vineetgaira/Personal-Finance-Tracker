from datetime import datetime

DATE_FORMAT = "%d-%m-%Y"

CATEGORIES = {
    "I": "Income",
    "E": "Expense"
}


def get_date(prompt, allow_default=False):
    date_str = input(prompt).strip()

    # Default to today's date
    if allow_default and not date_str:
        return datetime.today().strftime(DATE_FORMAT)

    try:
        valid_date = datetime.strptime(date_str, DATE_FORMAT)
        return valid_date.strftime(DATE_FORMAT)   
    except ValueError:
        print("Invalid date format. Use dd-mm-yyyy.")
        return get_date(prompt, allow_default)


def get_amount():
    try:
        amount = float(input("Enter the amount: ").strip())

        if amount <= 0:
            raise ValueError("Amount must be greater than 0.")

        return amount

    except ValueError as e:
        print(f"Error: {e}")
        return get_amount()


def get_category():
    category = input("Enter category ('I' for Income, 'E' for Expense): ").strip().upper()

    if category in CATEGORIES:
        return CATEGORIES[category]

    print("Invalid category. Enter 'I' or 'E'.")
    return get_category()   


def get_description():
    return input("Enter description: ").strip()