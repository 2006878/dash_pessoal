import streamlit as st
import pandas as pd
from db import conn

def dashboard(tenant_id):
    df = pd.read_sql("""
        SELECT d.valor, d.mes_ano, c.nome AS categoria
        FROM despesas d
        JOIN categorias c ON c.categoria_id = d.categoria_id
        WHERE d.tenant_id=?
    """, conn, params=(tenant_id,))

    metas = pd.read_sql("""
        SELECT m.percentual_max, c.nome AS categoria
        FROM metas_categoria m
        JOIN categorias c ON c.categoria_id = m.categoria_id
        WHERE m.tenant_id=?
    """, conn, params=(tenant_id,))

    if df.empty:
        st.info("Nenhuma despesa cadastrada.")
        return

    mes = st.selectbox("Mês", sorted(df.mes_ano.unique()))
    df = df[df.mes_ano == mes]

    total = df.valor.sum()
    st.metric("Despesa Total", f"R$ {total:,.2f}")

    st.subheader("🚦 Metas por Categoria")
    for _, row in metas.iterrows():
        gasto = df[df.categoria == row.categoria].valor.sum()
        pct = gasto / total if total else 0
        st.progress(min(pct / row.percentual_max, 1.0),
                    text=f"{row.categoria}: {pct:.1%}")
