from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculator():
    result = None
    if request.method == 'POST':
        try:
            num1 = float(request.form['num1'])
            num2 = float(request.form['num2'])
            op = request.form['operation']
            if op == 'add':
                result = num1 + num2
            elif op == 'subtract':
                result = num1 - num2
            elif op == 'multiply':
                result = num1 * num2
            elif op == 'divide':
                if num2 != 0:
                    result = num1 / num2
                else:
                    result = 'Error: Division by zero'
        except ValueError:
            result = 'Error: Invalid input'
    
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Simple Calculator</title>
    </head>
    <body>
        <h1>Calculator</h1>
        <form method="post">
            <input type="number" name="num1" step="any" required>
            <select name="operation">
                <option value="add">+</option>
                <option value="subtract">-</option>
                <option value="multiply">*</option>
                <option value="divide">/</option>
            </select>
            <input type="number" name="num2" step="any" required>
            <input type="submit" value="Calculate">
        </form>
        {% if result is not none %}
            <p>Result: {{ result }}</p>
        {% endif %}
    </body>
    </html>
    """
    return render_template_string(html, result=result)

if __name__ == '__main__':
    app.run(debug=True)