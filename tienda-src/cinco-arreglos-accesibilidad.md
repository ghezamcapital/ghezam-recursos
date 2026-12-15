# Cinco fallos de accesibilidad en tiendas online y cómo corregirlos

## 1. Imágenes sin texto alternativo
```html
<!-- mal -->  <img src="zapatilla.jpg">
<!-- bien --> <img src="zapatilla.jpg" alt="Zapatilla de running azul, vista lateral">
```
Las imágenes decorativas llevan `alt=""`.

## 2. Campos de formulario sin etiqueta
```html
<!-- mal -->  <input type="email" placeholder="Correo">
<!-- bien --> <label for="correo">Correo electrónico</label>
<input id="correo" type="email" autocomplete="email">
```

## 3. Texto con poco contraste
Gris claro sobre blanco es el caso típico. Texto normal: al menos 4,5:1; texto grande: 3:1.
```css
/* mal */  color:#9a9a9a; background:#fff;
/* bien */ color:#595959; background:#fff;
```

## 4. Foco invisible
```css
/* mal */  :focus { outline: none; }
/* bien */ :focus-visible { outline: 3px solid #1F4E8C; outline-offset: 2px; }
```

## 5. Página sin idioma declarado
```html
<html lang="es">
```
Sin él, los lectores de pantalla pueden leer en el idioma equivocado.

## Muestra gratuita de una página
Si quieres revisar una página de tu tienda, en la ficha de ComplyEU puedes solicitar un extracto gratuito de la revisión orientativa (accesibilidad y puntos de revisión de privacidad y cookies). No sustituye una auditoría completa ni certifica el cumplimiento.

https://ghezamcapital.com/productos/complyeu/?o=github

---
Contenido elaborado con ayuda de IA y revisado. Información general, no asesoramiento profesional.
