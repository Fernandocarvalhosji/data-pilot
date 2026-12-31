"""Exibo o painel e a conversa com os dados."""
import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv
from dados import salvar_limpo, ler_limpo
from metricas import filtrar, receita, pedidos, ticket_medio, receita_mensal
from chat import responder

load_dotenv()
st.set_page_config(page_title="Data Pilot", layout="wide")
st.title("Data Pilot")

@st.cache_data
def carregar():
    salvar_limpo()
    return ler_limpo()

dados = carregar()
menu = st.sidebar.radio("Menu", ["Painel", "Conversa"])
categoria = st.sidebar.selectbox("Categoria", ["Todas", *sorted(dados["categoria"].unique())])
# Uso o mesmo filtro nos dois menus para comparar os resultados.
selecionados = filtrar(dados, None if categoria == "Todas" else categoria)

if menu == "Painel":
    a, b, c = st.columns(3)
    a.metric("Receita", f"R$ {receita(selecionados):,.2f}")
    b.metric("Pedidos", pedidos(selecionados))
    c.metric("Ticket médio", f"R$ {ticket_medio(selecionados):,.2f}")
    mensal = pd.DataFrame(receita_mensal(selecionados))
    if not mensal.empty:
        st.plotly_chart(px.line(mensal, x="mes", y="receita", markers=True), use_container_width=True)
else:
    st.subheader("Conversa com os dados")
    if st.session_state.get("categoria_chat") != categoria:
        st.session_state["mensagens"] = []
        st.session_state["categoria_chat"] = categoria
    mensagens = st.session_state["mensagens"]
    for m in mensagens:
        with st.chat_message(m["role"]):
            st.write(m["content"])
    pergunta = st.chat_input("Qual foi a receita total?")
    if pergunta:
        with st.chat_message("user"):
            st.write(pergunta)
        try:
            resposta = responder(pergunta, selecionados, mensagens)
        except Exception:
            resposta = "Não consegui consultar o modelo. Confira a configuração e tente novamente."
        mensagens.extend([{"role": "user", "content": pergunta}, {"role": "assistant", "content": resposta}])
        with st.chat_message("assistant"):
            st.write(resposta)
