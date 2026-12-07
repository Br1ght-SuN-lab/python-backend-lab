from flask import Flask, jsonify, request
from dotenv import dotenv_values

from controllers import operation


app = Flask(__name__)


def get_port() -> int:
    config = dotenv_values(".env")
    return int(config.get("PORT") or 5000)


@app.route("/")
def server_info() -> str:
    return "My server"


@app.route("/author")
def author():
    return jsonify({"name": "Egor", "course": 2, "age": 20})


@app.route("/sum")
def runner():
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    return jsonify({"sum": operation(a, b)})


if __name__ == "__main__":
    app.run(debug=True, port=get_port())
