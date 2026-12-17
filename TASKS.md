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
- [ ] Tasca 1.14: Validar que tots els tests passen (`python3 -m pytest test`) i que el joc funciona a `http://localhost:5000`. (RNF-02)
