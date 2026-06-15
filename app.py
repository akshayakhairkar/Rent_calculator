from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# This route serves your HTML page


@app.route('/')
def home():
    return render_template('index.html')

# This route handles the calculation logic


@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.json  # Get data sent from the webpage

    try:
        # Extract variables from the incoming web request
        rent = int(data.get('rent', 0))
        food = int(data.get('food', 0))
        electricity_spent = int(data.get('electricity_spent', 0))
        charge_per_unit = int(data.get('charge_per_unit', 0))
        persons = int(data.get('persons', 1))

        # Your original calculation logic
        electricity_bill = electricity_spent * charge_per_unit
        total_amount = food + rent + electricity_bill
        per_person = total_amount // persons

        # Send the result back to the webpage
        return jsonify({
            'total_bill': total_amount,
            'each_person_pay': per_person
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400


if __name__ == '__main__':
    app.run(debug=True)
