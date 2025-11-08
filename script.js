// DOM Elements
const expressionInput = document.getElementById('expression-input');
const calculateBtn = document.getElementById('calculate-btn');
const errorMessage = document.getElementById('error-message');
const resultsSection = document.getElementById('results-section');
const resultValue = document.getElementById('result-value');
const infixValue = document.getElementById('infix-value');
const postfixValue = document.getElementById('postfix-value');
const prefixValue = document.getElementById('prefix-value');

// Quick buttons
const quickButtons = document.querySelectorAll('.btn-quick');
const exampleButtons = document.querySelectorAll('.example-btn');

// Event Listeners
calculateBtn.addEventListener('click', handleCalculate);
expressionInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        handleCalculate();
    }
});

// Quick button handlers
quickButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        const char = btn.getAttribute('data-char');
        insertAtCursor(expressionInput, char);
        expressionInput.focus();
    });
});

// Example button handlers
exampleButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        const expr = btn.getAttribute('data-expr');
        expressionInput.value = expr;
        expressionInput.focus();
        handleCalculate();
    });
});

// Insert text at cursor position
function insertAtCursor(input, text) {
    const start = input.selectionStart;
    const end = input.selectionEnd;
    const value = input.value;
    
    input.value = value.substring(0, start) + text + value.substring(end);
    input.selectionStart = input.selectionEnd = start + text.length;
}

// Handle calculation
async function handleCalculate() {
    const expression = expressionInput.value.trim();
    
    if (!expression) {
        showError('Please enter an expression');
        return;
    }
    
    // Hide previous results and errors
    hideError();
    resultsSection.style.display = 'none';
    
    // Show loading state
    calculateBtn.classList.add('loading');
    calculateBtn.textContent = 'Calculating...';
    calculateBtn.disabled = true;
    
    try {
        const response = await fetch('/calculate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ expression: expression })
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayResults(data);
        } else {
            showError(data.error || 'An error occurred');
        }
    } catch (error) {
        showError('Network error: ' + error.message);
    } finally {
        // Remove loading state
        calculateBtn.classList.remove('loading');
        calculateBtn.textContent = 'Calculate';
        calculateBtn.disabled = false;
    }
}

// Display results
function displayResults(data) {
    // Format the result value
    let result = data.result;
    if (Number.isInteger(result)) {
        result = result.toString();
    } else {
        // Round to reasonable precision
        result = parseFloat(result.toPrecision(12)).toString();
    }
    
    resultValue.textContent = result;
    infixValue.textContent = data.expression;
    postfixValue.textContent = data.postfix;
    prefixValue.textContent = data.prefix;
    
    // Show results section
    resultsSection.style.display = 'block';
    
    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Show error message
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.style.display = 'block';
    errorMessage.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Hide error message
function hideError() {
    errorMessage.style.display = 'none';
}

// Focus input on page load
window.addEventListener('load', () => {
    expressionInput.focus();
});

