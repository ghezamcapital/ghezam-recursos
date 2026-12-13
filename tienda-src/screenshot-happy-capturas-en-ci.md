# Capturas de tu web tras cada despliegue (GitHub Actions + Screenshot Happy)

Guardar una captura de la página cuando un despliegue termina bien sirve de prueba visual y de histórico. Este flujo se dispara con el evento `deployment_status` de GitHub, solo cuando el estado es `success`, y comprueba que la captura se genera.

## 1. Clave de API
Plan gratuito: hasta 200 capturas al mes, sin tarjeta. Guarda la clave como secreto del repositorio con el nombre `SCREENSHOT_API_KEY`.

## 2. Flujo
Guarda este YAML en tu repositorio como `.github/workflows/captura-tras-despliegue.yml` (en la rama por defecto).
```yaml
name: captura-tras-despliegue
on:
  deployment_status:
  workflow_dispatch:
    inputs:
      url:
        description: "Página a capturar"
        required: false
jobs:
  captura:
    if: github.event_name == 'workflow_dispatch' || github.event.deployment_status.state == 'success'
    runs-on: ubuntu-latest
    steps:
      - name: Capturar la página
        env:
          SCREENSHOT_API_KEY: ${{ secrets.SCREENSHOT_API_KEY }}
          URL_A_CAPTURAR: ${{ github.event.deployment_status.environment_url || inputs.url || 'https://TU-SITIO.example/' }}
        run: |
          curl -fsS --get "https://screenshot-api-production-ffd7.up.railway.app/screenshot" \
            --data-urlencode "url=$URL_A_CAPTURAR" \
            --data-urlencode "width=1280" --data-urlencode "height=800" \
            --data-urlencode "format=png" \
            -H "x-api-key: $SCREENSHOT_API_KEY" -o captura.png
      - name: Comprobar la captura
        run: |
          test -s captura.png
          head -c 8 captura.png | od -An -c
          echo "Captura de $URL_A_CAPTURAR: $(wc -c < captura.png) bytes" >> "$GITHUB_STEP_SUMMARY"
        env:
          URL_A_CAPTURAR: ${{ github.event.deployment_status.environment_url || inputs.url || 'https://TU-SITIO.example/' }}
```

Cómo funciona:
- `deployment_status` se emite cuando un despliegue cambia de estado. El `if` deja pasar solo `state == 'success'`, así que no se captura nada si el despliegue falla o sigue pendiente.
- La URL sale de `github.event.deployment_status.environment_url`, que rellena la plataforma de despliegue si la integración la informa. Si viene vacía (o lanzas el flujo a mano sin indicar nada) se usa el valor por defecto `https://TU-SITIO.example/`: cámbialo por una página pública tuya.
- `workflow_dispatch` permite ejecutarlo a mano, con una URL opcional.
- `deployment_status` solo se dispara si tu plataforma de despliegue crea despliegues (deployments) en GitHub. Si no lo hace, usa `workflow_dispatch`. En una ejecución por `deployment_status`, `GITHUB_SHA` es el commit desplegado y `GITHUB_REF` la rama o etiqueta desplegada (según la documentación oficial).
- Para `workflow_dispatch`, el archivo debe estar en la rama por defecto del repositorio para que aparezca el botón «Run workflow» en la pestaña Actions.
- Este flujo no sube la captura como artefacto: solo comprueba que existe, que no está vacía y anota su tamaño en el resumen del trabajo. Si quieres conservar el PNG, añade tú la acción de subida de artefactos de GitHub (`actions/upload-artifact`) fijada a un commit concreto tras revisarla en su repositorio oficial.
- `format` admite `png`, `jpeg` o `pdf`. Si cambias el formato, cambia también la extensión del archivo de salida (`-o`) y la de la comprobación.
- Si el secreto no está definido o es inválido, la llamada falla y el paso se marca en rojo, que es lo que quieres en CI.

Documentación oficial:
- Evento `deployment_status`: https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#deployment_status
- Subida de artefactos (opcional, no incluida): https://github.com/actions/upload-artifact

Clave gratuita y más información: https://ghezamcapital.com/productos/screenshot-happy/?o=github

---
Contenido elaborado con ayuda de IA y revisado. Información general, no asesoramiento profesional.
