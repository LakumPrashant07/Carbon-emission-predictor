from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import pandas as pd

app = Flask(__name__)
CORS(app, supports_credentials=True)

# Load model and data
model = pickle.load(open("model.pkl", "rb"))
country_map = pickle.load(open("columns.pkl", "rb"))
data = pd.read_csv("C:/Users/inspi/Desktop/co2 predictor/backend/owid-co2-data.csv")

# API: Get countries
@app.route("/countries", methods=["GET"])
def get_countries():
    countries = sorted(data['country'].dropna().unique().tolist())
    return jsonify(countries)

@app.route("/predict", methods=["POST"])
def predict():
    req = request.json

    country = req['country']
    year = int(req['year'])
    source = req['source']

    code = country_map[country_map['country'] == country]['country_code'].values[0]

    # Get the row for the requested year
    row = data[(data['country'] == country) & (data['year'] == year)]

    # If row for requested year is missing, use latest available year and apply growth
    if row.empty:
        latest_row = data[data['country'] == country].sort_values(by='year', ascending=False).head(1)

        latest_year = latest_row['year'].values[0]
        year_diff = year - latest_year

        # Apply simple growth (2% per year)
        growth_rate = 0.02
        factor = (1 + growth_rate) ** year_diff

        coal = latest_row['coal_co2'].values[0] * factor
        gas = latest_row['gas_co2'].values[0] * factor
        oil = latest_row['oil_co2'].values[0] * factor
        cement = latest_row['cement_co2'].values[0] * factor
        land = latest_row['land_use_change_co2'].values[0] * factor

        input_data = [[code, year, coal, gas, oil, cement, land]]
    else:
        # Row exists for requested year, use actual values
        input_data = [[
            code,
            year,
            row['coal_co2'].values[0],
            row['gas_co2'].values[0],
            row['oil_co2'].values[0],
            row['cement_co2'].values[0],
            row['land_use_change_co2'].values[0]
        ]]

    # Prediction
    pred = model.predict(input_data)[0]

    source_map = {
        "co2 including luc": 0,
        "coal": 1,
        "gas": 2,
        "oil": 3,
        "cement": 4,
        "land use change": 5
    }

    index = source_map[source]
    prediction = pred[index]

    return jsonify({"prediction": round(prediction, 2)})


if __name__ == "__main__":
    app.run(debug=True)