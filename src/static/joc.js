const canvas = document.getElementById("joc");
const ctx = canvas.getContext("2d");
const info = document.getElementById("info");
const pantallaInici = document.getElementById("pantalla-inici");
const recordInici = document.getElementById("record-inici");
const missatgeFinal = document.getElementById("missatge-final");
const recordFinal = document.getElementById("record-final");
const botonsDificultat = document.getElementById("botons-dificultat");
const botoTornar = document.getElementById("tornar-jugar");
const mida = 30;
let direccio = "dreta";
let ultimaDireccioEnviada = "dreta";
let estatActual = null;
let bucle = null;

const tecles = {
  ArrowUp: "amunt",
  ArrowDown: "avall",
  ArrowLeft: "esquerra",
  ArrowRight: "dreta",
  w: "amunt",
  a: "esquerra",
  s: "avall",
  d: "dreta",
  W: "amunt",
  A: "esquerra",
  S: "avall",
  D: "dreta",
};

function dibuixar(estat) {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.fillStyle = "#f7f7f7";
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  if (estat.poma) {
    ctx.fillStyle = "red";
    ctx.fillRect(estat.poma[0] * mida, estat.poma[1] * mida, mida, mida);
  }

  if (estat.ratoli) {
    ctx.fillStyle = "grey";
    ctx.fillRect(estat.ratoli[0] * mida, estat.ratoli[1] * mida, mida, mida);
  }

  ctx.fillStyle = "green";
  for (const part of estat.serp) {
    ctx.fillRect(part[0] * mida, part[1] * mida, mida, mida);
  }

  if (estat.estat === "pausa") {
    ctx.fillStyle = "rgba(0, 0, 0, 0.35)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "white";
    ctx.font = "48px sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("PAUSA", canvas.width / 2, canvas.height / 2);
    ctx.textAlign = "start";
    ctx.textBaseline = "alphabetic";
  }

  if (estat.estat === "game_over") {
    info.textContent = "GAME OVER - Puntuació: " + estat.puntuacio;
  } else {
    info.textContent = "Puntuació: " + estat.puntuacio;
  }
}

function mostrarInici(record) {
  if (typeof record === "number") {
    recordInici.textContent = "Rècord: " + record;
  }
  missatgeFinal.style.display = "none";
  recordFinal.style.display = "none";
  botoTornar.style.display = "none";
  botonsDificultat.style.display = "flex";
  pantallaInici.style.display = "flex";
}

function mostrarGameOver(estat) {
  missatgeFinal.textContent = "GAME OVER - Puntuació: " + estat.puntuacio;
  recordFinal.textContent = "Rècord: " + estat.record;
  recordInici.textContent = "Rècord: " + estat.record;
  missatgeFinal.style.display = "block";
  recordFinal.style.display = "block";
  botonsDificultat.style.display = "none";
  botoTornar.style.display = "inline-block";
  pantallaInici.style.display = "flex";
}

function amagarInici() {
  pantallaInici.style.display = "none";
}

function aturarBucle() {
  if (bucle !== null) {
    clearInterval(bucle);
    bucle = null;
  }
}

async function crearPartida(dificultat) {
  const resposta = await fetch("/api/partida", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ dificultat: dificultat }),
  });
  estatActual = await resposta.json();
  direccio = "dreta";
  ultimaDireccioEnviada = "dreta";
  dibuixar(estatActual);
  return estatActual;
}

async function pas() {
  if (!estatActual || estatActual.estat === "game_over" || estatActual.estat === "pausa") {
    return;
  }
  const resposta = await fetch("/api/pas", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ direccio: direccio }),
  });
  estatActual = await resposta.json();
  ultimaDireccioEnviada = direccio;
  dibuixar(estatActual);
  if (estatActual.estat === "game_over") {
    aturarBucle();
    mostrarGameOver(estatActual);
  }
}

async function alternarPausa() {
  if (!estatActual || estatActual.estat === "game_over") {
    return;
  }
  const resposta = await fetch("/api/pausa", { method: "POST" });
  estatActual = await resposta.json();
  dibuixar(estatActual);
}

async function iniciarJoc(dificultat) {
  aturarBucle();
  amagarInici();
  const estat = await crearPartida(dificultat);
  bucle = setInterval(pas, estat.interval_ms);
}

document.addEventListener("keydown", (event) => {
  if (event.key === "p" || event.key === "P" || event.code === "Space") {
    event.preventDefault();
    alternarPausa();
    return;
  }
  const nova = tecles[event.key];
  if (nova) {
    direccio = nova;
  }
});

for (const boto of document.querySelectorAll("[data-dificultat]")) {
  boto.addEventListener("click", () => {
    iniciarJoc(boto.dataset.dificultat);
  });
}

botoTornar.addEventListener("click", () => {
  const record = estatActual ? estatActual.record : 0;
  mostrarInici(record);
});

mostrarInici();
