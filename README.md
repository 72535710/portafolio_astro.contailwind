# Astro Starter Kit: Basics

```sh
npm create astro@latest -- --template basics
```

> 🧑‍🚀 **Seasoned astronaut?** Delete this file. Have fun!

## 🚀 Project Structure

Inside of your Astro project, you'll see the following folders and files:

```text
/
├── public/
│   └── favicon.svg
├── src
│   ├── assets
│   │   └── astro.svg
│   ├── components
│   │   └── Welcome.astro
│   ├── layouts
│   │   └── Layout.astro
│   └── pages
│       └── index.astro
└── package.json
```

To learn more about the folder structure of an Astro project, refer to [our guide on project structure](https://docs.astro.build/en/basics/project-structure/).

## 🧞 Commands

All commands are run from the root of the project, from a terminal:

| Command                   | Action                                           |
| :------------------------ | :----------------------------------------------- |
| `npm install`             | Installs dependencies                            |
| `npm run dev`             | Starts local dev server at `localhost:4321`      |
| `npm run build`           | Build your production site to `./dist/`          |
| `npm run preview`         | Preview your build locally, before deploying     |
| `npm run astro ...`       | Run CLI commands like `astro add`, `astro check` |
| `npm run astro -- --help` | Get help using the Astro CLI                     |

## 👀 Want to learn more?

Feel free to check [our documentation](https://docs.astro.build) or jump into our [Discord server](https://astro.build/chat).

## Migración, despliegue y checklist para presentación

Resumen de la migración:
- El sitio fue migrado a Astro + Tailwind. Se centralizaron estilos en `src/styles/base.css` (incluye `global.css`) y cada página importa su propio archivo `.css` cuando aplica (por ejemplo `src/pages/index.astro` importa `src/styles/index.css`).

Despliegue en Vercel (pasos rápidos):
1. Crear cuenta en Vercel y conectar el repositorio GitHub.
2. En Vercel, seleccionar el repo y usar la configuración por defecto para proyectos Astro (Build: `npm run build`, Output Directory: `dist`).
3. Variables de entorno: normalmente no hacen falta para este portafolio.
4. Desplegar — Vercel hará build y publicará la URL. Añade un dominio personalizado si lo deseas.

Comprobaciones para la entrega (relacionado con los criterios):
- Migración y despliegue: Verificar que el sitio esté publicado y sin errores en Vercel.
- Organización: cada página usa su propio `.astro` y, cuando corresponde, su `.css`. El archivo `src/styles/base.css` actúa como base compartida.
- Diseño/Animaciones: Uso de utilidades Tailwind y animaciones en `src/styles/global.css` (avatar flotante, card-hover, typing effect, etc.).
- Contenido: reemplaza la información de ejemplo por tus datos reales (CV, proyectos, contacto). Asegúrate de subir `cv.pdf` a `public/` si quieres que el botón de descarga funcione.
- Video de presentación: graba un video de hasta 10 minutos mostrando la migración, estructura del repo, CSS por página, uso de `base.css`, animaciones y el sitio publicado en Vercel.

Checklist para el video (máx. 10 min):
- Cámara encendida y audio claro.
- Mostrar la migración (qué se cambió y por qué).
- Mostrar la estructura de carpetas en GitHub y explicar convenciones.
- Abrir el código y demostrar que cada página importa su `.css` y que `base.css` contiene estilos globales.
- Mostrar al menos una animación o transición funcionando en el sitio publicado.
- Indicar la URL publicada en Vercel y navegar por el sitio.

Si quieres, puedo:
- Añadir `cv.pdf` en `public/` y completar la información real en las páginas.
- Preparar un guion breve para el video que te ayude a cubrir todos los puntos en menos de 10 minutos.

