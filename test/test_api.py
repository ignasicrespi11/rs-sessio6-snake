def test_gs12_pagina_joc_serveix(client):
    resposta = client.get("/")

    assert resposta.status_code == 200
    assert b'<canvas id="joc"' in resposta.data


def test_gs13_crear_partida_api(client):
    resposta = client.post("/api/partida")

    assert resposta.status_code == 200
    dades = resposta.get_json()
    assert dades["amplada"] == 17
    assert dades["alcada"] == 15
    assert dades["serp"] == [[8, 7], [7, 7]]
    assert dades["puntuacio"] == 0
    assert dades["estat"] == "jugant"
    assert len(dades["poma"]) == 2


def test_gs14_avancar_un_pas_api(client):
    client.post("/api/partida")

    resposta = client.post("/api/pas", json={"direccio": "amunt"})

    assert resposta.status_code == 200
    dades = resposta.get_json()
    assert dades["serp"][0] == [8, 6]


def test_gs15_direccio_no_valida(client):
    client.post("/api/partida")

    resposta = client.post("/api/pas", json={"direccio": "diagonal"})

    assert resposta.status_code == 400
    assert resposta.get_json() == {"error": "Direcció no vàlida"}


def test_gs16_pas_en_partida_finalitzada(client, app):
    client.post("/api/partida")
    joc = app.estat_joc["joc"]
    joc.estat = "game_over"
    serp_abans = [list(posicio) for posicio in joc.serp.cos]

    resposta = client.post("/api/pas")

    assert resposta.status_code == 200
    dades = resposta.get_json()
    assert dades["estat"] == "game_over"
    assert dades["serp"] == serp_abans

def test_gs17_partida_dificultat_facil(client):
    resposta = client.post("/api/partida", json={"dificultat": "facil"})

    assert resposta.status_code == 200
    dades = resposta.get_json()
    assert dades["interval_ms"] == 200


def test_gs18_partida_sense_dificultat(client):
    resposta = client.post("/api/partida")

    assert resposta.status_code == 200
    dades = resposta.get_json()
    assert dades["interval_ms"] == 150


def test_gs19_dificultat_no_valida(client):
    resposta = client.post("/api/partida", json={"dificultat": "extrema"})

    assert resposta.status_code == 400
    assert resposta.get_json() == {"error": "Dificultat no vàlida"}

def test_gs20_pausar_partida(client):
    client.post("/api/partida")

    resposta = client.post("/api/pausa")

    assert resposta.status_code == 200
    assert resposta.get_json()["estat"] == "pausa"


def test_gs21_pas_en_pausa_no_mou_serp(client):
    client.post("/api/partida")
    client.post("/api/pausa")

    resposta = client.post("/api/pas", json={"direccio": "amunt"})

    assert resposta.status_code == 200
    dades = resposta.get_json()
    assert dades["estat"] == "pausa"
    assert dades["serp"] == [[8, 7], [7, 7]]


def test_gs22_reprendre_partida_pausada(client):
    client.post("/api/partida")
    client.post("/api/pausa")

    resposta = client.post("/api/pausa")

    assert resposta.status_code == 200
    assert resposta.get_json()["estat"] == "jugant"


def test_gs23_pausa_en_partida_finalitzada(client, app):
    client.post("/api/partida")
    app.estat_joc["joc"].estat = "game_over"

    resposta = client.post("/api/pausa")

    assert resposta.status_code == 200
    assert resposta.get_json()["estat"] == "game_over"

import json


def test_gs24_record_inicial_sense_fitxer(client, app):
    fitxer = app.estat_joc["fitxer_record"]
    assert not fitxer.exists()

    resposta = client.post("/api/partida")

    assert resposta.status_code == 200
    dades = resposta.get_json()
    assert dades["record"] == 0


def test_gs25_nou_record_en_acabar_partida(client, app):
    fitxer = app.estat_joc["fitxer_record"]
    fitxer.write_text(json.dumps({"record": 2}), encoding="utf-8")
    client.post("/api/partida")
    joc = app.estat_joc["joc"]
    joc.puntuacio = 3
    joc.serp.cos = [(16, 7), (15, 7)]
    joc.serp.direccio = "dreta"
    joc.poma = (0, 0)

    resposta = client.post("/api/pas")

    assert resposta.status_code == 200
    dades = resposta.get_json()
    assert dades["estat"] == "game_over"
    assert json.loads(fitxer.read_text(encoding="utf-8")) == {"record": 3}


def test_gs26_partida_no_supera_record(client, app):
    fitxer = app.estat_joc["fitxer_record"]
    fitxer.write_text(json.dumps({"record": 5}), encoding="utf-8")
    client.post("/api/partida")
    joc = app.estat_joc["joc"]
    joc.puntuacio = 3
    joc.serp.cos = [(16, 7), (15, 7)]
    joc.serp.direccio = "dreta"
    joc.poma = (0, 0)

    resposta = client.post("/api/pas")

    assert resposta.status_code == 200
    dades = resposta.get_json()
    assert dades["estat"] == "game_over"
    assert json.loads(fitxer.read_text(encoding="utf-8")) == {"record": 5}


def test_gs33_estat_api_inclou_ratoli(client):
    resposta = client.post("/api/partida")

    assert resposta.status_code == 200
    dades = resposta.get_json()
    assert "ratoli" in dades
    assert dades["ratoli"] is None
