"""
Advanced Calculator with Expression Conversion & Evaluation

Features:
- Parse infix expressions and tokenize numbers (ints/floats), operators, parentheses
- Convert infix -> postfix (RPN) using Shunting Yard (supports unary minus)
- Convert infix -> prefix via reversal trick
- Evaluate postfix and prefix expressions
- Support operators: +, -, *, /, ^
- Proper operator precedence and associativity (^ is right-associative)
- Error handling for mismatched parentheses, invalid tokens, division by zero
- CLI REPL with options to show postfix/prefix and to evaluate

Usage:
> python advanced_calculator.py
Enter expressions like:
  -3 + 4 * (2 - 5)^2 / 3.5
Commands: 'quit' or 'exit' to leave

"""
import re
import math
from typing import List, Tuple

# Tokenization
TOKEN_REGEX = re.compile(r"\s*(\d*\.\d+|\d+|[+\-*/^()])\s*")

class CalcError(Exception):
    pass

OPERATORS = {
    '+': {'prec': 2, 'assoc': 'L'},
    '-': {'prec': 2, 'assoc': 'L'},
    '*': {'prec': 3, 'assoc': 'L'},
    '/': {'prec': 3, 'assoc': 'L'},
    '^': {'prec': 4, 'assoc': 'R'},
    'u-': {'prec': 5, 'assoc': 'R'},  # unary minus higher precedence
}

NUMBER = 'NUMBER'


def tokenize(expr: str) -> List[str]:
    """Return list of tokens (numbers, operators, parentheses).

    Recognizes unary minus and emits 'u-' token for it.
    """
    pos = 0
    tokens = []
    last_token = None
    while pos < len(expr):
        m = TOKEN_REGEX.match(expr, pos)
        if not m:
            raise CalcError(f"Invalid token near: '{expr[pos:]}'")
        tok = m.group(1)
        pos = m.end()

        # distinguish unary minus
        if tok == '-' and (last_token is None or (last_token in OPERATORS or last_token == '(')):
            tokens.append('u-')
            last_token = 'u-'
            continue

        if re.fullmatch(r"\d*\.\d+|\d+", tok):
            tokens.append(tok)
            last_token = NUMBER
        else:
            tokens.append(tok)
            last_token = tok
    return tokens


def infix_to_postfix(tokens: List[str]) -> List[str]:
    """Shunting Yard algorithm. Returns postfix token list."""
    output = []
    stack: List[str] = []

    for tok in tokens:
        if re.fullmatch(r"\d*\.\d+|\d+", tok):
            output.append(tok)
        elif tok in OPERATORS:
            while stack and stack[-1] in OPERATORS:
                top = stack[-1]
                if ((OPERATORS[tok]['assoc'] == 'L' and OPERATORS[tok]['prec'] <= OPERATORS[top]['prec']) or
                    (OPERATORS[tok]['assoc'] == 'R' and OPERATORS[tok]['prec'] < OPERATORS[top]['prec'])):
                    output.append(stack.pop())
                else:
                    break
            stack.append(tok)
        elif tok == '(':
            stack.append(tok)
        elif tok == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            if not stack:
                raise CalcError('Mismatched parentheses: no matching (')
            stack.pop()  # pop '('
        else:
            raise CalcError(f'Unknown token: {tok}')

    while stack:
        top = stack.pop()
        if top in ('(', ')'):
            raise CalcError('Mismatched parentheses')
        output.append(top)

    return output


def infix_to_prefix(tokens: List[str]) -> List[str]:
    """Convert infix tokens to prefix by reversing, swapping (), running shunting yard, then reversing result."""
    # reverse tokens and swap parentheses
    rev = []
    for tok in reversed(tokens):
        if tok == '(':
            rev.append(')')
        elif tok == ')':
            rev.append('(')
        else:
            rev.append(tok)
    # Now get postfix of reversed
    postfix_rev = infix_to_postfix(rev)
    # reverse postfix_rev to get prefix
    prefix = list(reversed(postfix_rev))
    return prefix


