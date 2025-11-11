# Proyecto T2
## Resumenes de texto y analisis de sentimientos con Azure Cognitive Services

## Indice
- [Introducción](#introducción)
- [Librerias y Recursos](#librerias-y-recursos)
    - [Recursos](#recursos)
    - [Librerias](#librerias)
- [Funcionamiento y Capturas](#funcionamiento-y-capturas)
- [Resumen Final](#resumen-final)

## Introducción
Este es un proyecto que tiene como objetivo la carga de documentos .txt y .pdf y extraer palabras claves y la información mas importante para hacer un resumen de si mismo.
Luego dividiremos el resumen para hacer un analisis de sentimiento general y uno mas concreto para cada una de las linias del texto introducido.

## Librerias y Recursos
### Recursos

Para este proyecto he utilizado diferentes herramientas de la Api de Microsoft Azure, como los recursos de lenguaje de tipo TextAnalytics.

#### ¿Para que lo usamos?

##### Resumen automático (ExtractiveSummarization)

Reduce el texto a un resumen breve (máx. 150 palabras en tu app).
Te da las frases más representativas del documento.

##### Análisis de sentimientos (SentimentAnalysis)

Evalúa el sentimiento global del texto, además, con opinionMining: True, analiza cada frase por separado.
Devuelve puntuaciones de confianza para positivo, negativo y neutral.

##### Extracción de palabras clave (KeyPhraseExtraction)

Identifica las palabras o frases más importantes del documento.
Te ayuda a entender rápidamente los temas principales.

### Librerias

<u>Time</u>

¿Qué hace? 

Es una librería estándar de Python que permite trabajar con funciones relacionadas con el tiempo: pausas, fechas, cronómetros, etc.

¿Para qué la usamos? 

Usamos time.sleep(2) para esperar 2 segundos entre cada consulta al servicio de Azure mientras se completa el análisis. Esto evita hacer peticiones demasiado rápidas y permite que el "job" se procese correctamente.

<u>Requests</u>

¿Qué hace? 

Es una librería muy popular para hacer peticiones HTTP desde Python. Permite enviar datos, recibir respuestas, manejar cabeceras, etc.

¿Para qué la usamos?

Enviar el texto al servicio de Azure (requests.post), consultar el estado del análisis (requests.get) y recibir los resultados del resumen, sentimientos y palabras clave

<u>Streamlit</u>

¿Qué hace? 

Es el framework que convierte tu script Python en una aplicación web interactiva. Permite crear interfaces visuales con botones, formularios, gráficos, etc.

¿Para qué la usamos?

Muestra el título, formularios y resultados. Permite subir archivos .txt o .pdf, leer el contenido, el resumen, los sentimientos y las palabras clave, ademas de usar elementos visuales como st.spinner, st.metric, st.subheader, etc.

<u>PyPDF2</u>

¿Qué hace? 

Es una librería para leer y manipular archivos PDF. Puede extraer texto, dividir páginas, rotar, etc.

¿Para qué la usamos?

La utilizamos para leer el contenido de archivos .pdf que el usuario sube, extraer el texto de cada página (si el PDF tiene OCR aplicado)y convertir ese texto en una cadena que luego se analiza con Azure

## Funcionamiento y Capturas

![configPG](./capturas/configPG.png)

Aqui creamos una configuración basica para la pagina(mas que nada es para que quede bonito), como que este centrado y el nombre de la pestaña que se verá desde el navegador.

Tambien tenemos la url y la llave de la herramienta que usamos para llamar a la API, aunque no se puede ver la llave ni en endpoint ya que esta guardado con st.secret para evitar problemas con los usuarios.


![subirArchivo_150palabras](./capturas/subirArchivo_150palabras.png)

Esta parte del codigo se usa para subir archivos con el "st.fileuploader", tambien se comprueba que se ha subido un archivo y usamos una condición de que si no se ha subido ningun archivo el texto se queda vacio.

Si el archivo es de tipo texto plano (.txt), se lee su contenido, se decodifica en formato UTF-8 para convertirlo en una cadena de texto legibley el contenido se guarda en la variable "texto". 

En el caso que el archivo sea n PDF, se usa PyPDF2 para abrirlo, se recorre cada página del PDF, se intenta extraer el texto (si el PDF tiene OCR o texto embebido) y se concatena todo el texto en la variable "texto".

Por ultimo creamos la función(limitar_palabras) para limitar la cantidad de palabras que puede tener el resumen.

![textoVacio](./capturas/textoVacio.png)

Primero comprobamos que el texto introduzido no esta vacio, luego prepara la petición para que, a traves de "tasks", la API Azure Language pueda cumplir las tres tareas: Resumir el texto, analizar sus sentimientos y extraer palabras clave.

![timer](./capturas/timer.png)

Mostramos un indicador visual de que el sistema está trabajando mientras se ejecuta el bloque de código, depues envía el texto y las tareas definidas en "body" a la API mediante una petición "POST".

El código 202 significa que la API ha aceptado la petición, pero el análisis se ejecuta de forma asíncronay se obtiene una URL (job_url) para consultar el estado del trabajo.

Se consulta periódicamente el estado del trabajo (job_response["status"]), si el estado es "succeeded" (éxito) o "failed" (fallo), se rompe el bucle.
Si aún está en proceso, espera 2 segundos (time.sleep(2)) y vuelve a consultar.

![fotoEjs](./capturas/fotoEjs.png)

Una vez comprobado el estado de analisis, si es correcto muestra un mensaje por la interfaz y mostrará el resumen del documento, el sentimiento global del texto y por frases y por ultimo mostrará las palabras clave.

Si el analisis falla muestra un error con su respuesta correspondiente

## Resumen Final

Este ha sido mi proyecto final del tema 2 dirigido a la utilización  de APIs de AZure, espero que les haya gustado.
Cualquier duda aqui teneis mi correo y mi github.