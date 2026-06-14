import sys
import os

os.environ["PYTHONIOENCODING"] = "utf-8"
os.environ["PYTHONUTF8"] = "1"

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="🌍 Planejador de Viagens IA", page_icon="✈️", layout="wide")

st.title("✈️ Planejador de Viagens com IA")
st.markdown("Sistema multiagente que cria roteiros personalizados usando inteligência artificial.")

with st.sidebar:
    st.header("⚙️ Configurações")
    api_key = st.text_input("Google API Key", value=os.getenv("GOOGLE_API_KEY", ""), type="password")
    tavily_key = st.text_input("Tavily API Key", value=os.getenv("TAVILY_API_KEY", ""), type="password")
    model = st.selectbox("Modelo", ["gemini/gemini-2.5-flash", "gemini/gemini-3.1-pro-preview", "gemini/gemini-2.5-pro"])

st.header("📋 Dados da Viagem")

col1, col2 = st.columns(2)
with col1:
    from_city = st.text_input("Cidade de origem", "São Paulo")
    date_from = st.text_input("Data de chegada", "23 de novembro de 2026")
with col2:
    destination_city = st.text_input("Cidade de destino", "Londres")
    date_to = st.text_input("Data de partida", "30 de novembro de 2026")

interests = st.text_input("Interesses", "arte, tecnologia, vinhos, arquitetura")

if st.button("🚀 Gerar Roteiro", type="primary", use_container_width=True):
    if not api_key or not tavily_key:
        st.error("Preencha as API Keys na barra lateral.")
    elif not from_city or not destination_city:
        st.error("Preencha origem e destino.")
    else:
        os.environ["GOOGLE_API_KEY"] = api_key
        os.environ["TAVILY_API_KEY"] = tavily_key

        with st.spinner("🤖 Agentes trabalhando no seu roteiro... Isso pode levar alguns minutos."):
            try:
                from src.crew import run_travel_crew

                result = run_travel_crew(
                    api_key=api_key,
                    model=model,
                    from_city=from_city,
                    destination_city=destination_city,
                    date_from=date_from,
                    date_to=date_to,
                    interests=interests,
                )

                st.success("✅ Roteiro gerado com sucesso!")
                st.markdown("---")
                st.markdown(result)

                st.download_button(
                    "📥 Baixar roteiro (.md)",
                    data=result,
                    file_name="roteiro_viagem.md",
                    mime="text/markdown",
                )
            except Exception as e:
                st.error(f"Erro ao gerar roteiro: {e}")
