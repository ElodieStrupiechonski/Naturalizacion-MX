# Ficha de Google Play · Naturalización MX

Borrador para revisar antes de capturarlo en Play Console. Todo en español (Latinoamérica / México).

## Crear app

- **Nombre de la app (máx. 30):** `Naturalización MX: Historia` (27 caracteres)
- **Idioma predeterminado:** español (Latinoamérica) o español (México)
- **App o juego:** App · **Gratuita** (no se puede cambiar a de pago después)
- **Paquete:** `com.delunaapps.naturalizacion` (lo toma Play del primer `.aab`)

## Textos de la ficha

**Descripción breve (máx. 80):**

> Repaso gratis y sin anuncios del examen de historia y cultura de México.

**Descripción completa (máx. 4000):**

> App independiente de estudio. No es una app oficial y no está afiliada a la Secretaría de Relaciones Exteriores (SRE) ni a ninguna dependencia del gobierno de México.
>
> Prepara el examen de historia y cultura de México que forma parte del trámite de la carta de naturalización: 10 preguntas de opción múltiple, se aprueba con 8 aciertos.
>
> Qué incluye:
> • 11 fichas de estudio con cronologías: Mesoamérica, Conquista y Virreinato, Independencia, siglo XIX, Porfiriato y Revolución, siglo XX y actualidad, civismo y gobierno, geografía y población, tradiciones y pueblos indígenas, gastronomía, y arte, letras y ciencia.
> • Más de 270 preguntas de práctica con explicación de cada respuesta.
> • Tarjetas de repaso espaciado (sistema Leitner).
> • Simulacro con 10 preguntas al azar y 10 minutos, calificado como el examen real.
> • Los 31 estados y sus capitales.
> • «Mis errores» para repasar lo que se falló.
> • 60 personajes agrupados para no confundirlos, línea del tiempo ilustrada y juego para ordenar eventos.
> • Glosario de palabras en náhuatl y maya con su significado, y trucos para recordar fechas y cifras.
> • Tarjetas, mapas y flechas del tiempo para imprimir (desde la versión web).
> • Mapas interactivos y juegos para ubicar estados y lugares.
> • Un dato del día y, si lo desea, un recordatorio diario con un dato.
> • Probabilidad estimada de aprobar, calculada con tu avance, y un plan de estudio de 6 semanas.
>
> Sin anuncios, sin cuentas, sin compras y sin recopilación de datos. Funciona sin internet; tu avance se guarda solo en tu teléfono.
>
> Las preguntas son de práctica, elaboradas a partir de los ejes de la bibliografía oficial de la SRE; no son las preguntas del examen. Consulta siempre los requisitos vigentes en el portal de trámites de la SRE.
>
> Hecha por de luna apps. Correcciones y sugerencias: deluna.dev.apps@gmail.com

## Recursos gráficos (en esta carpeta)

| Archivo | Uso en Play |
|---|---|
| `icono-play-512.png` | Ícono de la app (512 × 512) |
| `grafico-destacado-1024x500.png` | Gráfico de funciones (1024 × 500) |
| `captura-1-inicio.png` … `captura-8-glosario.png` (la 1 muestra el plan y la 5 los mapas) | Capturas de teléfono (1080 × 1920); Play admite hasta 8 |

Las capturas muestran la app real con avance de ejemplo.

## Configuración de la app (Contenido de la app)

- **Política de privacidad:** `https://elodiestrupiechonski.github.io/Naturalizacion-MX/privacidad.html` (activa GitHub Pages antes)
- **Anuncios:** No contiene anuncios.
- **Acceso a la app:** Toda la funcionalidad está disponible sin restricciones (sin inicio de sesión).
- **Público objetivo:** 18 años en adelante. No está dirigida a menores (el trámite es para personas adultas). Así no aplican los requisitos de Familias.
- **Seguridad de los datos:** «¿Tu app recopila o comparte alguno de los tipos de datos del usuario obligatorios?» → **No**. (El avance se guarda solo en el dispositivo y nunca sale de él; eso no cuenta como «recopilar» según la definición de Play.)
- **Clasificación de contenido (IARC):** categoría «Referencia, noticias o educación»; responder **No** a violencia, sexo, lenguaje, drogas, apuestas, interacción entre usuarios, compartir ubicación y compras. Las fichas mencionan guerras y hechos históricos solo como texto informativo, sin imágenes.
- **Apps gubernamentales:** si Play pregunta si la app es de una entidad gubernamental → **No**. El aviso «no es una app oficial» está al inicio de la descripción y dentro de la app, como pide la política de tergiversación.
- **Funciones financieras, salud, VPN, noticias:** No.
- **Notificaciones (versión 1.3):** la app pide permiso para mostrar un dato diario con notificaciones **locales** (programadas en el teléfono, sin servidor). No cambia la sección de seguridad de los datos: no se recopila nada.
- **Categoría:** Educación. **Etiquetas sugeridas:** Educación, Estudio, Referencia.
- **Correo de contacto:** deluna.dev.apps@gmail.com

## Lanzamiento

Las cuentas personales nuevas deben hacer una **prueba cerrada con al menos 12 testers durante 14 días** antes de pedir acceso a producción, y como fue con el Ajolote, esto aplica a cada app nueva. Se puede reutilizar la lista de testers de la prueba del Ajolote.

1. Subir el repositorio a GitHub y activar Pages.
2. Crear los secretos de la llave (ver `app-android/LEEME.md`) y ejecutar **Actions → Android** con versión `1.0.0`.
3. Probar el `.apk` de prueba en un teléfono.
4. En Play Console: **Crear app** → completar «Contenido de la app» con lo anterior → **Prueba cerrada** → subir `naturalizacion-mx.aab` → agregar testers.
5. Tras 14 días con 12 testers: solicitar acceso a producción.
