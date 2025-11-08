"""
Flask Web Application for Advanced Calculator
Uses the calculator logic from advanced_calculator.py
"""
from flask import Flask, render_template, request, jsonify
from advanced_calculator import calculate, CalcError

app = Flask(__name__)

@app.route('/')
def index():
    """Render the main calculator page"""
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate_expression():
    """API endpoint to calculate expressions"""
    try:
        data = request.get_json()
        expression = data.get('expression', '').strip()
        
        if not expression:
            return jsonify({
                'success': False,
                'error': 'Please enter an expression'
            }), 400
        
        # Calculate using the existing calculator logic
        value, postfix, prefix = calculate(expression, show_postfix=True, show_prefix=True)
        
        return jsonify({
            'success': True,
            'result': value,
            'postfix': postfix,
            'prefix': prefix,
            'expression': expression
        })
    
    except CalcError as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Unexpected error: {str(e)}'
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

