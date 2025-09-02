from flask import Flask, render_template, request
import joblib
import sklearn

app = Flask(__name__)

# Load the pre-trained model
def load_model():
    try:
        model = joblib.load('predictive_maintenance_model_final.joblib')
    except sklearn.exceptions.InconsistentVersionWarning as e:
        print("Warning: InconsistentVersionWarning occurred. Resaving the model.")
        model = retrain_and_save_model()
    return model

def retrain_and_save_model():
    # Add code to retrain the model using the current version of scikit-learn
    # and save the model using joblib
    # Example:
    # from sklearn.linear_model import LogisticRegression
    # from sklearn.datasets import make_classification
    # X, y = make_classification(n_samples=100, n_features=4, random_state=42)
    # model = LogisticRegression()
    # model.fit(X, y)
    # joblib.dump(model, 'predictive_maintenance_model_final.joblib')
    pass

model = load_model()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        # Get input values from the form
        temperature = float(request.form['temperature'])
        pressure = float(request.form['pressure'])
        vibration = float(request.form['vibration'])
        fuel_consumption = float(request.form['fuel_consumption'])

        # Make prediction using the loaded model
        prediction = model.predict([[temperature, pressure, vibration, fuel_consumption]])

        # Convert the prediction to 0 or 1
        prediction_result = int(prediction[0])

        return render_template('index.html', prediction_result=prediction_result)

if __name__ == '__main__':
    app.run(debug=True)
