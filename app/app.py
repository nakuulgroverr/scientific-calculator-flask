from flask import Flask, render_template, request, jsonify
from .evaluator import evaluate_expression

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    expression = data.get("expression", "")
    try:
        result = evaluate_expression(expression)
        return jsonify({"result": result})
    except Exception:
        return jsonify({"error": "Invalid Expression"}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
