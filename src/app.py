from flask import Flask


def crear_app():
    app = Flask(__name__)
    return app


if __name__ == "__main__":
    app = crear_app()
    app.run(host="0.0.0.0", port=5000)
