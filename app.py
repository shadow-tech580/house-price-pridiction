from flask import Flask, request, jsonify, render_template
import pickle
import numpy as np

app = Flask(__name__)

# Load model and columns
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("columns.pkl", "rb") as f:
    cols_data = pickle.load(f)

top_locations = sorted(cols_data['top_locations'])
data_columns  = cols_data['data_columns']

@app.route('/')
def index():
    return render_template('index.html', locations=top_locations)

@app.route('/predict', methods=['POST'])
def predict():
    data     = request.json
    location = data['location'].strip()
    sqft     = float(data['sqft'])
    bhk      = int(data['bhk'])
    bath     = int(data['bath'])

    # Build input row with all columns as 0
    x = np.zeros(len(data_columns))
    x[0] = sqft
    x[1] = bath
    x[2] = bhk

    # Set location column to 1
    loc_col = f"location_{location}"
    if loc_col in data_columns:
        loc_index = data_columns.index(loc_col)
        x[loc_index] = 1

    prediction = model.predict([x])[0]

    return jsonify({
        'price': round(prediction, 2),
        'price_per_sqft': round((prediction * 100000) / sqft, 2)
    })

if __name__ == '__main__':
    app.run(debug=True)