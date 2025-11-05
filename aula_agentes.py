import os 
import streamlit as st
from crewai import Agent, Task, crew, LLM

# AGENTES PARA ESTUDOS 
st.header('Agente para estudo')
st.write('Informe o tema e gere material para estudar: ')

tema = st.text_input('Tema de estudo:', placeholder="Ex.: Algoritimo")
objetivo = st.text_input('Objetivo', placeholder='Ex: Entender conceitos')

executar = st.button('Gerar material')
api_key = "CHAVE DE API"

if executar:
    LLM = LLM(
        model="groq//llama-3.3-70b-versatile",
        api_key=api_key,
        temperature=0.3
        # Temperature: define o nivel da criatividade.
        # <= 0.3 mais deterministico
        # Entre 0.4 e 0.7 equilibrado para explicação.
        # maior que 0.7 mais criativo e menos previcivel. 
    )