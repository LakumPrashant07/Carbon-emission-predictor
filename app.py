from flask import Flask, render_template, jsonify
import pandas as pd

app = Flask(__name__)

data = pd.read_csv("owid-co2-data.csv")
data = data[['iso_code', 'country', 'year', 'co2_including_luc']]
data = data.dropna()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/data/<int:year>')
def get_data(year):
    df = data[data['year'] == year]

    result = {}
    for _, row in df.iterrows():
        result[row['iso_code']] = float(row['co2_including_luc'])

    return jsonify(result)

@app.route('/top10/<int:year>')
def top10(year):
    df = data[data['year'] == year]
    df = df.sort_values(by='co2_including_luc', ascending=False).head(10)

    return jsonify({
        "countries": df['country'].tolist(),
        "values": df['co2_including_luc'].tolist()
    })

@app.route('/trend/<country>')
def trend(country):
    df = data[data['country'].str.lower() == country.lower()]
    df = df.sort_values(by='year')

    return jsonify({
        "years": df['year'].tolist(),
        "values": df['co2_including_luc'].tolist()
    })

if __name__ == '__main__':
    app.run(debug=True, port=5001)