from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load saved model
with open('diabetes_random_forest.pkl', 'rb') as file:
    model = pickle.load(file)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():

    # Get values from HTML form
    bmi = float(request.form['bmi'])
    age = float(request.form['age'])
    hba1c = float(request.form['hba1c'])
    blood_glucose = float(request.form['blood_glucose'])

    # Create input data
    data = [[bmi, age, hba1c, blood_glucose]]

    # Prediction
    prediction = model.predict(data)

    if prediction[0] == 1:
        result = "Diabetic"
    else:
        result = "Non-Diabetic"

    return render_template(
        'index.html',
        prediction_text=f"Prediction: {result}"
    )


if __name__ == "__main__":
    app.run(debug=True)