// Nativa en el navegador: el modelo corre en el dispositivo de quien usa la página.
// La foto NUNCA sale del dispositivo: no hay servidor que la reciba.

import { redimensionar } from './imagen.js';
import { OTRA, responder } from './respuesta.js';

// De dónde salen el modelo y LiteRT.js. Se pueden cambiar con parámetros de la URL
// (?modelo=… &litert=… &wasm=…) para probar con archivos locales.
const parametros = new URLSearchParams(location.search);
const MODELO = parametros.get('modelo') ?? 'https://huggingface.co/lauvelazquez/nativa-flora-patagonica/resolve/main/';
const LITERT = parametros.get('litert') ?? 'https://cdn.jsdelivr.net/npm/@litertjs/core@2.6.0/+esm';
const WASM = parametros.get('wasm') ?? 'https://cdn.jsdelivr.net/npm/@litertjs/core@2.6.0/wasm/';

const $ = (id) => document.getElementById(id);
const estado = { config: null, especies: {}, modelo: null, litert: null };

function avisar(texto, tipo = '') {
  $('estado').textContent = texto;
  $('estado').className = `estado ${tipo}`;
}

function leerCsv(texto) {
  const [cabecera, ...filas] = texto.trim().split(/\r?\n/).map((l) => l.split(','));
  return Object.fromEntries(filas.map((f) => [f[0], Object.fromEntries(cabecera.map((c, i) => [c, f[i]]))]));
}

async function bajarConProgreso(url, alAvanzar) {
  const r = await fetch(url);
  if (!r.ok) throw new Error(`No se pudo bajar ${url} (${r.status})`);
  const total = Number(r.headers.get('content-length')) || 0;
  const lector = r.body.getReader();
  const partes = [];
  let recibido = 0;
  for (;;) {
    const { done, value } = await lector.read();
    if (done) break;
    partes.push(value);
    recibido += value.length;
    alAvanzar(recibido, total);
  }
  const bytes = new Uint8Array(recibido);
  let i = 0;
  for (const p of partes) { bytes.set(p, i); i += p.length; }
  return bytes;
}

async function cargar() {
  try {
    avisar('Cargando la configuración…');
    const [config, especies] = await Promise.all([
      fetch(`${MODELO}config_app.json`).then((r) => r.json()),
      fetch(`${MODELO}especies.csv`).then((r) => r.text()),
    ]);
    estado.config = config;
    estado.especies = leerCsv(especies);
    mostrarEspecies();

    avisar('Preparando el motor (LiteRT)…');
    estado.litert = await import(LITERT);
    await estado.litert.loadLiteRt(WASM);

    const bytes = await bajarConProgreso(`${MODELO}${config.modelo_tflite}`, (n, total) => {
      const mb = (n / 1e6).toFixed(1);
      avisar(total ? `Bajando el modelo: ${mb} de ${(total / 1e6).toFixed(1)} MB (solo la primera vez)…`
        : `Bajando el modelo: ${mb} MB…`);
    });
    avisar('Preparando el modelo…');
    // 'wasm' = CPU. Es igual de exacto en todos los navegadores y alcanza para una foto por vez.
    estado.modelo = await estado.litert.loadAndCompile(bytes, { accelerator: 'wasm' });
    avisar('Listo. Sacá o elegí una foto.', 'listo');
    $('foto').disabled = false;
    $('galeria').disabled = false;
  } catch (e) {
    console.error(e);
    avisar(`No se pudo cargar el modelo: ${e.message}`, 'error');
  }
}

function mostrarEspecies() {
  const nombres = estado.config.clases.filter((c) => c !== OTRA);
  $('especies').textContent = nombres.join(', ');
  $('cantidad').textContent = nombres.length;
  const acierto = estado.config.resultados_prueba?.['acierto especie'];
  if (acierto) $('acierto').textContent = porcentaje(acierto);
}

