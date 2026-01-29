"""
Expense Logic Layer
Manages a list of expenses for a personal finance application.
"""

# Internal list to store all expenses
_expenses = []
# Counter for generating unique IDs
_next_id = 1


def add_expense(amount, category, date):
    """
    Creates a new expense dictionary, adds it to the internal list, and returns the created expense.
    
    Args:
        amount (float): The cost of the expense
        category (string): The category of the expense (e.g., "Food", "Transport", "Utilities")
        date (string): The date of the expense (e.g., "2023-10-27")
    
    Returns:
        dict: The created expense dictionary containing id, amount, category, and date
    """
    global _next_id
    
    expense = {
        'id': _next_id,
        'amount': float(amount),
        'category': str(category),
        'date': str(date)
    }
    
    _expenses.append(expense)
    _next_id += 1
    
    return expense


def get_expenses_by_category(category):
    """
    Returns a list of all expenses that match the given category.
    
    Args:
        category (string): The category to filter expenses by
    
    Returns:
        list: A list of expense dictionaries matching the given category
    """
    return [expense for expense in _expenses if expense['category'] == category]


def calculate_total():
    """
    Returns the sum total of all recorded expenses.
    
    Returns:
        float: The sum of all expense amounts
    """
    return sum(expense['amount'] for expense in _expenses)