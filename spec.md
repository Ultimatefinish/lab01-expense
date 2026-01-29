1. Problem Statement
You have been hired to build the backend logic for a personal finance application. Your specific task is to build the Logic Layer that manages a list of expenses.

This module will eventually be used by a Web Team (who will build a website) and a Mobile Team (who will build an app). Because of this, your code must be pure logic. It cannot assume there is a console to print to or a user to type input. It must simply take data in (via function arguments) and return data out (via return statements).

2. Functional Requirements
Your expense_logic.py file must implement the following:

The Data Structure
An Expense is a dictionary (or object) containing:

id (integer): A unique identifier.
amount (float): The cost of the expense.
category (string): e.g., "Food", "Transport", "Utilities".
date (string): e.g., "2023-10-27".
The Interface (Functions)
You must implement at least these three functions:

add_expense(amount, category, date): Creates a new expense dictionary, adds it to the internal list, and returns the created expense.
get_expenses_by_category(category): Returns a list of all expenses that match the given category.
calculate_total(): Returns the sum total of all recorded expenses.
3. The Rules
AI is the Builder: You are highly encouraged to use Cursor's Plan/Composer mode to generate the Python code.
You are the Architect: You must write the Specification and manage the Git process.
Constraint: The logic file must contain NO UI code (no print() or input() statements).
Why this constraint?

Separation of Concerns: If your logic function prints text, it is permanently tied to the terminal. You cannot use it in a Web App later.
Testability: It is very hard to test code that prints to the screen. It is easy to test code that returns values.
