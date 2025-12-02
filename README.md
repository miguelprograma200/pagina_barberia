# Página Barbería

Proyecto: página web estática para una barbería, desarrollada con HTML y CSS.

## Descripción
Esta es una página web sencilla y responsiva para una barbería. Incluye secciones típicas como inicio, servicios, galería, precios y contacto. Está pensada para servir como plantilla o punto de partida para mostrar información de un negocio de peluquería/barbería.

## Tecnologías
- HTML (≈60%)
- CSS (≈39%)
- Archivos estáticos (imágenes, fuentes) (≈1%)

No requiere backend ni base de datos.

## Funcionalidades
- Diseño responsive básico (adaptación a móviles y escritorio).
- Secciones para presentar servicios, equipo, galería y datos de contacto.
- Formulario de contacto (front-end; necesita integración con un servicio o backend para funcionar).
- Estilos personalizados con CSS.

## Vista previa
- Abre el archivo `index.html` en tu navegador.
- Si prefieres ejecutar un servidor local (recomendado para pruebas de rutas y fetch), desde la carpeta del proyecto puedes usar:
  - Python 3:
    ```
    python -m http.server 8000
    ```
    Luego abre http://localhost:8000 en tu navegador.
  - Node (http-server):
    ```
    npx http-server -p 8000
    ```

## Estructura del proyecto (ejemplo)
- index.html
- css/
  - styles.css
- img/
  - (imágenes de la barbería / galería)
- fonts/
  - (tipografías si las hay)
- README.md

(Ajusta según el contenido real del repositorio.)

## Cómo personalizar
1. Reemplaza textos y logotipo en `index.html`.
2. Sustituye imágenes en la carpeta `img/` por tus fotos.
3. Modifica colores, tipografías y espaciados en `css/styles.css`.
4. Para que el formulario de contacto envíe mensajes, integra un servicio (por ejemplo: Formspree, Netlify Forms) o conecta un endpoint propio.

## Despliegue
- GitHub Pages: en la configuración del repositorio, habilita Pages apuntando a la rama `main` (o `gh-pages`) y la carpeta raíz o `/docs`.
- Cualquier servicio de hosting estático (Netlify, Vercel, Surge) funciona subiendo la carpeta del proyecto.

## Contribuciones
- Si quieres mejorar la plantilla, crea un fork, haz tus cambios y abre un pull request.
- Buenas contribuciones:
  - Mejora de accesibilidad (atributos alt, roles).
  - Optimización de imágenes.
  - Versión móvil mejorada y tests de usabilidad.
  - Integración de formulario de contacto funcional.

## Licencia
Este proyecto puede licenciarse bajo MIT (o la que prefieras). Añade un archivo `LICENSE` con el texto correspondiente.

## Contacto
- Autor: miguelprograma200
- GitHub: https://github.com/miguelprograma200

¿Quieres que lo traduzca al inglés, que añada un badge de licencia o que genere un archivo LICENSE (MIT) para ti? 
