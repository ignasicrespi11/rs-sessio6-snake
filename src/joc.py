import json
import random
from pathlib import Path


INTERVALS_DIFICULTAT = {
    "facil": 200,
    "normal": 150,
    "dificil": 100,
}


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
    def __init__(
        self,
        rng=None,
        serp=None,
        direccio="dreta",
        poma=None,
        dificultat="normal",
        ratoli=None,
        passos_ratoli=0,
    ):
        if dificultat not in INTERVALS_DIFICULTAT:
            raise ValueError("Dificultat no vàlida")
        self.rng = rng or random.Random()
        self.tauler = Tauler()
        if serp is None:
            self.serp = Serp()
        else:
            self.serp = Serp(cos=serp, direccio=direccio)
        self.puntuacio = 0
        self.estat = "jugant"
        self.dificultat = dificultat
        self.interval_ms = INTERVALS_DIFICULTAT[dificultat]
        self.record = 0
        self.fitxer_record = None
        self.ratoli = None if ratoli is None else tuple(ratoli)
        self.passos_ratoli = passos_ratoli
        if poma is None:
            self.poma = self._generar_poma()
        else:
            self.poma = tuple(poma)

    def _generar_poma(self):
        lliures = self.tauler.caselles_lliures(self._caselles_ocupades())
        if not lliures:
            return None
        return tuple(self.rng.choice(lliures))

    def _caselles_ocupades(self):
        ocupades = list(self.serp.cos)
        if self.ratoli is not None:
            ocupades.append(self.ratoli)
        return ocupades

    def _generar_ratoli(self):
        if self.ratoli is not None:
            return
        ocupades = list(self.serp.cos)
        if self.poma is not None:
            ocupades.append(self.poma)
        lliures = self.tauler.caselles_lliures(ocupades)
        if not lliures:
            return
        self.ratoli = tuple(self.rng.choice(lliures))
        self.passos_ratoli = 0

    def _actualitzar_ratoli(self):
        if self.ratoli is None:
            return
        self.passos_ratoli += 1
        if self.passos_ratoli >= 30:
            self.ratoli = None
            return
        if self.passos_ratoli % 2 == 0:
            self._moure_ratoli()

    def _moure_ratoli(self):
        cap = self.serp.cap()
        ocupades = list(self.serp.cos)
        if self.poma is not None:
            ocupades.append(self.poma)
        millor = None
        millor_distancia = -1
        for direccio in ("amunt", "avall", "esquerra", "dreta"):
            dx, dy = Serp.DIRECCIONS[direccio]
            candidat = (self.ratoli[0] + dx, self.ratoli[1] + dy)
            if not self.tauler.dins(candidat) or candidat in ocupades:
                continue
            distancia = abs(candidat[0] - cap[0]) + abs(candidat[1] - cap[1])
            if distancia > millor_distancia:
                millor_distancia = distancia
                millor = candidat
        if millor is not None:
            self.ratoli = millor

    def configurar_record(self, fitxer_record):
        self.fitxer_record = fitxer_record
        self.record = self._llegir_record()
        return self.record

    def _llegir_record(self):
        if self.fitxer_record is None:
            return 0
        ruta = Path(self.fitxer_record)
        if not ruta.exists():
            return 0
        try:
            dades = json.loads(ruta.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return 0
        return int(dades.get("record", 0))

    def _actualitzar_record(self):
        if self.fitxer_record is None or self.puntuacio <= self.record:
            return False
        self.record = self.puntuacio
        ruta = Path(self.fitxer_record)
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(json.dumps({"record": self.record}), encoding="utf-8")
        return True

    def _finalitzar_partida(self):
        self.estat = "game_over"
        self._actualitzar_record()

    def avancar(self, direccio=None):
        if self.estat != "jugant":
            return
        if direccio is not None:
            self.serp.canviar_direccio(direccio)
        dx, dy = Serp.DIRECCIONS[self.serp.direccio]
        cap_x, cap_y = self.serp.cap()
        nova_cap = (cap_x + dx, cap_y + dy)
        if not self.tauler.dins(nova_cap):
            self._finalitzar_partida()
            return
        menja_poma = nova_cap == self.poma
        captura_ratoli = self.ratoli is not None and nova_cap == self.ratoli
        creix = menja_poma or captura_ratoli
        cos_ocupat = self.serp.cos if creix else self.serp.cos[:-1]
        if nova_cap in cos_ocupat:
            self._finalitzar_partida()
            return
        ratoli_abans = self.ratoli
        self.serp.cos.insert(0, nova_cap)
        if menja_poma:
            self.puntuacio += 1
        if captura_ratoli:
            self.puntuacio += 3
            self.ratoli = None
        if not creix:
            self.serp.cos.pop()
        if menja_poma:
            if self.puntuacio % 5 == 0:
                self._generar_ratoli()
            self.poma = self._generar_poma()
            if self.poma is None:
                self._finalitzar_partida()
                return
        if self.ratoli == ratoli_abans:
            self._actualitzar_ratoli()

    def alternar_pausa(self):
        if self.estat == "jugant":
            self.estat = "pausa"
        elif self.estat == "pausa":
            self.estat = "jugant"

    def a_diccionari(self):
        return {
            "amplada": self.tauler.amplada,
            "alcada": self.tauler.alcada,
            "serp": [list(posicio) for posicio in self.serp.cos],
            "poma": list(self.poma) if self.poma is not None else None,
            "puntuacio": self.puntuacio,
            "estat": self.estat,
            "interval_ms": self.interval_ms,
            "record": self.record,
            "ratoli": list(self.ratoli) if self.ratoli is not None else None,
        }
