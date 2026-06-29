const display = document.getElementById('display');

function appendValue(value) {
  display.value += value;
}

function clearDisplay() {
  display.value = '';
}

function backspace() {
  display.value = display.value.slice(0, -1);
}

async function evaluateExpression() {
  const expression = display.value.trim();
  if (!expression) return;

  try {
    const response = await fetch('/calculate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ expression })
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || 'Invalid expression');
    }

    display.value = data.result;
  } catch (error) {
    display.value = error.message;
  }
}

document.querySelectorAll('.btn').forEach((button) => {
  button.addEventListener('click', () => {
    const value = button.dataset.value;

    if (value === 'clear') {
      clearDisplay();
    } else if (value === 'backspace') {
      backspace();
    } else if (value === '=') {
      evaluateExpression();
    } else {
      appendValue(value);
    }
  });
});
