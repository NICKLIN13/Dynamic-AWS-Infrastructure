from flask import Flask, jsonify, request

app = Flask(__name__)
seed = 0

@app.route("/", methods = ['GET'])
def get_seed():
    return str(seed)

@app.route("/", methods = ["POST"])
def set_seed():
    global seed
    data = request.get_json()
    if "num" in data and isinstance(data["num"], int):
        seed = data["num"]
        return str(seed), 200
    return "error", 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)