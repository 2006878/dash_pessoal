import streamlit as st
import pandas as pd
from datetime import date
from db import cursor, conn


# ==========================
# FORMULÁRIO DE RECEITA
# ==========================
def receita_form(tenant_id):
    st.subheader("🧾 Receita")

    with st.form("form_receita"):
        d = st.date_input("Data", date.today(), key="rec_data")
        v = st.number_input("Valor", min_value=0.0, key="rec_valor")
        f = st.text_input("Fonte", key="rec_fonte")
        t = st.selectbox("Tipo", ["Fixa", "Variável"], key="rec_tipo")

        if st.form_submit_button("Salvar Receita"):
            cursor.execute(
                """
                INSERT INTO receitas 
                VALUES (NULL,?,?,?,?,?,?)
                """,
                (tenant_id, d, d.strftime("%Y-%m"), f, t, v)
            )
            conn.commit()
            st.success("Receita registrada com sucesso")


# ==========================
# FORMULÁRIO DE DESPESA
# ==========================
def despesa_form(tenant_id):
    st.subheader("💸 Despesa")

    categorias = pd.read_sql(
        "SELECT * FROM categorias WHERE tenant_id=?",
        conn,
        params=(tenant_id,)
    )

    if categorias.empty:
        st.warning("Cadastre categorias antes de lançar despesas.")
        return

    with st.form("form_despesa"):
        d = st.date_input("Data", date.today(), key="desp_data")
        v = st.number_input("Valor", min_value=0.0, key="desp_valor")

        cat_nome = st.selectbox(
            "Categoria",
            categorias["nome"],
            key="desp_categoria"
        )
        cat_id = categorias[categorias.nome == cat_nome].iloc[0].categoria_id

        subcats = pd.read_sql(
            "SELECT * FROM subcategorias WHERE categoria_id=?",
            conn,
            params=(cat_id,)
        )

        if not subcats.empty:
            sub_nome = st.selectbox(
                "Subcategoria",
                subcats["nome"],
                key="desp_subcategoria"
            )
            sub_id = subcats[subcats.nome == sub_nome].iloc[0].subcategoria_id
        else:
            sub_id = None

        if st.form_submit_button("Salvar Despesa"):
            cursor.execute(
                """
                INSERT INTO despesas 
                VALUES (NULL,?,?,?,?,?,?)
                """,
                (tenant_id, d, d.strftime("%Y-%m"), cat_id, sub_id, v)
            )
            conn.commit()
            st.success("Despesa registrada com sucesso")
