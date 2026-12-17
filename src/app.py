from flask import Flask, jsonify, render_template, request

from joc import Joc

DIRECCIONS_VALORES = {"amunt", "avall", "esquerra", "dreta"}
DIFICULTATS_VALIDES = {"facil", "normal", "dificil"}


def crear_app():
    app = Flask(__name__)
    estat = {"joc": Joc()}
    app.estat_joc = estat

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.post("/api/partida")
    def partida():
        dades = request.get_json(silent=True) or {}
        dificultat = dades.get("dificultat", "normal")
        if dificultat not in DIFICULTATS_VALIDES:
            return jsonify({"error": "Dificultat no vàlida"}), 400
        estat["joc"] = Joc(dificultat=dificultat)
        return jsonify(estat["joc"].a_diccionari())

    @app.post("/api/pas")
    def pas():
        dades = request.get_json(silent=True) or {}
        direccio = dades.get("direccio")
        if direccio is not None and direccio not in DIRECCIONS_VALORES:
            return jsonify({"error": "Direcció no vàlida"}), 400
        estat["joc"].avancar(direccio)
        return jsonify(estat["joc"].a_diccionari())

    @app.post("/api/pausa")
    def pausa():
        estat["joc"].alternar_pausa()
        return jsonify(estat["joc"].a_diccionari())

    return app


if __name__ == "__main__":
    app = crear_app()
    app.run(host="0.0.0.0", port=5000)
