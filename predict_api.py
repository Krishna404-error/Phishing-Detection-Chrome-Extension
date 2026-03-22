from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json
    url_features = data["features"]

    # Demo prediction
    if sum(url_features) > 5:
        result = "Phishing Website"
    else:
        result = "Legitimate Website"

    return jsonify({"prediction": result})


if __name__ == "__main__":
    app.run(debug=True)