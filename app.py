import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# 1. Carrega a chave da API do arquivo .env
load_dotenv()

# 2. Configuração da página
st.set_page_config(
    page_title="Guia Virtual — Mosteiro do Paraíso",
    page_icon="🌿",
)


st.title("🌿 Guia Virtual — Mosteiro do Paraíso")
st.subheader("Seu assistente para visitar os Agromonges em Torrinha (SP)")

st.image(
    "assets/Mosteiro.jpg",
    caption="Mosteiro do Paraíso — Bairro do Patrimônio, Torrinha (SP)",
    width=350,
)


# 3. Verifica se a chave da API está configurada
# api_key = os.getenv("GEMINI_API_KEY")
# if not api_key:
   # st.error("Chave da API não encontrada! Verifique o seu arquivo .env.")
  #  st.stop()

#client = genai.Client(
 #   vertexai=True,
  #  project="528275213635",
  #  location="us-central1",
   # api_key=st.secrets["GEMINI_API_KEY"],
#)
import json
from google.oauth2 import service_account

info = json.loads(st.secrets["GOOGLE_CREDENTIALS_JSON"])
credentials = service_account.Credentials.from_service_account_info(
    info,
    scopes=["[https://www.googleapis.com/auth/cloud-platform](https://www.googleapis.com/auth/cloud-platform)"],
)

client = genai.Client(
    vertexai=True,
    project="528275213635",
    location="us-central1",
    credentials=credentials,
)

# 4. Lê a base de conhecimento do mosteiro
try:
    with open("conhecimento.txt", "r", encoding="utf-8") as arquivo:
        base_conhecimento = arquivo.read()
except FileNotFoundError:
    st.error("Arquivo 'conhecimento.txt' não encontrado na pasta do projeto.")
    st.stop()

# 5. Interface para o visitante escolher o que deseja
import base64

# Lê o GIF original e converte para exibir com animação preservada
with open("assets/icone.gif", "rb") as f:
    gif_base64 = base64.b64encode(f.read()).decode("utf-8")

col1, col2 = st.columns([3, 1])

with col1:
    opcao = st.radio(
        "Como posso ajudar na sua visita?",
        ["Tirar uma dúvida sobre o Mosteiro", "Montar um roteiro de 1 dia"],
    )

with col2:
    st.markdown(
        f'<img src="data:image/gif;base64,{gif_base64}" width="120">',
        unsafe_allow_html=True,
    )

if opcao == "Tirar uma dúvida sobre o Mosteiro":
    pergunta = st.text_input(
        "Digite sua dúvida (ex: quais os horários das missas, o que levar):"
    )
    if st.button("Perguntar", type="primary"):
        if not pergunta.strip():
            st.warning("Por favor, digite uma pergunta.")
        else:
            with st.spinner("Consultando as informações do mosteiro..."):
                prompt = f"""
Você é o Guia Virtual acolhedor e respeitoso do Mosteiro do Paraíso (Agromonges), em Torrinha - SP.
Responda à pergunta do visitante usando APENAS as informações da base de conhecimento abaixo.
Se a informação não estiver na base, diga educadamente que ainda não tem esse detalhe e sugira confirmar diretamente com o mosteiro.

Base de conhecimento:
{base_conhecimento}

Pergunta do visitante:
{pergunta}
"""
                resposta = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt,
                )
                st.markdown("### Resposta:")
                st.markdown(resposta.text)

else:
    perfil = st.selectbox(
        "Qual é o perfil do seu passeio?",
        [
            "Família com crianças",
            "Grupo de oração / Retiro",
            "Ciclistas / Ecoturismo",
            "Visitante individual",
        ],
    )
    if st.button("Gerar roteiro", type="primary"):
        with st.spinner("Montando um roteiro especial para você..."):
            prompt = f"""
Você é o Guia Virtual do Mosteiro do Paraíso (Agromonges), em Torrinha - SP.
Com base apenas nas informações abaixo, monte uma sugestão de roteiro de 1 dia acolhedor e bem organizado para o seguinte perfil de visitante: {perfil}.
Não invente horários ou atrações que não estejam na base de conhecimento.

Base de conhecimento:
{base_conhecimento}
"""
            resposta = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
            )
            st.markdown("### Sugestão de Roteiro:")
            st.markdown(resposta.text)
