import random


class Tauler:
    def __init__(self, amplada=17, alcada=15):
        self.amplada = amplada
        self.alcada = alcada

    def dins(self, posicio):
        x, y = posicio
        return 0 <= x < self.amplada and 0 <= y < self.alcada

    def caselles_lliures(self, ocupades):
        ocupades_set = {tuple(posicio) for posicio in ocupades}
        lliures = []
        for y in range(self.alcada):
            for x in range(self.amplada):
                posicio = (x, y)
                if posicio not in ocupades_set:
                    lliures.append(posicio)
        return lliures


class Serp:
    DIRECCIONS = {
        "amunt": (0, -1),
        "avall": (0, 1),
        "esquerra": (-1, 0),
        "dreta": (1, 0),
    }
    OPOSADES = {
        "amunt": "avall",
        "avall": "amunt",
        "esquerra": "dreta",
        "dreta": "esquerra",
    }

    def __init__(self, cos=None, direccio="dreta"):
        if cos is None:
            cos = [(8, 7), (7, 7)]
        self.cos = [tuple(posicio) for posicio in cos]
        self.direccio = direccio

    def cap(self):
        return self.cos[0]

    def canviar_direccio(self, direccio):
        if direccio not in self.DIRECCIONS:
            return
        if self.OPOSADES[direccio] == self.direccio:
            return
        self.direccio = direccio


class Joc:
    def __init__(self, rng=None, serp=None, direccio="dreta", poma=None):
        self.rng = rng or random.Random()
        self.tauler = Tauler()
        if serp is None:
            self.serp = Serp()
        else:
            self.serp = Serp(cos=serp, direccio=direccio)
        self.puntuacio = 0
        self.estat = "jugant"
        if poma is None:
            self.poma = self._generar_poma()
        else:
            self.poma = tuple(poma)

    def _generar_poma(self):
        lliures = self.tauler.caselles_lliures(self.serp.cos)
        if not lliures:
            return None
        return tuple(self.rng.choice(lliures))