async function leerFoto(archivo) {
  // createImageBitmap respeta la orientación EXIF (fotos de celular giradas).
  const bitmap = await createImageBitmap(archivo, { imageOrientation: 'from-image' });
  const lienzo = new OffscreenCanvas(bitmap.width, bitmap.height);
  const ctx = lienzo.getContext('2d');
  ctx.drawImage(bitmap, 0, 0);
  const { data } = ctx.getImageData(0, 0, bitmap.width, bitmap.height);
  const [alto, ancho] = estado.config.tamano;
  return redimensionar(data, bitmap.width, bitmap.height, alto, ancho);
}

export async function predecir(archivo) {
  const { Tensor } = estado.litert;
  const [alto, ancho] = estado.config.tamano;
  const entrada = new Tensor(await leerFoto(archivo), [1, alto, ancho, 3]);
  const salidas = await estado.modelo.run(entrada);
  entrada.delete();
  const prob = Array.from(salidas[0].toTypedArray());
  for (const s of salidas) s.delete();
  const c = estado.config;
  const r = responder(prob, c.clases, c.umbral_especie, c.umbral_grupo, c.grupos, c.invasoras ?? [], c.umbral_invasora ?? null);
  return { r, prob };
}

function porcentaje(p) {
  return `${(100 * p).toFixed(0)} %`;
}

function ficha(nombre) {
  const e = estado.especies[nombre];
  if (!e) return '';
  let html = `<p><em>${e.nombre_cientifico}</em> · ${e.ambiente}</p>`;
  if (e.estatus === 'invasora') {
    html += '<p class="alerta">🚩 <strong>Especie exótica invasora.</strong> Antes de arrancarla o reportarla, '
      + 'confirmá la identificación: confundir una nativa sería peor que no hacer nada.</p>';
  }
  return html;
}

function textoRespuesta(r) {
  if (r.nivel === 'especie') return `<h2>🌿 ${r.respuesta}</h2>${ficha(r.respuesta)}`;
  if (r.nivel === 'grupo') {
    return `<h2>🌳 Es un ${r.respuesta.split(' (')[0]}</h2><p>Probablemente ${r.miembros.join(', ')}, `
      + 'pero con esta foto no puedo distinguir cuál. Una foto de cerca de la hoja ayudaría.</p>';
  }
  if (r.nivel === 'otra') {
    return '<h2>🔎 No la conozco</h2><p>Parece una planta que no está entre las que aprendí. '
      + 'Puede ser otra especie, o una foto muy distinta de las que vi al entrenar.</p>';
  }
  let html = '<h2>🤔 No estoy segura</h2><p>Abajo están las tres opciones más probables. '
    + 'Probá con otra foto: más cerca, con buena luz y mostrando hoja o flor.</p>';
  if (r.posible_invasora) {
    html += '<p class="alerta">Podría ser una invasora, pero no tengo la confianza suficiente para avisarte.</p>';
  }
  return html;
}

function mostrar({ r }) {
  $('respuesta').innerHTML = textoRespuesta(r);
  $('top3').innerHTML = r.top3.map(([nombre, p]) => `
    <li><span>${nombre}</span><span class="barra"><span style="width:${(100 * p).toFixed(1)}%"></span></span>
    <span>${porcentaje(p)}</span></li>`).join('');
  $('resultado').hidden = false;
}

async function alElegir(evento) {
  const archivo = evento.target.files[0];
  if (!archivo || !estado.modelo) return;
  $('vista').src = URL.createObjectURL(archivo);
  $('vista').hidden = false;
  avisar('Mirando la foto…');
  try {
    const resultado = await predecir(archivo);
    mostrar(resultado);
    window.ultimoResultado = resultado; // para pruebas automáticas
    avisar('Listo. Podés probar con otra foto.', 'listo');
  } catch (e) {
    console.error(e);
    avisar(`No pude analizar la foto: ${e.message}`, 'error');
  }
  evento.target.value = '';
}

$('foto').addEventListener('change', alElegir);
$('galeria').addEventListener('change', alElegir);
cargar();
