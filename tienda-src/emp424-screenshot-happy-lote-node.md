# Capturar varias páginas públicas en PNG o PDF por lotes con Node.js (sin dependencias)

Cuando necesitas guardar evidencias visuales de páginas públicas (fichas de producto, portadas tras un despliegue o recibos HTML públicos) sin mantener Chromium ni instalar SDKs pesados, puedes lanzar un lote sencillo usando el `fetch` nativo de Node.js 18+.

## Requisitos

- Node.js 18 o superior.
- Clave de API de Screenshot Happy (el plan gratuito incluye **200 capturas al mes sin tarjeta**).
- Páginas públicas accesibles para el servicio (sin muro de inicio de sesión).

## Script (`capturar_lote.mjs`)

Guarda este archivo como `capturar_lote.mjs` y define tu clave en `SCREENSHOT_API_KEY`:

```javascript
import { mkdir, writeFile } from "node:fs/promises";
import path from "node:path";

const API_URL = "https://screenshot-api-production-ffd7.up.railway.app/screenshot";
const API_KEY = process.env.SCREENSHOT_API_KEY;

if (!API_KEY) {
  console.error("Falta la variable de entorno SCREENSHOT_API_KEY");
  process.exit(1);
}

// Sustituye estas URL de ejemplo por páginas públicas accesibles
const OBJETIVOS = [
  { nombre: "portada", url: "https://example.com/", formato: "png", fullPage: false },
  { nombre: "ficha-pdf", url: "https://example.com/", formato: "pdf", fullPage: true },
];

const FIRMAS = {
  png: [0x89, 0x50, 0x4e, 0x47],
  jpeg: [0xff, 0xd8, 0xff],
  pdf: [0x25, 0x50, 0x44, 0x46], // %PDF
};

function firmaValida(buf, formato) {
  const esperada = FIRMAS[formato];
  if (!esperada || buf.length < esperada.length) return false;
  return esperada.every((byte, idx) => buf[idx] === byte);
}

async function capturarUno(item, carpetaSalida) {
  const params = new URLSearchParams({
    url: item.url,
    format: item.formato,
    width: "1280",
    height: "800",
    full_page: String(Boolean(item.fullPage)),
  });

  const resp = await fetch(`${API_URL}?${params.toString()}`, {
    headers: { "x-api-key": API_KEY },
  });

  if (!resp.ok) {
    const detalle = (await resp.text()).slice(0, 200);
    return { nombre: item.nombre, url: item.url, ok: false, status: resp.status, error: detalle };
  }

  const bytes = Buffer.from(await resp.arrayBuffer());
  if (!firmaValida(bytes, item.formato)) {
    return {
      nombre: item.nombre,
      url: item.url,
      ok: false,
      status: resp.status,
      error: `Respuesta recibida (${bytes.length} B) sin cabecera esperada para ${item.formato}`,
    };
  }

  const archivo = path.join(carpetaSalida, `${item.nombre}.${item.formato}`);
  await writeFile(archivo, bytes);
  return {
    nombre: item.nombre,
    url: item.url,
    ok: true,
    status: resp.status,
    archivo,
    bytes: bytes.length,
    fechaUtc: new Date().toISOString(),
  };
}

async function main() {
  const carpeta = "capturas_lote";
  await mkdir(carpeta, { recursive: true });
  const resumen = [];

  for (const item of OBJETIVOS) {
    const resultado = await capturarUno(item, carpeta);
    resumen.push(resultado);
    console.log(resultado.ok ? `OK   ${resultado.archivo} (${resultado.bytes} B)` : `FAIL ${resultado.nombre}: ${resultado.error}`);
  }

  await writeFile(path.join(carpeta, "manifiesto.json"), JSON.stringify(resumen, null, 2) + "\n", "utf8");
  const fallos = resumen.filter((r) => !r.ok).length;
  process.exit(fallos === 0 ? 0 : 1);
}

main();
```

## Cómo ejecutarlo

```bash
export SCREENSHOT_API_KEY="tu_clave_gratuita"
node capturar_lote.mjs
```

### Qué comprueba el script automáticamente

1. **Clave presente:** detiene la ejecución con código de salida `1` si `SCREENSHOT_API_KEY` está vacía.
2. **Código HTTP y firma binaria:** valida que el cuerpo devuelto empiece por la cabecera real de PNG, JPEG o PDF (`%PDF`), evitando guardar páginas de error HTML como si fueran capturas válidas.
3. **Manifiesto auditable:** escribe `capturas_lote/manifiesto.json` con URL, tamaño en bytes y fecha UTC de cada captura.

## Consigue tu clave gratuita (200 capturas/mes sin tarjeta)

Prueba la demo en vivo y pide tu clave gratuita en:
https://ghezamcapital.com/productos/screenshot-happy/?o=github

---
Contenido elaborado con ayuda de IA y revisado. Información general, no asesoramiento técnico vinculante.
