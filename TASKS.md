# TASKS.md - Snake

## Increment 1: MVP - Joc bàsic jugable al navegador
Objectiu: Tenir el joc Snake funcionant al navegador amb totes les funcionalitats bàsiques de la v1.0 de SPECIFICATIONS.md.

### Tasques d'Execució:
- [x] Tasca 1.1: Crear l'estructura de directoris (`src/`, `src/templates/`, `src/static/`, `test/`, `data/`) i els fitxers `src/joc.py`, `src/app.py` i `test/conftest.py` amb la fixture `app` per a pytest-flask. (RNF-01, RNF-03)
- [x] Tasca 1.2: Implementar a `src/joc.py` les classes `Tauler` i `Serp` i l'estat inicial de `Joc`. (RF-01, RF-02, RF-08)
- [x] Tasca 1.3: Implementar la generació de la poma en una casella lliure a l'atzar. (RF-06)
- [x] Tasca 1.4: Crear `test/test_joc.py` amb els escenaris GS-01 i GS-02.
- [x] Tasca 1.5: Implementar el moviment de la serp i el canvi de direcció sense girs de 180°. (RF-03, RF-04, RF-05)
- [x] Tasca 1.6: Afegir a `test/test_joc.py` els escenaris GS-03, GS-04 i GS-05.
- [x] Tasca 1.7: Implementar menjar la poma, el creixement de la serp i la puntuació. (RF-06, RF-07)
- [x] Tasca 1.8: Afegir a `test/test_joc.py` l'escenari GS-06.
- [x] Tasca 1.9: Implementar les col·lisions amb les parets i amb el propi cos, i el final per tauler ple. (RF-09, RF-10, RF-11)
- [x] Tasca 1.10: Afegir a `test/test_joc.py` els escenaris GS-07 a GS-11.
- [x] Tasca 1.11: Implementar a `src/app.py` la ruta `/` i els serveis `POST /api/partida` i `POST /api/pas` amb el format JSON i els errors especificats. (RF-12, RF-13, RF-14, RF-15, RF-16, RF-17)
- [x] Tasca 1.12: Crear `test/test_api.py` amb els escenaris GS-12 a GS-16.
- [x] Tasca 1.13: Implementar `src/templates/index.html` i `src/static/joc.js`: canvas, lectura de fletxes/WASD, bucle cada 150 ms, dibuix i missatge de GAME OVER. (RF-04, RF-18, RF-19)
- [x] Tasca 1.14: Validar que tots els tests passen (`python3 -m pytest test`) i que el joc funciona a `http://localhost:5000`. (RNF-02)

## Increment 2: Dificultat, pausa, rècord i pantalles
Objectiu: Afegir les funcionalitats de la v2.0 de SPECIFICATIONS.md (US-07 a US-10).

### Tasques d'Execució:
- [x] Tasca 2.1: Afegir la dificultat a `Joc` i al servei `POST /api/partida`, i la clau `interval_ms` a l'estat JSON. (RF-20, RF-21, RF-28)
- [x] Tasca 2.2: Afegir a `test/test_api.py` els escenaris GS-17, GS-18 i GS-19.
- [x] Tasca 2.3: Implementar l'estat `pausa` a `Joc` i el servei `POST /api/pausa`. (RF-22, RF-23, RF-24)
- [x] Tasca 2.4: Afegir a `test/test_api.py` els escenaris GS-20 a GS-23.
- [x] Tasca 2.5: Implementar el rècord a `data/record.json`, configurable a `crear_app()` per als tests, i la clau `record` a l'estat JSON. (RF-25, RF-26, RF-27, RF-28)
- [x] Tasca 2.6: Afegir a `test/test_api.py` els escenaris GS-24, GS-25 i GS-26 utilitzant un fitxer de rècord temporal.
- [x] Tasca 2.7: Implementar al frontend la pantalla d'inici amb el títol, el rècord i els botons de dificultat. (RF-29)
- [x] Tasca 2.8: Implementar al frontend la pausa amb P o Espai i el text `PAUSA`. (RF-30)
- [x] Tasca 2.9: Implementar al frontend la pantalla de GAME OVER amb el rècord i el botó `Tornar a jugar`. (RF-31)
- [x] Tasca 2.10: Validar que tots els tests passen (`python3 -m pytest test`), incloent-hi els escenaris GS-01 a GS-26, i provar el joc complet al navegador.

## Increment 3: NPC ratolí
Objectiu: Afegir el ratolí que fuig de la serp segons la v3.0 de SPECIFICATIONS.md (US-11), com a funcionalitat addicional demanada pel professorat.

### Tasques d'Execució:
- [x] Tasca 3.1: Afegir a `Joc` els atributs `ratoli` i `passos_ratoli` (configurables per als tests) i l'aparició del ratolí en menjar una poma. (RF-32, RF-33)
- [x] Tasca 3.2: Afegir a `test/test_joc.py` els escenaris GS-27 i GS-28.
- [x] Tasca 3.3: Implementar el moviment de fugida del ratolí cada 2 passos. (RF-34, RF-35)
- [x] Tasca 3.4: Afegir a `test/test_joc.py` els escenaris GS-29 i GS-30.
- [ ] Tasca 3.5: Implementar la captura del ratolí i la seva desaparició als 30 passos. (RF-36, RF-37)
- [ ] Tasca 3.6: Afegir a `test/test_joc.py` els escenaris GS-31 i GS-32.
- [ ] Tasca 3.7: Afegir la clau `ratoli` a l'estat JSON i l'escenari GS-33 a `test/test_api.py`. (RF-38)
- [ ] Tasca 3.8: Dibuixar el ratolí en gris al canvas. (RF-39)
- [ ] Tasca 3.9: Validar que tots els tests passen (`python3 -m pytest test`), incloent-hi els escenaris GS-01 a GS-33, i provar el joc al navegador.
