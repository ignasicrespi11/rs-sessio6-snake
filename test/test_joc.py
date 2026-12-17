from joc import Joc


def test_gs01_estat_inicial_partida():
    joc = Joc()

    assert joc.tauler.amplada == 17
    assert joc.tauler.alcada == 15
    assert joc.serp.cos == [(8, 7), (7, 7)]
    assert joc.serp.direccio == "dreta"
    assert joc.puntuacio == 0
    assert joc.estat == "jugant"


def test_gs02_poma_inicial_casella_lliure():
    joc = Joc()
    poma = joc.poma

    assert joc.tauler.dins(poma)
    assert poma not in joc.serp.cos
