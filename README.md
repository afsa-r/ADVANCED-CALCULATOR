# Advanced Calculator - Expression Conversion & Evaluation

A beautiful, user-friendly web application for evaluating arithmetic expressions with support for infix, postfix, and prefix notation conversion.

## Features

- ✅ **Stack-based Expression Evaluation** - Uses Stack ADT for accurate expression parsing
- ✅ **Notation Conversion** - Converts between infix, postfix (RPN), and prefix (Polish) notations
- ✅ **Full Operator Support** - Supports `+`, `-`, `*`, `/`, and `^` (exponentiation)
- ✅ **Parentheses Handling** - Proper support for parentheses and operator precedence
- ✅ **Unary Minus** - Handles negative numbers correctly
- ✅ **Error Handling** - Detects mismatched parentheses, invalid operators, and division by zero
- ✅ **Modern Web UI** - Beautiful, responsive design that works on all devices

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the Flask server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

## Usage

1. Enter an arithmetic expression in the input field (infix notation)
2. Click "Calculate" or press Enter
3. View the result and converted notations:
   - **Result**: The evaluated value
   - **Infix Expression**: Your original input
   - **Postfix (RPN)**: Reverse Polish Notation conversion
   - **Prefix (Polish)**: Polish Notation conversion

### Example Expressions

- `3 + 4 * 2` - Basic arithmetic
- `(3 + 4) * 2` - With parentheses
- `2 ^ 3 ^ 2` - Exponentiation (right-associative)
- `-3 + 4 * (2 - 5)^2 / 3.5` - Complex expression with unary minus

### Quick Buttons

Use the quick buttons to easily insert operators and parentheses into your expression.

### Example Buttons

Click any example button to load a sample expression and see it calculated automatically.

## Technical Details

### Stack Implementation
- Uses Shunting Yard algorithm for infix to postfix conversion
- Stack-based evaluation for both postfix and prefix expressions

### Operator Precedence
- `^` (exponentiation): Precedence 4, Right-associative
- `*`, `/`: Precedence 3, Left-associative
- `+`, `-`: Precedence 2, Left-associative
- Unary minus: Precedence 5, Right-associative

### Error Handling
The calculator detects and reports:
- Mismatched parentheses
- Invalid tokens/operators
- Division by zero
- Malformed expressions
- Missing operands

## Project Structure

```
DS/
├── app.py                    # Flask web application
├── advanced_calculator.py    # Core calculator logic
├── requirements.txt          # Python dependencies
├── templates/
│   └── index.html           # Main HTML template
└── static/
    ├── style.css            # Stylesheet
    └── script.js            # JavaScript for interactivity
```

## Technologies Used

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Algorithm**: Shunting Yard Algorithm for expression parsing

## License

This project is open source and available for educational purposes.

