# Cuadernillo de bolsillo

Todo el contenido de Naturalización MX para repasar leyendo, en 104 páginas de 4¼ × 5½ pulgadas (10.8 × 14 cm, un cuarto de hoja carta):
fichas, línea del tiempo, personajes, cifras clave, estados y capitales con mapa, 181 preguntas de práctica con respuestas, glosario y hojas de notas.
Portada y contraportada llevan un código QR a la versión interactiva: <https://elodiestrupiechonski.github.io/Naturalizacion-MX/>.

| Archivo | Para qué |
|---|---|
| `cuadernillo-bolsillo.pdf` | Leer en pantalla. Índice, marcadores, referencias «p. 00», respuestas y palabras del glosario se pueden tocar. |
| `cuadernillo-imprimir-carta.pdf` | Imprimir en hojas carta y armar dos cuadernillos grapados. |
| `cuadernillo-imprimir-a4.pdf` | Lo mismo en A4 (páginas al 97 %). |
| `cuadernillo.html` | Fuente del PDF, generada. |
| `generar.py` | Vuelve a generar todo a partir de los datos de la app. |

## Cómo imprimir y armar

El cuadernillo impreso se divide en dos tomos para que se pueda engrapar: **Tomo 1 · Estudio** (páginas 1–48, 12 hojas) y **Tomo 2 · Práctica** (páginas 49–104, 14 hojas). Cada hoja impresa trae **dos copias idénticas** (arriba y abajo): con un solo juego se obtienen dos ejemplares.

1. Imprima a **doble cara, volteando por el borde largo**, en **tamaño real (100 %)**, sin «ajustar a la página».
2. Corte cada hoja por la **línea punteada horizontal**. Separe las mitades de arriba y las de abajo: cada grupo es un ejemplar.
3. De cada tomo, apile las mitades **en orden** (la hoja 1 encima), con la cara que tiene la portada hacia arriba.
4. Doble el paquete por la mitad (las marcas cortas indican el doblez) y engrape dos veces en el lomo. Con 12 a 14 hojas conviene una engrapadora de brazo largo; si no tiene, cosa el lomo con hilo o use dos clips.

Cada media hoja lleva en el margen su tomo, número de hoja y lado, para no perder el orden.

## Volver a generar

Si cambian las preguntas o las fichas de la app, regenere el cuadernillo desde la raíz del repositorio:

```
pip install playwright pypdf opencv-python
playwright install chromium
python3 cuadernillo/generar.py
```

El script lee los datos directamente de `index.html` (objeto `window.NMX`), así que el cuadernillo y la app siempre coinciden. Los números de página se calculan en varias pasadas hasta que se estabilizan.
