
import csv
import random
from pathlib import Path


# =====================================
# STEP 1: ERROR DATASET
# =====================================

error_data = {

    "NameError": {
        "solution": "Check whether the variable is defined before using it.",
        "templates": [
            "name '{name}' is not defined",
            "NameError: name '{name}' is not defined",
            "variable '{name}' is not defined",
            "undefined variable '{name}'",
            "name '{name}' was not declared",
            "cannot access name '{name}'",
            "name '{name}' is unknown",
            "undefined name '{name}'",
            "variable '{name}' not found",
            "name '{name}' does not exist"
        ]
    },

    "TypeError": {
        "solution": "Check the data types and convert values if necessary.",
        "templates": [
            "can only concatenate str (not int) to str",
            "unsupported operand type for {name}",
            "int object is not callable",
            "str object is not callable",
            "object of type int has no len()",
            "unsupported operand types for addition",
            "list indices must be integers",
            "must be str, not int",
            "not all arguments converted during string formatting",
            "can only concatenate str and str"
        ]
    },

    "IndexError": {
        "solution": "Check the list or sequence index before accessing it.",
        "templates": [
            "list index out of range",
            "tuple index out of range",
            "string index out of range",
            "index {name} is out of range",
            "sequence index out of range",
            "list assignment index out of range",
            "invalid list index",
            "array index out of range",
            "index out of bounds",
            "requested index does not exist"
        ]
    },

    "KeyError": {
        "solution": "Check whether the requested key exists in the dictionary.",
        "templates": [
            "'{name}'",
            "dictionary key '{name}' not found",
            "missing key '{name}'",
            "key '{name}' does not exist",
            "unknown dictionary key '{name}'",
            "requested key '{name}' is missing",
            "unable to find key '{name}'",
            "dictionary has no key '{name}'",
            "key lookup failed for '{name}'",
            "missing dictionary entry '{name}'"
        ]
    },

    "ValueError": {
        "solution": "Check the input value and ensure it has the expected format.",
        "templates": [
            "invalid literal for int() with base 10: '{name}'",
            "could not convert string to float: '{name}'",
            "invalid value provided: '{name}'",
            "too many values to unpack",
            "not enough values to unpack",
            "invalid choice: '{name}'",
            "could not convert string to integer",
            "invalid literal for float conversion",
            "value must be a valid number",
            "invalid value for conversion: '{name}'"
        ]
    },

    "ZeroDivisionError": {
        "solution": "Check the denominator and never divide by zero.",
        "templates": [
            "division by zero",
            "integer division or modulo by zero",
            "float division by zero",
            "cannot divide {name} by zero",
            "zero division error",
            "denominator cannot be zero",
            "division operation failed because divisor is zero",
            "attempted modulo by zero",
            "cannot perform division with zero divisor",
            "division by zero is not allowed"
        ]
    },

    "FileNotFoundError": {
        "solution": "Check the file path and confirm that the file exists.",
        "templates": [
            "No such file or directory: '{name}'",
            "file '{name}' not found",
            "cannot open file '{name}'",
            "missing file '{name}'",
            "unable to locate '{name}'",
            "specified file does not exist: '{name}'",
            "file path '{name}' is invalid",
            "requested file '{name}' is missing",
            "cannot find the file '{name}'",
            "failed to open '{name}'"
        ]
    },

    "ModuleNotFoundError": {
        "solution": "Install the missing Python module using pip.",
        "templates": [
            "No module named '{name}'",
            "module '{name}' not found",
            "cannot import module '{name}'",
            "missing Python package '{name}'",
            "unable to find module '{name}'",
            "requested module '{name}' is unavailable",
            "Python package '{name}' is not installed",
            "import failed for module '{name}'",
            "module '{name}' is unavailable",
            "required module '{name}' is missing"
        ]
    },

    "AttributeError": {
        "solution": "Check whether the object supports the requested attribute or method.",
        "templates": [
            "'{name}' object has no attribute 'append'",
            "'{name}' object has no attribute 'split'",
            "object has no attribute '{name}'",
            "attribute '{name}' does not exist",
            "requested attribute '{name}' is missing",
            "class has no attribute '{name}'",
            "undefined object attribute '{name}'",
            "cannot access attribute '{name}'",
            "missing method '{name}'",
            "attribute lookup failed for '{name}'"
        ]
    },

    "SyntaxError": {
        "solution": "Check Python syntax, brackets, colons and quotation marks.",
        "templates": [
            "invalid syntax near '{name}'",
            "expected ':' after {name}",
            "unexpected EOF while parsing {name}",
            "unterminated string literal near '{name}'",
            "invalid syntax in {name}",
            "expected an expression before '{name}'",
            "unmatched parenthesis near '{name}'",
            "invalid syntax after '{name}'",
            "unexpected token '{name}'",
            "missing closing bracket near '{name}'"
        ]
    }
}


# =====================================
# STEP 2: VARIATIONS
# =====================================

names = [
    "total",
    "price",
    "student",
    "marks",
    "count"
]


# =====================================
# STEP 3: GENERATE DATASET
# =====================================

rows = []

for error_type, details in error_data.items():

    for template in details["templates"]:

        for name in names:

            message = template.format(name=name)

            rows.append({
                "error_message": message,
                "error_type": error_type,
                "solution": details["solution"]
            })


# =====================================
# STEP 4: SHUFFLE DATA
# =====================================

random.seed(42)
random.shuffle(rows)


# =====================================
# STEP 5: SAVE CSV
# =====================================

output_path = Path(__file__).with_name("python_errors.csv")

with open(output_path, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "error_message",
            "error_type",
            "solution"
        ]
    )

    writer.writeheader()
    writer.writerows(rows)


# =====================================
# STEP 6: VERIFY DATASET
# =====================================

print("=" * 45)
print("BUGSENSE AI - DATASET CREATED")
print("=" * 45)

print("Total Records:", len(rows))
print("Total Error Categories:", len(error_data))

for error_type in error_data:
    print(error_type, ":", sum(
        row["error_type"] == error_type for row in rows
    ))

print("\nDataset saved successfully!")
print("File:", output_path)
