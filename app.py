from flask import Flask, render_template, request
import numpy as np
import pickle

# Initialize Flask app
app = Flask(__name__)

# Load model and scaler
model = pickle.load(open(r'model\model.pkl', 'rb'))
scaler = pickle.load(open(r'model\scaler.pkl', 'rb'))  # if you used one

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Collect all input values (V1–V28 + Amount)
        features = [float(request.form[f'V{i}']) for i in range(1, 29)]
        amount = float(request.form['Amount'])
        input_data = np.array(features + [amount]).reshape(1, -1)
        
        # Scale the input if scaler was used
        input_data = scaler.transform(input_data)

        # Make prediction
        prediction = model.predict(input_data)[0]
        result = "🚨 Fraud Detected!" if prediction == 1 else "✅ Legitimate Transaction"
        
        return render_template('index.html', prediction_text=result)
    except Exception as e:
        return render_template('index.html', prediction_text=f"Error: {e}")

if __name__ == "__main__":
    app.run(debug=True)
