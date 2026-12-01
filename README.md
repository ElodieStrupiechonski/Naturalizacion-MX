# Historia y cultura de México: repaso para la naturalización

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24725721.svg)](https://doi.org/10.5281/zenodo.24725721)

Herramienta gratuita, sin anuncios y sin recopilación de datos para preparar el examen de historia y cultura de México que la Secretaría de Relaciones Exteriores (SRE) aplica en el trámite de la carta de naturalización (10 preguntas; se aprueba con 8 aciertos).

> **No es una herramienta oficial.** No está afiliada a la SRE ni a ninguna dependencia del gobierno de México. Las preguntas son de práctica, elaboradas a partir de los cuatro ejes de la bibliografía oficial de la SRE, y no son las del examen. Requisitos vigentes: <https://portales.sre.gob.mx/tramites-dgaj/naturalizacion/guia-de-estudios>.

**Usar en línea:** https://elodiestrupiechonski.github.io/Naturalizacion-MX/ (funciona también sin internet una vez abierta).

## Qué incluye

- **Inicio:** probabilidad estimada de aprobar, calculada con un modelo binomial a partir del avance real, dominio por módulo y plan de estudio de 6 semanas.
- **Fichas:** 11 módulos con cronología (Mesoamérica → actualidad; civismo; geografía; tradiciones; gastronomía; arte, letras y ciencia).
- **Práctica:** 272 preguntas con explicación; modo «puntos débiles».
- **Tarjetas:** repaso espaciado (sistema Leitner de 5 cajas). Desde la versión 1.3.1 se escribe la respuesta y se califica sola (tolera mayúsculas, acentos, faltas de ortografía y formas cortas como «Hidalgo»); queda la opción de autoevaluación.
- **Simulacro:** 10 preguntas al azar, 10 minutos, calificación 8/10 como en la SRE.
- **Capitales:** los 31 estados y sus capitales.
- **Mis errores:** repaso de lo fallado.
- **Personajes:** 60 fichas agrupadas (mujeres, autores de planes, presidentes, muralistas, premios Nobel, letras), con su pregunta de práctica.
- **Línea del tiempo:** 12 periodos ilustrados, de los olmecas a hoy, y el juego **Ordenar** eventos.
- **Cifras clave:** 24 números del examen con un truco para cada uno.
- **Glosario:** 53 términos (náhuatl, maya, historia, civismo) con pronunciación aproximada y etimología; aparecen también junto a las preguntas que los usan.
- **Trucos** mnemotécnicos después de cada error y enlaces «Para profundizar» por módulo.
- **Imprimir:** tarjetas recto-verso (8 por hoja, reverso en espejo) de preguntas, personajes, glosario o cifras; mapas y flechas del tiempo en hoja horizontal.
- **Perfiles y tablero** (versión 1.2): varios perfiles por dispositivo, cada uno con su avance; tablero con plan tipo Gantt ajustado a la fecha de la cita, actividad diaria y simulacros.
- **Mapas** (versión 1.2): estados y capitales (también en versión para practicar), relieve y aguas, Mesoamérica, Independencia, Revolución, pérdida del territorio (1836–1853) y tradiciones y sabores.
- **Flechas del tiempo** (versión 1.2): panorama y seis periodos, a escala.
- **Estilo** (versión 1.2): greca escalonada en tarjetas e impresos; ilustraciones en el estilo de cada época (códice, grabado, linóleo, muralismo).
- **Versión 1.3:** menú en cuatro secciones (Mi avance, Estudiar, Practicar, Imprimir), con barra inferior en el teléfono; botón del perfil activo siempre visible; mapas interactivos (tocar un estado o un lugar, juegos «encuentra el estado» y «¿dónde fue?»); dato del día al abrir y meta diaria de 20 respuestas con racha; recordatorio diario opcional con un dato en la app de Android (notificaciones locales, sin servidor); tarjetas impresas con trama gris para que las respuestas no se lean a trasluz; mapas y flechas del tiempo con letra más grande.

El avance se guarda solo en el navegador o el teléfono (almacenamiento local). Ver [privacidad](privacidad.html).

## Cuadernillo de bolsillo

En la carpeta [`cuadernillo/`](cuadernillo/) hay un cuadernillo de 104 páginas (10.8 × 14 cm) con todo el contenido para repasar leyendo: [PDF para pantalla](https://elodiestrupiechonski.github.io/Naturalizacion-MX/cuadernillo/cuadernillo-bolsillo.pdf), con índice, referencias cruzadas y glosario enlazados, y versiones para imprimir y engrapar en [carta](https://elodiestrupiechonski.github.io/Naturalizacion-MX/cuadernillo/cuadernillo-imprimir-carta.pdf) y [A4](https://elodiestrupiechonski.github.io/Naturalizacion-MX/cuadernillo/cuadernillo-imprimir-a4.pdf). Lleva un código QR a la versión interactiva. Instrucciones en [`cuadernillo/LEEME.md`](cuadernillo/LEEME.md).

## Modelo de probabilidad

Si $p$ es el dominio medio estimado sobre el banco de preguntas y el examen extrae 10 preguntas, $X\sim\mathcal{B}(10,p)$ y

$$P(\text{aprobar})=P(X\ge 8)=\sum_{k=8}^{10}\binom{10}{k}p^k(1-p)^{10-k}.$$

Para cada pregunta se usa la media posterior de una Beta: $(c+2p_0)/(n+2)$, con $c$ aciertos en $n$ intentos, limitada a 0.5 si la última respuesta fue errónea. Una pregunta no vista vale $p_0$, la tasa de aciertos **al primer intento** estimada con un prior débil centrado en el azar: $p_0=(c_1+0.25\cdot 4)/(n_1+4)$, donde $c_1$ de $n_1$ son los aciertos al ver cada pregunta por primera vez. Así, al empezar $p_0=0.25$ (azar con 4 opciones) y se ajusta con el desempeño real.

## Estructura

| Ruta | Contenido |
|---|---|
| `index.html` | toda la app (HTML, CSS y JS en un solo archivo) |
| `privacidad.html` | política de privacidad (URL para Google Play) |
| `manifest.webmanifest`, `sw.js`, `icons/` | instalación como app web y uso sin internet |
| `app-android/` | envoltorio Capacitor para Google Play; ver `app-android/LEEME.md` |
| `.github/workflows/android.yml` | compila y firma el `.aab` en GitHub Actions |
| `ficha-play/` | textos, capturas e imágenes para la ficha de Google Play |
| `CITATION.cff` | cómo citar la obra (GitHub muestra el botón «Cite this repository») |
| `.zenodo.json` | metadatos para el depósito en Zenodo |
| `DECLARACION-IA.md` | declaración de uso de inteligencia artificial |

## Publicar en GitHub Pages

**Settings → Pages → Source: Deploy from a branch → `main` / `(root)`**.

## Cómo citar

> Strupiechonski, E. (2026). *Historia y cultura de México: repaso para la naturalización (Naturalización MX)* [Software]. Zenodo. https://doi.org/10.5281/zenodo.24725721

Este es el DOI de concepto: cita la obra en general y siempre lleva a la versión más reciente. Para citar una versión concreta:

| Versión | DOI |
|---|---|
| 1.3.0 | [10.5281/zenodo.24727198](https://doi.org/10.5281/zenodo.24727198) |
| 1.2.0 | [10.5281/zenodo.24726485](https://doi.org/10.5281/zenodo.24726485) |
| 1.1.0 | [10.5281/zenodo.24725722](https://doi.org/10.5281/zenodo.24725722) |

## Zenodo (DOI)

Una sola vez:

1. Entrar a <https://zenodo.org> con la cuenta de GitHub (**Log in → GitHub**).
2. En Zenodo: menú de la cuenta → **GitHub** → activar el interruptor de `ElodieStrupiechonski/Naturalizacion-MX`.

Cada versión:

3. En GitHub: **Releases → Draft a new release**, etiqueta `v1.1.0`, título «Versión 1.1.0», y publicar. Zenodo archiva esa versión y le asigna un DOI en unos minutos. Los metadatos salen de `.zenodo.json`.
4. El distintivo y la cita usan el DOI de concepto, que no cambia. Solo hay que agregar el DOI de la nueva versión a la tabla de «Cómo citar» y a `identifiers` en `CITATION.cff`, y actualizar `version` y `date-released`.

## Uso de inteligencia artificial

El código, las preguntas y los textos se elaboraron con asistencia de un modelo de lenguaje (Claude, de Anthropic), bajo la dirección, revisión y responsabilidad de la autora. La app no usa IA mientras funciona. Detalles en [DECLARACION-IA.md](DECLARACION-IA.md).

## Datos de terceros

Los límites de los mapas provienen de [Natural Earth](https://www.naturalearthdata.com/) (dominio público), simplificados. Los límites históricos del mapa de territorio son aproximados.

## Autoría y licencia

© 2026 Elodie Strupiechonski · de luna apps · Contacto: deluna.dev.apps@gmail.com
Licencia [CC BY-NC-SA 4.0](LICENSE.md). Correcciones y sugerencias de preguntas: abrir un *issue* o escribir al correo.
