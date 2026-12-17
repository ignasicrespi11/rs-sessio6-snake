# AGENTS.md — Directives per a OpenCode

## Entorn i Stack Tècnic
- Backend: Python 3.11+ amb Flask.
- Frontend: HTML5 Canvas + JavaScript vanilla (sense llibreries externes ni CDN).
- Tests: pytest + pytest-flask.
- Dependències: només les de `requirements.txt`.

## Arquitectura
- `src/joc.py`: tota la lògica del joc (classes `Tauler`, `Serp`, `Joc`). NO pot importar Flask.
- `src/app.py`: aplicació Flask amb una funció `crear_app()`. Només fa de pont entre les peticions HTTP i la classe `Joc`.
- `src/templates/index.html` i `src/static/joc.js`: només dibuixen l'estat rebut i llegeixen el teclat. No contenen lògica del joc.
- La classe `Joc` ha d'acceptar un objecte `random.Random` opcional perquè els tests siguin deterministes.
- La classe `Joc` ha de permetre crear una partida amb una serp, una direcció, una poma, una puntuació i un ratolí (amb `passos_ratoli`) concrets, per preparar els escenaris dels tests.

## Comandes de Desenvolupament
- Executar l'aplicació: `python3 src/app.py` (ha d'escoltar a `0.0.0.0`, port `5000`).
- URL al navegador: `http://localhost:5000`
- Executar tots els tests: `python3 -m pytest test`
- Executar un fitxer de tests: `python3 -m pytest test/test_joc.py`

## Persistència (v2.0)
- El rècord es guarda a `data/record.json`. La ruta s'ha de poder canviar a `crear_app()` perquè els tests facin servir un fitxer temporal (`tmp_path`) i mai el fitxer real.

## Convencions de Codi
- Estil: PEP8.
- Idioma del codi i comentaris: Català (mantenir consistència en noms de variables).
- Codi senzill i funcional: no afegeixis funcionalitats que no siguin a `SPECIFICATIONS.md`.
- Els textos i missatges JSON han de coincidir exactament amb els de `SPECIFICATIONS.md`.

## Regles de Proves
- Cada escenari Gherkin (GS-xx) ha de tenir com a mínim un test amb el seu identificador al nom (ex. `test_gs03_serp_avanca`).
- Els escenaris de lògica es proven a `test/test_joc.py` i els de l'API a `test/test_api.py` amb el client de pytest-flask.
- No es prova el JavaScript amb pytest.

## Regles de Gestió de Tasques (`TASKS.md`)
1. Llegeix `TASKS.md` i identifica la següent tasca amb estat `[ ]`.
2. Canvia l'estat de la tasca actual a `[/]` abans d'iniciar la codificació.
3. Executa ÚNICAMENT una sola tasca per torn.
4. Verifica que el codi compleixi els requisits i escenaris Gherkin de `SPECIFICATIONS.md` i que `python3 -m pytest test` passa.
5. Quan estigui completada i verificada, canvia l'estat a `[x]` i fes un commit: `git add -A && git commit -m "Tasca X.Y: <descripció curta>"`.
6. Atura't i demana confirmació a l'usuari abans de passar a la següent tasca.

## Restriccions de Desenvolupament
- No instal·lis llibreries que no siguin a `requirements.txt`.
- Només pots modificar fitxers dins de `src/`, `test/` i `data/`, i l'estat de les tasques a `TASKS.md`.
- No modifiquis mai `SPECIFICATIONS.md`, `AGENTS.md` ni `requirements.txt`.
- No facis mai `git push`.