def eval_postfix(tokens: List[str]) -> float:
    stack: List[float] = []
    for tok in tokens:
        if re.fullmatch(r"\d*\.\d+|\d+", tok):
            stack.append(float(tok))
        elif tok == 'u-':
            if not stack:
                raise CalcError('Unary minus missing operand')
            val = stack.pop()
            stack.append(-val)
        elif tok in OPERATORS:
            if len(stack) < 2:
                raise CalcError('Not enough operands for operator ' + tok)
            b = stack.pop()
            a = stack.pop()
            res = apply_op(a, b, tok)
            stack.append(res)
        else:
            raise CalcError('Unknown token in evaluation: ' + str(tok))
    if len(stack) != 1:
        raise CalcError('Malformed expression: leftover stack ' + str(stack))
    return stack[0]


def apply_op(a: float, b: float, op: str) -> float:
    if op == '+':
        return a + b
    if op == '-':
        return a - b
    if op == '*':
        return a * b
    if op == '/':
        if b == 0:
            raise CalcError('Division by zero')
        return a / b
    if op == '^':
        try:
            return math.pow(a, b)
        except ValueError as e:
            raise CalcError('Invalid exponentiation: ' + str(e))
    raise CalcError('Unsupported operator: ' + op)


def eval_prefix(tokens: List[str]) -> float:
    # Evaluate prefix by scanning right-to-left
    stack: List[float] = []
    for tok in reversed(tokens):
        if re.fullmatch(r"\d*\.\d+|\d+", tok):
            stack.append(float(tok))
        elif tok == 'u-':
            if not stack:
                raise CalcError('Unary minus missing operand')
            val = stack.pop()
            stack.append(-val)
        elif tok in OPERATORS:
            if len(stack) < 2:
                raise CalcError('Not enough operands for operator ' + tok)
            a = stack.pop()
            b = stack.pop()
            stack.append(apply_op(a, b, tok))
        else:
            raise CalcError('Unknown token in evaluation: ' + str(tok))
    if len(stack) != 1:
        raise CalcError('Malformed expression: leftover stack ' + str(stack))
    return stack[0]


def tokens_to_string(tokens: List[str]) -> str:
    return ' '.join(tokens)


def calculate(expr: str, show_postfix: bool = True, show_prefix: bool = False) -> Tuple[float, str, str]:
    tokens = tokenize(expr)
    postfix = infix_to_postfix(tokens)
    prefix = infix_to_prefix(tokens)
    value = eval_postfix(postfix)
    postfix_str = tokens_to_string(postfix)
    prefix_str = tokens_to_string(prefix)
    if show_prefix:
        # allow evaluation using prefix too as a check
        val_prefix = eval_prefix(prefix)
        if abs(val_prefix - value) > 1e-9:
            raise CalcError('Prefix and postfix evaluations disagree')
    return value, postfix_str, prefix_str


def repl():
    print('Advanced Calculator — type "quit" or "exit" to leave')
    while True:
        try:
            expr = input('>> ').strip()
            if expr.lower() in ('quit', 'exit'):
                break
            if not expr:
                continue
            show_postfix = True
            show_prefix = True
            val, pf, pr = calculate(expr, show_postfix, show_prefix)
            print('Value:', val)
            if show_postfix:
                print('Postfix:', pf)
            if show_prefix:
                print('Prefix:', pr)
        except CalcError as e:
            print('Error:', e)
        except Exception as e:
            print('Unexpected error:', e)


if __name__ == '__main__':
    # Some quick demos
    examples = [
        '3 + 4 * 2 / (1 - 5) ^ 2 ^ 3',
        '-3 + 4',
        '2 ^ 3 ^ 2',
        '3 + (4 - 1) * 5 / -2'
    ]
    print('Demo expressions and outputs:')
    for ex in examples:
        try:
            val, pf, pr = calculate(ex, True, True)
            print('\nExpression:', ex)
            print('Value:', val)
            print('Postfix:', pf)
            print('Prefix:', pr)
        except CalcError as e:
            print('Error for', ex, ':', e)

    repl()
