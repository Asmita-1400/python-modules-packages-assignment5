# Python Modules and Packages Assignment

This project demonstrates how to create and use **Python modules and packages**.  
It includes custom modules for mathematical operations, string manipulation, and a package for handling billing operations with discounts and tax.

## Project Structure

modules_assignment
│
├── main.py
├── math_utils.py
├── string_utils.py
│
└── shop_package
    ├── __init__.py
    ├── discount.py
    └── billing.py


## Modules

### 1. math_utils.py
Contains functions for basic mathematical operations:
- add(a, b) → Returns addition of two numbers
- subtract(a, b) → Returns subtraction of two numbers
- square(x) → Returns square of a number

### 2. string_utils.py
Contains functions for string manipulation:
- capitalize_words(text) → Capitalizes each word
- reverse_string(text) → Reverses the string
- word_count(text) → Counts number of words

## Package: shop_package

### discount.py
- apply_discount(price, percent) → Applies percentage discount
- flat_discount(price) → Applies a fixed discount

### billing.py
- calculate_total(items) → Calculates total bill
- apply_tax(amount) → Adds tax to the total amount

### __init__.py
Allows importing functions directly from the package.

## How to Run

1. Open terminal in the project folder.
2. Run the following command:

```bash
python main.py
