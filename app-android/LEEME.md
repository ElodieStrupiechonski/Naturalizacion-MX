# App de Android · Naturalización MX

Esta carpeta convierte el repaso en una app de Android para Google Play. La app lleva **todo el contenido adentro** y funciona sin internet. La compilación se hace sola en GitHub, con la misma receta que Talleres del Ajolote: no hace falta instalar Android Studio.

- **Identificador (`appId`):** `com.delunaapps.naturalizacion`. **No se puede cambiar después de la primera subida a Play.** Si se prefiere otro, cambiarlo antes en `capacitor.config.json`.
- **Nombre bajo el ícono:** `Naturalización MX` (campo `appName`).
- **Orientación:** libre (vertical u horizontal), a diferencia del Ajolote, que va fijo en horizontal.

## Una sola vez: la llave de subida

Se puede **reutilizar la misma llave de subida del Ajolote** (`subida.jks`): Google Play permite usar una misma llave de subida para varias apps de la cuenta. Los secretos de GitHub no se copian de un repositorio a otro, así que hay que volver a crearlos en este repositorio con la copia guardada de `subida.jks`:

1. Convertir la llave a texto: `base64 -w0 subida.jks` (Linux / Raspberry Pi) o `base64 -i subida.jks` (macOS).
2. En GitHub: **Settings → Secrets and variables → Actions → New repository secret**, y crear estos cuatro:

   | Nombre | Valor |
   |---|---|
   | `ANDROID_KEYSTORE_BASE64` | el texto largo del paso 1 |
   | `ANDROID_KEYSTORE_PASSWORD` | la contraseña de la llave |
   | `ANDROID_KEY_ALIAS` | `ajolote` (el alias con que se creó) |
   | `ANDROID_KEY_PASSWORD` | la misma contraseña |

Si se prefiere una llave propia para esta app: `keytool -genkeypair -v -keystore subida-naturalizacion.jks -alias naturalizacion -keyalg RSA -keysize 4096 -validity 10000`, guardar dos copias fuera de GitHub y usar el alias `naturalizacion`. **Nunca subir el `.jks` al repositorio.**

## Cada versión nueva

1. Subir al repositorio los archivos cambiados. Si cambió `index.html`, cambiar también `VERSION` en `sw.js` (para la versión web).
2. **Actions → Android → Run workflow**, escribir el nombre de versión (por ejemplo `1.0.1`) y ejecutar. Tarda unos 10 a 15 minutos.
3. Bajar el comprimido **naturalizacion-mx-android**. Dentro hay:
   - `naturalizacion-mx.aab`: el que se sube a Google Play;
   - `naturalizacion-mx-prueba.apk`: para instalar directo en un teléfono y probar antes.
   Si el archivo se llama `naturalizacion-mx-SIN-FIRMAR.aab`, faltan los secretos de la llave: no sirve para Play.

El `versionCode` sube solo con cada ejecución, así que Play siempre acepta la siguiente.

## Qué hace la receta

1. Copia la página a una carpeta temporal y desactiva el service worker (la app ya lleva los archivos).
2. Instala Capacitor 8 y crea el proyecto Android.
3. Genera los íconos y la pantalla de arranque a partir de `app-android/assets/`.
4. Fija el número y nombre de versión y desactiva la copia de seguridad automática de Android.
5. Compila, firma el AAB con la llave de subida y lo deja como descarga.

## Si la receta falla

Abrir la ejecución fallida en la pestaña Actions, copiar el mensaje del paso en rojo y compartirlo.
