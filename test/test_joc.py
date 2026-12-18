import random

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


def test_gs07_xoc_paret_dreta():
    joc = Joc(serp=[(16, 7), (15, 7)], direccio="dreta", poma=(0, 0))

    joc.avancar()

    assert joc.estat == "game_over"


def test_gs08_xoc_paret_superior():
    joc = Joc(serp=[(8, 0), (8, 1)], direccio="amunt", poma=(0, 0))

    joc.avancar()

    assert joc.estat == "game_over"


def test_gs09_xoc_propi_cos():
    joc = Joc(
        serp=[(5, 5), (6, 5), (6, 6), (5, 6), (4, 6)],
        direccio="avall",
        poma=(0, 0),
    )

    joc.avancar()

    assert joc.estat == "game_over"


def test_gs10_moure_a_cua_no_colisio():
    joc = Joc(
        serp=[(5, 5), (6, 5), (6, 6), (5, 6)],
        direccio="avall",
        poma=(0, 0),
    )

    joc.avancar()

    assert joc.estat == "jugant"
    assert joc.serp.cap() == (5, 6)


def test_gs11_tauler_ple():
    serp = [(x, y) for y in range(15) for x in range(17)]
    poma = serp.pop()
    serp = [(15, 14)] + [p for p in serp if p != (15, 14)]
    joc = Joc(serp=serp, direccio="dreta", poma=poma)

    joc.avancar()

    assert joc.estat == "game_over"


def test_gs27_aparicio_ratoli():
    joc = Joc(
        rng=random.Random(1),
        serp=[(8, 7), (7, 7)],
        direccio="dreta",
        poma=(9, 7),
    )
    joc.puntuacio = 4

    joc.avancar()

    assert joc.puntuacio == 5
    assert joc.ratoli is not None
    assert joc.passos_ratoli == 0
    assert joc.tauler.dins(joc.ratoli)
    assert joc.ratoli not in joc.serp.cos
    assert joc.ratoli != joc.poma


def test_gs28_ratoli_no_apareix_sense_multiple_de_5():
    joc = Joc(
        rng=random.Random(1),
        serp=[(8, 7), (7, 7)],
        direccio="dreta",
        poma=(9, 7),
    )
    joc.puntuacio = 2

    joc.avancar()

    assert joc.puntuacio == 3
    assert joc.ratoli is None


def test_gs29_ratoli_fuig_del_cap():
    joc = Joc(
        serp=[(5, 7), (4, 7)],
        direccio="dreta",
        poma=(0, 0),
        ratoli=(10, 7),
        passos_ratoli=1,
    )

    joc.avancar()

    assert joc.serp.cap() == (6, 7)
    assert joc.ratoli == (10, 6)
    assert joc.passos_ratoli == 2


def test_gs30_ratoli_quiet_als_passos_senars():
    joc = Joc(
        serp=[(5, 7), (4, 7)],
        direccio="dreta",
        poma=(0, 0),
        ratoli=(10, 7),
        passos_ratoli=0,
    )

    joc.avancar()

    assert joc.ratoli == (10, 7)
    assert joc.passos_ratoli == 1


def test_gs31_capturar_ratoli():
    joc = Joc(
        serp=[(8, 7), (7, 7)],
        direccio="dreta",
        poma=(0, 0),
        ratoli=(9, 7),
    )
    joc.puntuacio = 5

    joc.avancar()

    assert joc.puntuacio == 8
    assert joc.serp.cos == [(9, 7), (8, 7), (7, 7)]
    assert joc.ratoli is None


def test_gs32_ratoli_desapareix_als_30_passos():
    joc = Joc(
        serp=[(5, 7), (4, 7)],
        direccio="dreta",
        poma=(0, 0),
        ratoli=(10, 7),
        passos_ratoli=29,
    )

    joc.avancar()

    assert joc.ratoli is None
