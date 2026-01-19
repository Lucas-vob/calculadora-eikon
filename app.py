import streamlit as st

st.set_page_config(page_title="Calculadora Eikon", page_icon="🎬")

st.title("🎬 Calculadora Eikon v1.0")
st.write("Sistema de Orçamento Automático - Uso Interno")

st.divider()

col1, col2 = st.columns(2)

with col1:
    cliente = st.text_input("Nome do Cliente")
    minutos = st.number_input("Duração (minutos)", min_value=1, step=1)

with col2:
    tipo = st.selectbox("Complexidade", 
        ["Corte Seco", "YouTube Padrão", "Cinematográfico"])
    resolucao_4k = st.toggle("É resolução 4K?")

if st.button("Gerar Orçamento", type="primary"):
    preco_por_minuto = 0
    if tipo == "Corte Seco":
        preco_por_minuto = 15
    elif tipo == "YouTube Padrão":
        preco_por_minuto = 35
    else:
        preco_por_minuto = 80
    
    fator = 1.3 if resolucao_4k else 1.0
    total = (minutos * preco_por_minuto) * fator
    
    msg_desconto = ""
    if minutos > 15:
        total = total * 0.90
        msg_desconto = "✅ Desconto de 10% aplicado (Vídeo Longo)"

    st.markdown("---")
    st.subheader(f"Orçamento para: {cliente}")
    st.metric(label="Valor Final", value=f"R$ {total:.2f}")
    if msg_desconto:
        st.success(msg_desconto)