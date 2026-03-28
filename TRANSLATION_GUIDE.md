# Guía de Traducción y Soporte Multi-idioma (Translation Guide)

¡Gracias por tu interés en traducir la documentación de Polytoria a un nuevo idioma! 

Nuestro sitio utiliza el sistema **nativo de múltiples lenguajes de MkDocs Material** (configuración Alternate), lo que significa que no utilizamos un plugin externo de i18n, sino que construimos versiones separadas del sitio web para evitar conflictos técnicos.

A continuación están los pasos que **debes seguir estrictamente** para crear un sub-sitio de lenguaje nuevo.

---

## Paso 1: Clonar el contenido de la documentación
Crea un directorio completamente nuevo duplicando la carpeta principal en inglés (`docs/`).
El sufijo de tu carpeta debe seguir el estándar de dos o tres letras del [código del país (ISO 639-1)](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes).

Por ejemplo, si deseas añadir **Alemán** (`de`), copia el directorio mediante:
```bash
# Windows
Xcopy /E /I docs docs-de
# Linux / Mac
cp -r docs/ docs-de/
```
*Tip: Solo traduce los archivos Markdown (los `.md`) de tu carpeta `docs-de/`. Los enlaces de los scripts se procesan dinámicamente y no debes alterar nada global en `main.py`.*

## Paso 2: Crear el Archivo de Configuración Localizado
En la **raíz del repositorio** añade tu nuevo archivo YML para construir las directivas web. Ej. si es es alemán, deberá llamarse `mkdocs.de.yml`. 

Dentro de él declararás **sólo los elementos sobrescritos** utilizando la asombrosa utilidad `INHERIT`, la cual hereda toda la estructura nativa en inglés. Escribe el siguiente bloque (cambiando `[CÓDIGO_IDIOMA]` por el lenguaje en 2 caracteres y `[NOMBRE_DEL_SITIO_TRADUCIDO]`):

```yaml
INHERIT: mkdocs.yml

site_name: [NOMBRE_DEL_SITIO_TRADUCIDO]
site_url: https://docs.polytoria.com/[CÓDIGO_IDIOMA]/
docs_dir: docs-[CÓDIGO_IDIOMA]
site_dir: site/[CÓDIGO_IDIOMA]
theme:
  language: [CÓDIGO_IDIOMA]
```

## Paso 3: Agregar tu Idioma a la Barra Superior
Para que el resto del mundo y tú puedan usar el famoso selector de idiomas interconectado, debes volver al archivo maestro `mkdocs.yml` ubicado en la raíz, buscar el encabezado de `extra.alternate` e incluir tu entrada al final:

```yaml
extra:
  alternate:
    - name: English # Inglés original
      link: /
      lang: en
    - name: Español # Ejemplo
      link: /es/
      lang: es
    - name: Deutsch # ---> Tu aportación
      link: /de/
      lang: de
```

## Paso 4: Pruebas Locales (Redirecciones 404 CUIDADO)
Para revisar y subir tu trabajo, levanta un servidor de MkDocs apuntando localmente a TU configuración:

```bash
mkdocs serve -f mkdocs.[CÓDIGO_IDIOMA].yml
```

> [!WARNING]
> **COMPORTAMIENTO ESPERADO "ROTO" EN LOCAL**: Cuando testees el sitio mediante `mkdocs serve`, si en la barra de navegación haces click a otro idioma ajeno al tuyo, sufrirás un error **404**. **No entres en pánico**, esto ocurre porque tu consola de Python solo puede ejecutar de a 1 (un) sitio simultáneamente. Cuando tu contribución en Github sea aprobada, el host en vivo de las Github Pages construirá y anexará los links absolutos `/en` y `/tu-idioma` correctos.

## Paso 5: Traducir Etiquetas Globales (`main.py`)
Las etiquetas de aviso integradas (ej. `Not newable`, `Parameters`, descripciones por defecto) provienen directamente de macros en Python, por lo que tus archivos Markdown usan funciones para mostrarlas automáticamente.
Para traducir estos textos globalizados debes hacerlo directamente editando el archivo `main.py` de la raíz:
1. Al principio del archivo encontrarás un gran diccionario llamado `TRANSLATIONS`.
2. Busca la llave original en inglés (`"en": { ... }`) u otro lenguaje, y duplícala al final agregando como clave tú código de idioma (ej. `"de": { ... }`).
3. Traduce todos los valores literales teniendo cuidado con las sintaxis raras (`\n`, `%s` o plantillas parecidas; no debes romperlas).
