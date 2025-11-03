# app.py
from flask import Flask, request, jsonify
import pickle
import numpy as np

# create flask app
app = Flask(__name__)

# load trained model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

# home route
@app.route('/')
def home():
    return "✅ Flask ML Model is Running! Go to /predict to test."

# prediction route
@app.route('/predict', methods=['POST'])
def predict():
    """
    Input (JSON example):
    {
        "input": [5.1, 3.5, 1.4, 0.2]
    }
    """
    data = request.get_json()

    # convert input to numpy array
    input_data = np.array(data['input']).reshape(1, -1)

    # make prediction
    prediction = model.predict(input_data).tolist()

    # send result back as JSON
    return jsonify({"prediction": prediction})

if __name__ == '__main__':
    # run app on http://localhost:5000
    app.run(host='0.0.0.0', port=5000)
