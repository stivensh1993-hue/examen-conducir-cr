# Vía Libre CR

Sitio web estático para practicar el examen teórico de conducir de Costa Rica: cursos por capítulo (según el temario del Manual del Conductor COSEVI), un simulacro de práctica con puntuación y reintento, y una pestaña de videos.

No necesita servidor ni base de datos: es HTML, CSS y JavaScript puro, listo para publicarse en **GitHub Pages**.

## Estructura del proyecto

```
examen-conducir-cr/
├── index.html          → estructura de las 3 pestañas (Cursos, Practicar, Videos)
├── css/
│   └── style.css       → estilos
├── js/
│   ├── icons.js          → íconos SVG de señales de tránsito y seguridad
│   ├── illustrations.js  → ilustraciones tipo banner, una por capítulo
│   ├── questions.js      → contenido de los 6 capítulos + banco de 120 preguntas + videos
│   └── app.js            → lógica: pestañas, motor del quiz, quick-checks, render de videos
├── assets/
│   └── manual-via-libre-cr.pdf  → manual resumen descargable (generado con build_pdf.py)
├── build_pdf.py         → script Python que genera el PDF (no hace falta ejecutarlo salvo que quieras editar el PDF)
└── README.md
```

## Cómo publicarlo en GitHub Pages

1. Creá un repositorio nuevo en GitHub (por ejemplo `examen-conducir-cr`).
2. Subí todos los archivos de esta carpeta a la raíz del repositorio (podés arrastrarlos en la interfaz web de GitHub, o con git):
   ```bash
   git init
   git add .
   git commit -m "Primera versión del sitio"
   git branch -M main
   git remote add origin https://github.com/TU-USUARIO/examen-conducir-cr.git
   git push -u origin main
   ```
3. En el repositorio, andá a **Settings → Pages**.
4. En "Build and deployment", elegí **Deploy from a branch**, rama `main` y carpeta `/root`.
5. Guardá. GitHub te va a dar una URL del tipo `https://TU-USUARIO.github.io/examen-conducir-cr/` (tarda uno o dos minutos en activarse).

## Cómo agregar o editar preguntas

Todo el contenido de estudio vive en `js/questions.js`:

- `CHAPTERS`: los 6 capítulos que aparecen en la pestaña Cursos. Cada uno tiene `facts` (resumen corto), `signs` (íconos de señales, si aplica) y `lesson` (intro, `sections` con lecciones detalladas, un `example` y `checks`: preguntas rápidas de verificación dentro del capítulo).
- `QUESTIONS`: el banco de 120 preguntas del simulacro (20 por capítulo). Cada pregunta tiene:
  ```js
  {
    chapter: "cap2",              // a qué capítulo pertenece
    q: "Texto de la pregunta",
    options: ["A", "B", "C", "D"],
    correct: 1,                    // índice (0-3) de la opción correcta
    exp: "Explicación que se muestra después de responder"
  }
  ```
  Para agregar una pregunta, copiá ese bloque dentro del arreglo `QUESTIONS` y ajustá los valores.
- `VIDEOS`: tarjetas de la pestaña Videos (título, descripción, URL de embed de YouTube y enlace).

Los íconos de señales están en `js/icons.js` y las ilustraciones de cada capítulo en `js/illustrations.js` — ambos son SVG propios, no imágenes de terceros, así que no hay problema de derechos al publicarlos.

No hace falta tocar `app.js` para agregar contenido: el motor del quiz arma automáticamente el simulacro (40 de las 120 preguntas, al azar), el repaso rápido (15 preguntas) y la práctica por capítulo a partir de lo que haya en `QUESTIONS`.

## El PDF descargable

El botón "Descargar manual resumen (PDF)" en la pestaña Cursos apunta a `assets/manual-via-libre-cr.pdf`. Ese archivo ya está generado y listo para subir a GitHub tal cual — no hace falta hacer nada más.

Si en el futuro querés editar el contenido del PDF (por ejemplo, actualizar un dato), editá `build_pdf.py` y volvé a generarlo con:
```bash
pip install reportlab pypdf --break-system-packages
python3 build_pdf.py
```
Esto sobrescribe `assets/manual-via-libre-cr.pdf` con la nueva versión.

## Aviso importante

Este es un proyecto de estudio independiente. No es un producto oficial del MOPT ni del COSEVI, y el banco de preguntas es de elaboración propia (no son las preguntas reales del examen). Antes de tu examen, confirmá la información contra el Manual del Conductor vigente y los canales oficiales de COSEVI (`https://educacionvial.go.cr/`).
