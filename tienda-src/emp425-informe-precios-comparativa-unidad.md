# Comparar precios de competidores por unidad (sin mezclar divisas y con fuente y fecha)

Al comparar tarifas públicas de competidores (SaaS, APIs o tiendas online), mirar solo la cuota mensual engaña: un plan de 7 USD y otro de 29 EUR pueden incluir volúmenes muy distintos, condiciones de IVA diferentes o límites ocultos.

Esta guía incluye una tabla de muestra real (capturada el **2026-12-10** sobre páginas públicas de APIs de capturas de pantalla) y un script en Python 3 sin dependencias externas para calcular el **precio por cada 1.000 unidades**, conservando siempre la moneda original, el estado del IVA, la URL de origen y la fecha de captura.

## 1. Muestra real de datos capturados (2026-12-10)

> **Transparencia:** **Screenshot Happy** es un producto propio de GheZam Capital y se incluye aquí como referencia comparativa junto a tres competidores públicos. Los importes están tal como figuran en cada web, **sin convertir divisas** (EUR frente a USD). En este tipo de servicio (APIs SaaS) no aplican envíos ni cupones de cesta, que en un informe de tienda online sí se revisan y se marcan como «no encontrado» si no son públicos.

| Proveedor | Plan | Cuota publicada | Volumen/mes | Precio / 1.000 capturas | Plan gratis | IVA según web | Fuente (captura: 2026-12-10) |
|---|---|---|---|---|---|---|---|
| Screenshot Happy *(producto propio)* | Starter | 9 EUR/mes | 2.000 | 4,50 EUR | 200/mes | IVA no verificado | `https://screenshot-api-production-ffd7.up.railway.app/#pricing` |
| Screenshot Happy *(producto propio)* | Growth | 29 EUR/mes | 10.000 | 2,90 EUR | 200/mes | IVA no verificado | `https://screenshot-api-production-ffd7.up.railway.app/#pricing` |
| ScreenshotOne | Basic | 17 USD/mes | 2.000 | 8,50 USD | 100/mes | IVA excluido | `https://screenshotone.com/pricing/` |
| ScreenshotOne | Growth | 79 USD/mes | 10.000 | 7,90 USD | 100/mes | IVA excluido | `https://screenshotone.com/pricing/` |
| ScreenshotOne | Scale | 259 USD/mes | 50.000 | 5,18 USD | 100/mes | IVA excluido | `https://screenshotone.com/pricing/` |
| ApiFlash | Lite | 7 USD/mes | 1.000 | 7,00 USD | 100/mes | IVA no verificado | `https://apiflash.com/#pricing` |
| ApiFlash | Medium | 35 USD/mes | 10.000 | 3,50 USD | 100/mes | IVA no verificado | `https://apiflash.com/#pricing` |
| ApiFlash | Large | 180 USD/mes | 100.000 | 1,80 USD | 100/mes | IVA no verificado | `https://apiflash.com/#pricing` |
| Urlbox | Lo-Fi | 19 USD/mes | 2.000 | 9,50 USD | Sin plan gratis (7 días prueba) | IVA excluido | `https://urlbox.com/pricing` |
| Urlbox | Hi-Fi | 49 USD/mes | 5.000 | 9,80 USD | Sin plan gratis (7 días prueba) | IVA excluido | `https://urlbox.com/pricing` |
| Urlbox | Ultra | 99 USD/mes | 15.000 | 6,60 USD | Sin plan gratis (7 días prueba) | IVA excluido | `https://urlbox.com/pricing` |

## 2. Script reproducible (`comparar_tarifas_unidad.py`)

Guarda el código siguiente y ejecútalo con `python3 comparar_tarifas_unidad.py` para recalcular el coste por cada 1.000 unidades y detectar el mínimo por proveedor sin mezclar divisas:

```python
from decimal import Decimal as D, ROUND_HALF_UP

CAPTURA = "2026-12-10"
PLANES = [
    ("Screenshot Happy (propio)", "Starter", D("9"), 2000, "EUR", "IVA no verificado"),
    ("Screenshot Happy (propio)", "Growth", D("29"), 10000, "EUR", "IVA no verificado"),
    ("ScreenshotOne", "Basic", D("17"), 2000, "USD", "IVA excluido"),
    ("ScreenshotOne", "Growth", D("79"), 10000, "USD", "IVA excluido"),
    ("ScreenshotOne", "Scale", D("259"), 50000, "USD", "IVA excluido"),
    ("ApiFlash", "Lite", D("7"), 1000, "USD", "IVA no verificado"),
    ("ApiFlash", "Medium", D("35"), 10000, "USD", "IVA no verificado"),
    ("ApiFlash", "Large", D("180"), 100000, "USD", "IVA no verificado"),
    ("Urlbox", "Lo-Fi", D("19"), 2000, "USD", "IVA excluido"),
    ("Urlbox", "Hi-Fi", D("49"), 5000, "USD", "IVA excluido"),
    ("Urlbox", "Ultra", D("99"), 15000, "USD", "IVA excluido"),
]


def por_mil(precio: D, volumen: int) -> D:
    return (precio * D("1000") / D(volumen)).quantize(D("0.01"), ROUND_HALF_UP)


def main() -> None:
    print(f"Captura de precios públicos: {CAPTURA} (importes sin convertir entre EUR y USD)\n")
    mejores = {}
    for prov, plan, precio, vol, moneda, iva in PLANES:
        pm = por_mil(precio, vol)
        print(f"{prov:26s} | {plan:7s} | {precio:3} {moneda}/mes | {vol:7,d} | {pm:5.2f} {moneda}/1.000 | {iva}")
        if prov not in mejores or pm < mejores[prov][0]:
            mejores[prov] = (pm, plan, moneda)

    print("\nMínimo por proveedor (en su moneda original):")
    for prov, (pm, plan, moneda) in mejores.items():
        print(f"- {prov} ({plan}): {pm:.2f} {moneda} por 1.000 capturas")


if __name__ == "__main__":
    main()
```

### Resultado comprobado

- `Screenshot Happy (propio)` (`Growth`): **2,90 EUR** por 1.000 capturas
- `ScreenshotOne` (`Scale`): **5,18 USD** por 1.000 capturas
- `ApiFlash` (`Large`): **1,80 USD** por 1.000 capturas
- `Urlbox` (`Ultra`): **6,60 USD** por 1.000 capturas

*(Importes en monedas distintas, no convertidos entre sí. Foto de un solo día; no incluye histórico ni datos privados.)*

## 3. Si prefieres recibir el informe ya hecho para tu sector

En **GheZam Capital** preparamos el **Informe de precios de hasta 5 competidores** que tú eliges: planes, importes, precio por unidad si aplica, ofertas y gastos de envío públicos, cada dato con su dirección y fecha (lo que no es público se marca «no encontrado», sin estimaciones).

- **Precio único:** **39 €** (sin suscripción).
- **Entrega:** PDF por correo en un máximo de **3 días laborables**.
- **Muestra gratuita con tu web:** escribe a `ghezamcapital+empresa@gmail.com`.

Encarga el informe aquí: https://ghezamcapital.com/productos/ir/informe-precios/?o=github

---
Contenido elaborado con apoyo de IA y revisado. Datos de ejemplo leídos de páginas públicas el 2026-12-10; informe meramente informativo, sin asesoramiento legal ni garantía comercial.
