import time
import requests
import streamlit as st
import PyPDF2

# 🎨 Configuración de la página
st.set_page_config(page_title="Análisis de Texto", page_icon="📖", layout="centered")

endpoint = st.secrets["endpoint"]
key = st.secrets["key"]

url = endpoint + "language/analyze-text/jobs?api-version=2023-04-01"
headers = {
    "Ocp-Apim-Subscription-Key": key, 
    "Content-Type": "application/json"
    }

st.title("📊 Ejercicio 3: Resumen + Sentimientos + Palabras Clave")

# Subir archivo .txt o .pdf
uploaded_file = st.file_uploader("📂 Carga un archivo (.txt o .pdf)", type=["txt", "pdf"])

texto = ""
if uploaded_file is not None:
    if uploaded_file.type == "text/plain":
        texto = uploaded_file.read().decode("utf-8")
    elif uploaded_file.type == "application/pdf":
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        for page in pdf_reader.pages:
            texto += page.extract_text() or ""

    st.text_area("📝 Contenido del archivo:", texto, height=200)

# Función para que los resumenes no tengan mas de 150 palabras
def limitar_palabras(texto, max_palabras=150):
    palabras = texto.split()
    if len(palabras) > max_palabras:
        return " ".join(palabras[:max_palabras]) + "..."
    return texto

if texto.strip():
    body = {
        "displayName": "Summarization, Sentiment and Key Phrases",
        "analysisInput": {
            "documents": [
                {"id": "1", "language": "es", "text": texto}
            ]
        },
        "tasks": [
            {
                "kind": "ExtractiveSummarization",
                "taskName": "Resumen",
                "parameters": {"sentenceCount": 2}
            },
            {
                "kind": "SentimentAnalysis",
                "taskName": "Sentimientos",
                "parameters": {"opinionMining": True}
            },
            {
                "kind": "KeyPhraseExtraction",
                "taskName": "PalabrasClave"
            }
        ]
    }

    with st.spinner("⏳ Procesando el texto..."):
        try:
            response = requests.post(url, headers=headers, json=body)
            response.raise_for_status()  # lanza excepción si status_code >= 400

            if response.status_code == 202:
                job_url = response.headers["operation-location"]
                while True:
                    job_response = requests.get(job_url, headers=headers).json()
                    if job_response["status"] in ["succeeded", "failed"]:
                        break
                    time.sleep(2)

                if job_response["status"] == "succeeded":
                    st.success("Análisis completado con éxito")

                    # Resumen del documento introducido
                    sentences = job_response["tasks"]["items"][0]["results"]["documents"][0]["sentences"]
                    st.subheader("Resumen:")
                    resumen_texto = " ".join([s['text'] for s in sentences])
                    st.write(limitar_palabras(resumen_texto))

                    # Sentimientos globales
                    sentiment_result = job_response["tasks"]["items"][1]["results"]["documents"][0]
                    st.subheader("Análisis de sentimientos (global):")
                    st.metric("Sentimiento general", sentiment_result["sentiment"])
                    st.write("Confianza:", sentiment_result["confidenceScores"])

                    # Sentimientos por frases
                    st.subheader("Análisis de sentimientos por frases (máx. 150 palabras cada una):")
                    for sentence in sentiment_result["sentences"]:
                        st.write(f"**Frase:** {limitar_palabras(sentence['text'])}")
                        st.write("➡️ Sentimiento:", sentence["sentiment"])
                        st.write("➡️ Confianza:", sentence["confidenceScores"])
                        st.write("---")

                    # Palabras clave
                    keyphrases_result = job_response["tasks"]["items"][2]["results"]["documents"][0]["keyPhrases"]
                    st.subheader("Palabras clave del texto:")
                    for kp in keyphrases_result:
                        st.write(f"- {kp}")
                else:
                    st.error("Error en el job: " + str(job_response))
        except requests.exceptions.RequestException as e:
            st.error(f"Error en la petición: {e}")
        except Exception as e:
            st.error(f"Error inesperado: {e}")
else:
    st.info("Cargar UNICAMENTE archivo .txt o .pdf con OCR para ejecutar el análisis.")