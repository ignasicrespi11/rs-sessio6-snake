# SPECIFICATIONS.md — Sistema Snake (v3.0)

## 0. Historial de versions
| Versió | Increment | Elements incorporats |
|--------|-----------|----------------------|
| v1.0   | Increment 1 (MVP) | US-01 a US-06 · RF-01 a RF-19 · RNF-01 a RNF-03 · GS-01 a GS-16 · Models 3.1, 3.2, 3.3 i 3.4 (joc bàsic jugable al navegador) |
| v2.0   | Increment 2 | US-07 a US-10 · RF-20 a RF-31 · GS-17 a GS-26 · Model 3.5 (dificultat, pausa, rècord, pantalles d'inici i de GAME OVER amb reinici) |
| v3.0   | Increment 3 | US-11 · RF-32 a RF-39 · GS-27 a GS-33 · Model 3.6 (NPC ratolí que fuig de la serp, afegit a petició del professorat en acceptar la proposta) |

## 1. Visió General
Snake és el joc clàssic de la serp, jugable des del navegador. El jugador controla una serp que avança sola per un tauler, menja pomes per créixer i perd si xoca contra una paret o contra ella mateixa. L'objectiu és aconseguir la màxima puntuació possible.

Arquitectura: el backend Flask (Python) conté tota la lògica del joc i manté l'estat de la partida. El frontend (HTML5 Canvas + JavaScript vanilla) només llegeix el teclat, demana al backend que avanci un pas i dibuixa l'estat que rep en JSON. Així tota la lògica es pot validar amb pytest.

## 2. User Stories (Històries d'Usuari)
### v1.0
- US-01: Com a jugador, vull veure el tauler, la serp, la poma i la puntuació al navegador per tal de saber en tot moment l'estat de la partida.
- US-02: Com a jugador, vull que la serp avanci sola en una direcció per tal que el joc tingui ritme sense haver de prémer tecles contínuament.
- US-03: Com a jugador, vull canviar la direcció de la serp amb les fletxes o amb WASD per tal de poder-la guiar cap a la poma.
- US-04: Com a jugador, vull que la serp creixi i sumi un punt en menjar una poma per tal de veure el meu progrés.
- US-05: Com a jugador, vull que la partida acabi si la serp xoca contra una paret o contra ella mateixa per tal que el joc tingui un repte.
- US-06: Com a jugador, vull veure la puntuació final quan perdo per tal de saber quants punts he aconseguit.

### v2.0
- US-07: Com a jugador, vull escollir la dificultat abans de començar per tal d'adaptar la velocitat de la serp al meu nivell.
- US-08: Com a jugador, vull pausar i reprendre la partida per tal de poder aturar-me sense perdre.
- US-09: Com a jugador, vull veure la millor puntuació aconseguida (rècord) per tal de tenir un objectiu a superar.
- US-10: Com a jugador, vull poder tornar a jugar des de la pantalla de GAME OVER per tal de no haver de recarregar la pàgina.

### v3.0
- US-11: Com a jugador, vull que de tant en tant aparegui un ratolí que fuig de la serp i val més punts que una poma per tal que el joc sigui més variat i tingui un repte extra.

## 3. Models (Mermaid)

### 3.1 Model de classes de la lògica del joc
```mermaid
classDiagram
    class Tauler {
        +int amplada = 17
        +int alcada = 15
        +dins(posicio) bool
        +caselles_lliures(ocupades) list
    }
    class Serp {
        +list cos
        +tuple direccio
        +cap() tuple
        +canviar_direccio(direccio)
    }
    class Joc {
        +Tauler tauler
        +Serp serp
        +tuple poma
        +int puntuacio
        +string estat
        +int interval_ms
        +tuple ratoli
        +int passos_ratoli
        +avancar()
        +moure_ratoli()
        +alternar_pausa()
        +a_diccionari() dict
    }
    Joc "1" *-- "1" Tauler
    Joc "1" *-- "1" Serp
    class Record {
        +string fitxer = "data/record.json"
        +llegir() int
        +actualitzar(puntuacio) bool
    }
    Joc ..> Record : en finalitzar
```
- Les posicions són `(x, y)`, amb `x` entre 0 i 16 i `y` entre 0 i 14. L'origen `(0, 0)` és la cantonada superior esquerra.
- `cos` és la llista de posicions de la serp; el primer element és el cap.
- `direccio` pren un dels valors `amunt`, `avall`, `esquerra`, `dreta`.
- `estat` pren els valors `jugant` o `game_over` (v1.0) i també `pausa` (v2.0).
- `interval_ms` i `record` s'afegeixen a l'estat a la v2.0.
- `ratoli` (posició o `null`) i `passos_ratoli` (passos des que ha aparegut) s'afegeixen a la v3.0.

### 3.2 Diagrama d'estats de la serp (element no jugable autònom)
La serp avança sola a cada pas del joc; el jugador només en canvia la direcció.
```mermaid
stateDiagram-v2
    [*] --> Avancant : partida nova / situar serp a (8,7),(7,7) direcció dreta
    Avancant --> Avancant : pas [casella següent lliure] / moure cap i treure cua
    Avancant --> Avancant : tecla [direcció no oposada] / canviar direcció
    Avancant --> Avancant : tecla [direcció oposada] / ignorar
    Avancant --> Creixent : pas [casella següent = poma] / moure cap sense treure cua
    Creixent --> Avancant : / puntuació + 1, generar poma nova
    Creixent --> Morta : [no queden caselles lliures]
    Avancant --> Morta : pas [cap fora del tauler] 
    Avancant --> Morta : pas [cap sobre el propi cos]
    Morta --> [*] : / estat = game_over
```

### 3.3 Diagrama d'estats de la poma (element no jugable)
```mermaid
stateDiagram-v2
    state "Col·locada" as Collocada
    [*] --> Collocada : partida nova / posició a l'atzar entre caselles lliures
    Collocada --> Menjada : pas [cap de la serp = posició poma]
    Menjada --> Collocada : [hi ha caselles lliures] / nova posició a l'atzar
    Menjada --> [*] : [tauler ple] / finalitzar partida
```

### 3.4 Diagrama de flux d'un pas del joc
```mermaid
flowchart TD
    A[POST /api/pas] --> B{estat = jugant?}
    B -- No --> Z[Retornar estat sense canvis]
    B -- Sí --> C{Direcció nova vàlida i no oposada?}
    C -- Sí --> D[Canviar direcció]
    C -- No --> E[Mantenir direcció]
    D --> F[Calcular casella següent]
    E --> F
    F --> G{Fora del tauler o sobre el cos?}
    G -- Sí --> H[estat = game_over]
    G -- No --> I{Casella = poma?}
    I -- Sí --> J[Créixer, puntuació + 1]
    J --> K{Queden caselles lliures?}
    K -- No --> H
    K -- Sí --> L[Generar poma nova]
    I -- No --> M[Moure serp]
    L --> R[Actualitzar ratolí - v3.0, veure 3.6]
    M --> R
    R --> N[Retornar estat JSON]
    H --> N
```

### 3.5 Diagrama d'estats de la partida (v2.0)
```mermaid
stateDiagram-v2
    state "GameOver" as GameOver
    [*] --> Inici : carregar la pàgina
    Inici --> Jugant : clic dificultat [fàcil | normal | difícil] / POST /api/partida, interval segons dificultat
    Jugant --> Jugant : cada interval_ms / POST /api/pas
    Jugant --> Pausa : tecla P o Espai / POST /api/pausa
    Pausa --> Jugant : tecla P o Espai / POST /api/pausa
    Pausa --> Pausa : POST /api/pas / retornar estat sense moure
    Jugant --> GameOver : pas [col·lisió o tauler ple] / aturar bucle
    GameOver --> GameOver : [puntuació > rècord] / desar rècord a data/record.json
    GameOver --> Inici : clic "Tornar a jugar"
```

### 3.6 Diagrama d'estats del ratolí (NPC, v3.0)
El ratolí és un personatge no jugable que apareix de tant en tant, fuig del cap de la serp i desapareix si no l'atrapen.
```mermaid
stateDiagram-v2
    [*] --> Absent
    Absent --> Fugint : poma menjada [puntuació múltiple de 5] / aparèixer en casella lliure, passos_ratoli = 0
    state Fugint {
        [*] --> Quiet
        Quiet --> Movent : pas [passos_ratoli parell]
        Movent --> Quiet : / anar a la casella adjacent lliure més allunyada del cap
        Quiet --> Quiet : pas [passos_ratoli senar]
    }
    Fugint --> Capturat : pas [cap de la serp = posició ratolí]
    Capturat --> Absent : / puntuació + 3, la serp creix una casella
    Fugint --> Absent : pas [passos_ratoli = 30] / desaparèixer
```

## 4. Requisits

### 4.1 Requisits funcionals v1.0

**Lògica del joc**
- RF-01: El sistema Snake ha de disposar d'un tauler de 17 caselles d'amplada per 15 caselles d'alçada.
- RF-02: En iniciar una partida, el sistema Snake ha de situar una serp de 2 caselles amb el cap a `(8, 7)`, el cos a `(7, 7)` i direcció `dreta`, i ha d'establir l'estat a `jugant`.
- RF-03: A cada pas del joc, el sistema Snake ha de moure la serp una casella en la direcció actual.
- RF-04: El sistema Snake ha de proveir al jugador la capacitat de canviar la direcció de la serp amb les tecles de fletxa o amb les tecles W (amunt), A (esquerra), S (avall) i D (dreta).
- RF-05: Si el jugador indica la direcció oposada a l'actual, el sistema Snake ha d'ignorar el canvi de direcció.
- RF-06: El sistema Snake ha de col·locar una poma en una casella lliure escollida a l'atzar, tant en iniciar la partida com després que la serp se la mengi.
- RF-07: Quan el cap de la serp arribi a la casella de la poma, el sistema Snake ha de fer créixer la serp una casella i ha de sumar 1 punt a la puntuació.
- RF-08: En iniciar una partida, el sistema Snake ha d'establir la puntuació a 0.
- RF-09: Si el cap de la serp surt dels límits del tauler, el sistema Snake ha de canviar l'estat de la partida a `game_over`.
- RF-10: Si el cap de la serp arriba a una casella ocupada pel seu propi cos, el sistema Snake ha de canviar l'estat de la partida a `game_over`. La casella que ocupava la cua no es considera ocupada si la serp no creix en aquest pas.
- RF-11: Si no queda cap casella lliure per col·locar una nova poma, el sistema Snake ha de canviar l'estat de la partida a `game_over`.

**API del backend**
- RF-12: El sistema Snake ha de proveir el servei `POST /api/partida`, que ha de crear una partida nova i retornar-ne l'estat en JSON.
- RF-13: El sistema Snake ha de proveir el servei `POST /api/pas`, que ha d'aplicar la direcció opcional rebuda al cos JSON `{"direccio": "<amunt|avall|esquerra|dreta>"}`, avançar la partida un pas i retornar-ne l'estat en JSON.
- RF-14: Si l'estat de la partida és `game_over`, el servei `POST /api/pas` ha de retornar l'estat sense modificar-lo.
- RF-15: L'estat retornat en JSON ha de contenir les claus `amplada`, `alcada`, `serp` (llista de parells `[x, y]`, començant pel cap), `poma` (`[x, y]`), `puntuacio` i `estat`.
- RF-16: Si el valor de `direccio` no és `amunt`, `avall`, `esquerra` ni `dreta`, el servei `POST /api/pas` ha de retornar el codi HTTP 400 amb el JSON `{"error": "Direcció no vàlida"}` sense modificar la partida.

**Interfície (frontend)**
- RF-17: El sistema Snake ha de servir a la ruta `/` una pàgina HTML amb un element `<canvas id="joc">` de 510x450 píxels, on cada casella mesura 30x30 píxels.
- RF-18: En carregar la pàgina, el sistema Snake ha de crear una partida nova i, cada 150 ms, ha de cridar `POST /api/pas` amb l'última direcció premuda i dibuixar la serp en verd, la poma en vermell i el text `Puntuació: <n>`.
- RF-19: Quan l'estat rebut sigui `game_over`, el sistema Snake ha d'aturar el bucle de joc i ha de mostrar el text `GAME OVER - Puntuació: <n>`.

### 4.2 Requisits funcionals v2.0

**Dificultat (US-07)**
- RF-20: El servei `POST /api/partida` ha d'acceptar el cos JSON opcional `{"dificultat": "<facil|normal|dificil>"}` i el sistema Snake ha d'establir l'interval entre passos a 200 ms, 150 ms o 100 ms respectivament. Si no s'indica dificultat, el sistema ha d'aplicar `normal`.
- RF-21: Si el valor de `dificultat` no és `facil`, `normal` ni `dificil`, el servei `POST /api/partida` ha de retornar el codi HTTP 400 amb el JSON `{"error": "Dificultat no vàlida"}`.

**Pausa (US-08)**
- RF-22: El sistema Snake ha de proveir el servei `POST /api/pausa`, que ha de canviar l'estat de `jugant` a `pausa` o de `pausa` a `jugant` i retornar l'estat en JSON.
- RF-23: Si l'estat de la partida és `pausa`, el servei `POST /api/pas` ha de retornar l'estat sense moure la serp.
- RF-24: Si l'estat de la partida és `game_over`, el servei `POST /api/pausa` ha de retornar l'estat sense modificar-lo.

**Rècord (US-09)**
- RF-25: El sistema Snake ha de guardar la millor puntuació en el fitxer `data/record.json` amb el format `{"record": <n>}`.
- RF-26: Si el fitxer `data/record.json` no existeix, el sistema Snake ha de considerar que el rècord és 0.
- RF-27: Quan una partida passi a l'estat `game_over` amb una puntuació superior al rècord, el sistema Snake ha d'actualitzar el rècord amb aquesta puntuació.

**Estat i pantalles (US-07 a US-10)**
- RF-28: L'estat retornat en JSON ha de contenir, a més de les claus de RF-15, les claus `interval_ms` i `record`.
- RF-29: En carregar la pàgina, el sistema Snake ha de mostrar una pantalla d'inici amb el títol `SNAKE`, el rècord actual i tres botons `Fàcil`, `Normal` i `Difícil`, i no ha de començar la partida fins que el jugador en premi un.
- RF-30: Mentre l'estat sigui `pausa`, el sistema Snake ha de mostrar el text `PAUSA` sobre el tauler. El jugador ha de poder pausar i reprendre amb la tecla P o amb la barra espaiadora.
- RF-31: Quan l'estat sigui `game_over`, el sistema Snake ha de mostrar el text `GAME OVER - Puntuació: <n>`, el rècord amb el text `Rècord: <n>` i un botó `Tornar a jugar` que torni a la pantalla d'inici.

### 4.3 Requisits funcionals v3.0

**NPC ratolí (US-11)**
- RF-32: Quan la serp es mengi una poma, si la puntuació resultant és múltiple de 5 i no hi ha cap ratolí al tauler, el sistema Snake ha de fer aparèixer un ratolí en una casella lliure escollida a l'atzar (no ocupada per la serp ni per la poma) i ha d'establir `passos_ratoli` a 0.
- RF-33: El sistema Snake ha de mantenir com a màxim un ratolí al tauler.
- RF-34: A cada pas del joc, després de moure la serp, el sistema Snake ha d'incrementar `passos_ratoli` en 1 i, si el valor resultant és parell i inferior a 30, ha de moure el ratolí una casella.
- RF-35: Quan el ratolí es mogui, el sistema Snake l'ha de portar a la casella adjacent lliure (dins del tauler i no ocupada per la serp ni per la poma) amb la distància Manhattan més gran respecte al cap de la serp. En cas d'empat, ha d'aplicar la prioritat amunt, avall, esquerra, dreta. Si no hi ha cap casella adjacent lliure, el ratolí s'ha de quedar quiet.
- RF-36: Si el cap de la serp arriba a la casella del ratolí, el sistema Snake ha de sumar 3 punts a la puntuació, ha de fer créixer la serp una casella i ha de fer desaparèixer el ratolí.
- RF-37: Si `passos_ratoli` arriba a 30 sense que el ratolí hagi estat capturat, el sistema Snake ha de fer desaparèixer el ratolí.
- RF-38: L'estat retornat en JSON ha d'incloure la clau `ratoli`, amb la posició `[x, y]` o `null` si no hi ha cap ratolí al tauler.
- RF-39: El sistema Snake ha de dibuixar el ratolí al canvas en color gris.

### 4.4 Requisits no funcionals v1.0
- RNF-01: El sistema Snake ha d'utilitzar Flask per al backend i HTML5 Canvas amb JavaScript vanilla per al frontend, sense llibreries JavaScript externes ni CDN.
- RNF-02: El sistema Snake ha de ser accessible des del navegador a l'adreça `http://localhost:5000`.
- RNF-03: El sistema Snake ha de mantenir tota la lògica del joc al backend, en un mòdul Python independent de Flask.

## 5. Criteris d'acceptació i proves (Gherkin scenarios)

### 5.1 Escenaris v1.0 — Lògica del joc
- GS-01: Estat inicial de la partida (RF-01, RF-02, RF-08)
  Atès que s'inicia una partida nova
  quan es consulta l'estat del joc
  aleshores el tauler fa 17x15 caselles
  i la serp ocupa `(8, 7)` i `(7, 7)` amb direcció `dreta`
  i la puntuació és 0 i l'estat és `jugant`.

- GS-02: La poma inicial apareix en una casella lliure (RF-06)
  Atès que s'inicia una partida nova
  quan es consulta la posició de la poma
  aleshores la poma és dins del tauler
  i no coincideix amb cap casella de la serp.

- GS-03: La serp avança un pas (RF-03)
  Atès que la serp ocupa `(8, 7)` i `(7, 7)` amb direcció `dreta`
  i la poma no és a `(9, 7)`
  quan el joc avança un pas
  aleshores la serp ocupa `(9, 7)` i `(8, 7)`.

- GS-04: Canvi de direcció vàlid (RF-04)
  Atès que la serp ocupa `(8, 7)` i `(7, 7)` amb direcció `dreta`
  quan el jugador canvia la direcció a `amunt`
  i el joc avança un pas
  aleshores el cap de la serp és a `(8, 6)`.

- GS-05: Gir de 180° ignorat (RF-05)
  Atès que la serp ocupa `(8, 7)` i `(7, 7)` amb direcció `dreta`
  quan el jugador canvia la direcció a `esquerra`
  i el joc avança un pas
  aleshores el cap de la serp és a `(9, 7)`
  i l'estat és `jugant`.

- GS-06: Menjar una poma (RF-06, RF-07)
  Atès que la serp ocupa `(8, 7)` i `(7, 7)` amb direcció `dreta`
  i la poma és a `(9, 7)`
  quan el joc avança un pas
  aleshores la serp ocupa `(9, 7)`, `(8, 7)` i `(7, 7)`
  i la puntuació és 1
  i hi ha una poma nova en una casella lliure.

- GS-07: Xoc contra la paret dreta (RF-09)
  Atès que el cap de la serp és a `(16, 7)` amb direcció `dreta`
  quan el joc avança un pas
  aleshores l'estat és `game_over`.

- GS-08: Xoc contra la paret superior (RF-09)
  Atès que el cap de la serp és a `(8, 0)` amb direcció `amunt`
  quan el joc avança un pas
  aleshores l'estat és `game_over`.

- GS-09: Xoc contra el propi cos (RF-10)
  Atès que la serp ocupa `(5, 5)`, `(6, 5)`, `(6, 6)`, `(5, 6)` i `(4, 6)` amb direcció `avall`
  quan el joc avança un pas
  aleshores l'estat és `game_over`.

- GS-10: Moure's a la casella de la cua no és col·lisió (RF-10)
  Atès que la serp ocupa `(5, 5)`, `(6, 5)`, `(6, 6)` i `(5, 6)` amb direcció `avall`
  i la poma no és a `(5, 6)`
  quan el joc avança un pas
  aleshores l'estat és `jugant`
  i el cap de la serp és a `(5, 6)`.

- GS-11: Tauler ple (RF-11)
  Atès que la serp ocupa totes les caselles del tauler excepte la de la poma
  quan la serp es menja la poma
  aleshores l'estat és `game_over`.

### 5.2 Escenaris v1.0 — API i pàgina
- GS-12: La pàgina del joc es serveix correctament (RF-17)
  Atès que el servidor Flask està en marxa
  quan el navegador fa `GET /`
  aleshores la resposta té codi 200
  i el contingut inclou `<canvas id="joc"`.

- GS-13: Crear una partida nova per l'API (RF-12, RF-15)
  Atès que el servidor Flask està en marxa
  quan es fa `POST /api/partida`
  aleshores la resposta té codi 200
  i el JSON conté `amplada` 17, `alcada` 15, `serp` `[[8, 7], [7, 7]]`, `puntuacio` 0 i `estat` `jugant`.

- GS-14: Avançar un pas amb direcció per l'API (RF-13)
  Atès que s'ha creat una partida nova
  quan es fa `POST /api/pas` amb el JSON `{"direccio": "amunt"}`
  aleshores la resposta té codi 200
  i el primer element de `serp` és `[8, 6]`.

- GS-15: Direcció no vàlida (RF-16)
  Atès que s'ha creat una partida nova
  quan es fa `POST /api/pas` amb el JSON `{"direccio": "diagonal"}`
  aleshores la resposta té codi 400
  i el JSON és `{"error": "Direcció no vàlida"}`.

- GS-16: Pas en una partida finalitzada (RF-14)
  Atès que hi ha una partida amb estat `game_over`
  quan es fa `POST /api/pas`
  aleshores l'estat retornat és `game_over`
  i la posició de la serp no ha canviat.

### 5.3 Escenaris v2.0
Per als escenaris GS-23 a GS-26, el rècord es llegeix d'un fitxer temporal configurat a l'aplicació.

- GS-17: Partida en dificultat fàcil (RF-20, RF-28)
  Atès que el servidor Flask està en marxa
  quan es fa `POST /api/partida` amb el JSON `{"dificultat": "facil"}`
  aleshores el JSON retornat conté `interval_ms` 200.

- GS-18: Partida sense indicar dificultat (RF-20)
  Atès que el servidor Flask està en marxa
  quan es fa `POST /api/partida` sense cos JSON
  aleshores el JSON retornat conté `interval_ms` 150.

- GS-19: Dificultat no vàlida (RF-21)
  Atès que el servidor Flask està en marxa
  quan es fa `POST /api/partida` amb el JSON `{"dificultat": "extrema"}`
  aleshores la resposta té codi 400
  i el JSON és `{"error": "Dificultat no vàlida"}`.

- GS-20: Pausar una partida (RF-22)
  Atès que hi ha una partida amb estat `jugant`
  quan es fa `POST /api/pausa`
  aleshores l'estat retornat és `pausa`.

- GS-21: Un pas en pausa no mou la serp (RF-23)
  Atès que hi ha una partida amb estat `pausa` i la serp a `(8, 7)` i `(7, 7)`
  quan es fa `POST /api/pas` amb el JSON `{"direccio": "amunt"}`
  aleshores l'estat retornat és `pausa`
  i la serp continua a `[[8, 7], [7, 7]]`.

- GS-22: Reprendre una partida pausada (RF-22)
  Atès que hi ha una partida amb estat `pausa`
  quan es fa `POST /api/pausa`
  aleshores l'estat retornat és `jugant`.

- GS-23: Pausa en una partida finalitzada (RF-24)
  Atès que hi ha una partida amb estat `game_over`
  quan es fa `POST /api/pausa`
  aleshores l'estat retornat continua sent `game_over`.

- GS-24: Rècord inicial sense fitxer (RF-26, RF-28)
  Atès que el fitxer de rècord no existeix
  quan es fa `POST /api/partida`
  aleshores el JSON retornat conté `record` 0.

- GS-25: Nou rècord en acabar la partida (RF-25, RF-27)
  Atès que el rècord guardat és 2
  i hi ha una partida amb 3 punts i el cap de la serp a `(16, 7)` amb direcció `dreta`
  quan es fa `POST /api/pas`
  aleshores l'estat retornat és `game_over`
  i el fitxer de rècord conté `{"record": 3}`.

- GS-26: Partida que no supera el rècord (RF-27)
  Atès que el rècord guardat és 5
  i hi ha una partida amb 3 punts i el cap de la serp a `(16, 7)` amb direcció `dreta`
  quan es fa `POST /api/pas`
  aleshores l'estat retornat és `game_over`
  i el fitxer de rècord continua contenint `{"record": 5}`.

### 5.4 Escenaris v3.0

- GS-27: Aparició del ratolí (RF-32)
  Atès que la serp ocupa `(8, 7)` i `(7, 7)` amb direcció `dreta`, la puntuació és 4, la poma és a `(9, 7)` i no hi ha cap ratolí
  quan el joc avança un pas
  aleshores la puntuació és 5
  i hi ha un ratolí en una casella lliure del tauler (no ocupada per la serp ni per la poma).

- GS-28: El ratolí no apareix si la puntuació no és múltiple de 5 (RF-32)
  Atès que la serp ocupa `(8, 7)` i `(7, 7)` amb direcció `dreta`, la puntuació és 2, la poma és a `(9, 7)` i no hi ha cap ratolí
  quan el joc avança un pas
  aleshores la puntuació és 3
  i no hi ha cap ratolí al tauler.

- GS-29: El ratolí fuig del cap de la serp (RF-34, RF-35)
  Atès que la serp ocupa `(5, 7)` i `(4, 7)` amb direcció `dreta`, la poma és a `(0, 0)`
  i hi ha un ratolí a `(10, 7)` amb `passos_ratoli` igual a 1
  quan el joc avança un pas
  aleshores el cap de la serp és a `(6, 7)`
  i el ratolí és a `(10, 6)`.

- GS-30: El ratolí es queda quiet als passos senars (RF-34)
  Atès que la serp ocupa `(5, 7)` i `(4, 7)` amb direcció `dreta`, la poma és a `(0, 0)`
  i hi ha un ratolí a `(10, 7)` amb `passos_ratoli` igual a 0
  quan el joc avança un pas
  aleshores el ratolí continua a `(10, 7)`.

- GS-31: Capturar el ratolí (RF-36)
  Atès que la serp ocupa `(8, 7)` i `(7, 7)` amb direcció `dreta`, la puntuació és 5, la poma és a `(0, 0)`
  i hi ha un ratolí a `(9, 7)`
  quan el joc avança un pas
  aleshores la puntuació és 8
  i la serp ocupa `(9, 7)`, `(8, 7)` i `(7, 7)`
  i no hi ha cap ratolí al tauler.

- GS-32: El ratolí desapareix si no l'atrapen (RF-37)
  Atès que la serp ocupa `(5, 7)` i `(4, 7)` amb direcció `dreta`, la poma és a `(0, 0)`
  i hi ha un ratolí a `(10, 7)` amb `passos_ratoli` igual a 29
  quan el joc avança un pas
  aleshores no hi ha cap ratolí al tauler.

- GS-33: L'estat de l'API inclou el ratolí (RF-38)
  Atès que el servidor Flask està en marxa
  quan es fa `POST /api/partida`
  aleshores el JSON retornat conté la clau `ratoli` amb el valor `null`.
