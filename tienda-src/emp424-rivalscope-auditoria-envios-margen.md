# Comparar el precio final puesto en casa (producto + envío + cupón) frente a tus competidores

Comparar solo el precio de catálogo suele distorsionar la posición real de tu tienda online: un competidor con un producto 4 € más caro puede salir más barato en cesta si ofrece envío gratis desde un umbral menor o un cupón visible en portada.

Esta guía incluye un formato CSV mínimo y un script en Python 3 (sin dependencias externas) para calcular el **precio puesto en casa** con dos escenarios de cesta (1 unidad y 2 unidades), registrando siempre la **fuente** y la **fecha** de captura.

## 1. Datos de ejemplo (ilustrativos)

Guarda este CSV como `cesta_competidores.csv` (todos los nombres y precios son **datos ilustrativos de ejemplo**):

```csv
tienda,url,fecha_captura,precio_unitario,cupon_pct,envio_base,umbral_envio_gratis
Tu Tienda (ejemplo),https://tutienda.example/p/zapatilla-a,2026-12-15,59.00,0,4.95,60.00
Competidor A (ejemplo),https://competidor-a.example/p/zapatilla-a,2026-12-15,62.00,10,3.95,50.00
Competidor B (ejemplo),https://competidor-b.example/p/zapatilla-a,2026-12-15,54.90,0,6.50,80.00
```

## 2. Script de cálculo (`comparar_puesto_en_casa.py`)

```python
import csv
from decimal import Decimal as D, ROUND_HALF_UP


def redondear(valor: D) -> D:
    return valor.quantize(D("0.01"), ROUND_HALF_UP)


def total_en_casa(fila: dict, unidades: int) -> dict:
    precio = D(fila["precio_unitario"])
    cupon = D(fila["cupon_pct"])
    envio_base = D(fila["envio_base"])
    umbral = D(fila["umbral_envio_gratis"])

    subtotal = redondear(precio * unidades * (D("1") - cupon / D("100")))
    envio = D("0.00") if subtotal >= umbral else envio_base
    total = redondear(subtotal + envio)
    return {"subtotal": subtotal, "envio": envio, "total": total}


def main(ruta_csv: str = "cesta_competidores.csv") -> None:
    with open(ruta_csv, encoding="utf-8", newline="") as f:
        filas = list(csv.DictReader(f))

    for unidades in (1, 2):
        print(f"\n=== Escenario: {unidades} unidad(es) ===")
        resultados = []
        for fila in filas:
            calc = total_en_casa(fila, unidades)
            resultados.append((calc["total"], fila["tienda"], calc["subtotal"], calc["envio"], fila["fecha_captura"]))
        resultados.sort(key=lambda x: x[0])
        minimo = resultados[0][0]
        for total, tienda, sub, env, fecha in resultados:
            dif = redondear(total - minimo)
            print(f"{tienda:24s} | prod {sub:6.2f} € + envío {env:4.2f} € = {total:6.2f} € (+{dif:5.2f} €) | {fecha}")


if __name__ == "__main__":
    main()
```

### Resultado comprobado con los datos ilustrativos

- **1 unidad:**
  - `Competidor A (ejemplo)`: `55.80 €` + envío `0.00 €` (supera umbral de 50 €) = **`55.80 €`**
  - `Competidor B (ejemplo)`: `54.90 €` + envío `6.50 €` = **`61.40 €`** (`+5.60 €`)
  - `Tu Tienda (ejemplo)`: `59.00 €` + envío `4.95 €` = **`63.95 €`** (`+8.15 €`)
- **2 unidades:**
  - `Competidor B (ejemplo)`: `109.80 €` + envío `0.00 €` = **`109.80 €`**
  - `Competidor A (ejemplo)`: `111.60 €` + envío `0.00 €` = **`111.60 €`** (`+1.80 €`)
  - `Tu Tienda (ejemplo)`: `118.00 €` + envío `0.00 €` = **`118.00 €`** (`+8.20 €`)

Con 1 unidad, el competidor más caro en catálogo (`62,00 €`) resulta ser el más barato puesto en casa (`55,80 €`) por combinar cupón del 10 % y envío gratis desde 50 €.

## 3. Cómo automatizar esta comparativa con RivalScope

Si prefieres recibir el informe en PDF ya contrastado con **precios, ofertas, condiciones de envío, fuente y fecha de cada dato** sin recopilarlo a mano:

- **Demo gratuita:** 1 competidor (sin cuenta ni suscripción).
- **Informes completos en PDF:** desde **19 €** (pago único, sin suscripciones).

Pruébalo aquí: https://ghezamcapital.com/productos/rivalscope/?o=github

---
Contenido elaborado con ayuda de IA y revisado. Todos los precios de ejemplo son ilustrativos.
