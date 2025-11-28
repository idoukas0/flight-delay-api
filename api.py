from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)

@app.route("/")
def home():
    return "Flight Delay API is running!"

@app.route("/data", methods=["GET"])
def get_data():
    try:
        df = pd.read_csv("Airline_Delay_Cause.csv", low_memory=False)
        return jsonify(df.to_dict(orient="records"))
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
