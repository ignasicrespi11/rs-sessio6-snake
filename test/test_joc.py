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


def test_gs03_serp_avanca():
    joc = Joc(serp=[(8, 7), (7, 7)], direccio="dreta", poma=(0, 0))

    joc.avancar()

    assert joc.serp.cos == [(9, 7), (8, 7)]


def test_gs04_canvi_direccio_valid():
    joc = Joc(serp=[(8, 7), (7, 7)], direccio="dreta", poma=(0, 0))

    joc.avancar("amunt")

    assert joc.serp.cap() == (8, 6)


def test_gs05_gir_180_ignorat():
    joc = Joc(serp=[(8, 7), (7, 7)], direccio="dreta", poma=(0, 0))

    joc.avancar("esquerra")

    assert joc.serp.cap() == (9, 7)
    assert joc.estat == "jugant"


def test_gs06_menjar_poma():
    joc = Joc(serp=[(8, 7), (7, 7)], direccio="dreta", poma=(9, 7))

    joc.avancar()

    assert joc.serp.cos == [(9, 7), (8, 7), (7, 7)]
    assert joc.puntuacio == 1
    assert joc.poma is not None
    assert joc.poma not in joc.serp.cos
    assert joc.tauler.dins(joc.poma)
