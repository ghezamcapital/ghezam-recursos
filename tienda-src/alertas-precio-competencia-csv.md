# Columnas para comparar tu precio con el de 3 rivales (CSV)

Antes de automatizar nada, define la tabla. Con estas columnas puedes comparar a mano o importar los datos después. La clave es separar el precio que ves en la web del descuento, y saber si ese precio ya lo incluye.

```csv
rival,url,fecha,precio_mostrado,incluye_oferta,tipo_descuento,valor_descuento,precio_final
Rival A,https://rival-a.example/p/123,2026-12-11,61.00,no,porcentaje,10,54.90
Rival B,https://rival-b.example/p/9,2026-12-11,57.50,si,porcentaje,5,57.50
Rival C,https://rival-c.example/p/77,2026-12-11,64.00,no,importe,4.50,59.50
```

## Qué es cada columna
- `rival`, `url`, `fecha`: obligatorias. Un cambio solo se puede comprobar si sabes de dónde y cuándo salió.
- `precio_mostrado`: el precio tal como aparece en la página, en euros y con punto decimal.
- `incluye_oferta`: `si` si el precio mostrado ya es el rebajado; `no` si es el precio sin rebajar.
- `tipo_descuento`: `porcentaje`, `importe` o `ninguno`.
- `valor_descuento`: el número del descuento (10 es un 10 %, 4.50 son 4,50 €). Vacío si es `ninguno`.
- `precio_final`: lo que paga el cliente por el producto (sin envío).

## Regla de `precio_final`
1. Si `incluye_oferta` = `si`: `precio_final = precio_mostrado`. No se descuenta otra vez.
2. Si `incluye_oferta` = `no` y `tipo_descuento` = `porcentaje`: `precio_final = precio_mostrado × (1 − valor_descuento / 100)`.
3. Si `incluye_oferta` = `no` y `tipo_descuento` = `importe`: `precio_final = precio_mostrado − valor_descuento`.
4. Si `tipo_descuento` = `ninguno`: `precio_final = precio_mostrado`.

Comprobado a mano con el ejemplo: A: 61,00 × 0,90 = 54,90. B: la oferta ya está incluida, se queda en 57,50. C: 64,00 − 4,50 = 59,50.

## Script para comprobarlo
Guarda el CSV como `precios.csv` y ejecuta este script de Python 3 (sin dependencias):

```python
import csv
from decimal import Decimal as D, ROUND_HALF_UP

def final(f):
    p = D(f["precio_mostrado"])
    if f["incluye_oferta"] == "si" or f["tipo_descuento"] == "ninguno":
        r = p
    elif f["tipo_descuento"] == "porcentaje":
        r = p * (1 - D(f["valor_descuento"]) / 100)
    elif f["tipo_descuento"] == "importe":
        r = p - D(f["valor_descuento"])
    else:
        raise ValueError("tipo_descuento desconocido: " + f["tipo_descuento"])
    return r.quantize(D("0.01"), ROUND_HALF_UP)

for f in csv.DictReader(open("precios.csv", encoding="utf8")):
    calc = final(f)
    ok = "OK" if calc == D(f["precio_final"]) else "REVISAR"
    print(f["rival"], calc, ok)
```

Con el ejemplo imprime `Rival A 54.90 OK`, `Rival B 57.50 OK` y `Rival C 59.50 OK`.

Los datos de ejemplo son inventados. RivalScope hace esta comparación para hasta cinco competidores y la entrega en PDF; el informe de muestra es gratuito: https://ghezamcapital.com/productos/rivalscope/?o=github

---
Contenido elaborado con ayuda de IA y revisado. Información general, no asesoramiento profesional.
