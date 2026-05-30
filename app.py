from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

def check_password(password):
    result = {
        "has_len":    len(password) >= 8,
        "has_upper":  bool(re.search(r'[A-Z]', password)),
        "has_digit":  bool(re.search(r'[0-9]', password)),
        "has_symbol": bool(re.search(r'[^A-Za-z0-9]', password)),
        "length":     len(password),
    }

    if not result["has_len"]:
        result["tier"]    = "weak"
        result["message"] = "Too short — minimum 8 characters required."
    else:
        score = sum([result["has_upper"], result["has_digit"], result["has_symbol"]])
        if score == 3:
            result["tier"]    = "strong"
            result["message"] = "All criteria met. High entropy, brute-force resistant."
        elif score >= 1:
            result["tier"]    = "medium"
            result["message"] = "Decent start — add more character variety to strengthen it."
        else:
            result["tier"]    = "weak"
            result["message"] = "Only letters detected. Add numbers, symbols, and uppercase."

    return result

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check():
    data     = request.get_json()
    password = data.get("password", "")
    return jsonify(check_password(password))

if __name__ == "__main__":
    app.run(debug=True)
