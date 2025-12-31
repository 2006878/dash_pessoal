import streamlit as st
from db import cursor, conn
from auth import hash_pwd
import pandas as pd

def admin_panel(tenant_id):
    with st.expander("⚙️ Administração"):

        # =====================
        # USUÁRIOS
        # =====================
        st.subheader("👤 Usuários")

        email = st.text_input("Novo usuário", key="adm_user_email")
        pwd = st.text_input("Senha", type="password", key="adm_user_pwd")
        role = st.selectbox("Perfil", ["user", "admin"], key="adm_user_role")

        if st.button("Criar usuário"):
            cursor.execute(
                "INSERT INTO users VALUES (NULL,?,?,?,?)",
                (tenant_id, email, hash_pwd(pwd), role)
            )
            conn.commit()
            st.success("Usuário criado")

        # =====================
        # CATEGORIAS
        # =====================
        st.divider()
        st.subheader("📦 Categorias")

        cat_nome = st.text_input("Nome da Categoria")
        cat_tipo = st.selectbox("Tipo", ["Fixa", "Variável"])

        if st.button("Adicionar Categoria"):
            cursor.execute(
                "INSERT INTO categorias VALUES (NULL,?,?,?)",
                (tenant_id, cat_nome, cat_tipo)
            )
            conn.commit()
            st.success("Categoria criada")

        categorias = pd.read_sql(
            "SELECT * FROM categorias WHERE tenant_id=?",
            conn, params=(tenant_id,)
        )

        # =====================
        # SUBCATEGORIAS
        # =====================
        st.divider()
        st.subheader("📂 Subcategorias")

        if not categorias.empty:
            cat_sel = st.selectbox(
                "Categoria",
                categorias["nome"],
                key="subcat_categoria"
            )

            cat_id = categorias[categorias.nome == cat_sel].iloc[0].categoria_id
            sub_nome = st.text_input("Nome da Subcategoria")

            if st.button("Adicionar Subcategoria"):
                cursor.execute(
                    "INSERT INTO subcategorias VALUES (NULL,?,?,?)",
                    (tenant_id, cat_id, sub_nome)
                )
                conn.commit()
                st.success("Subcategoria criada")

        # =====================
        # METAS
        # =====================
        st.divider()
        st.subheader("🎯 Metas por Categoria")

        if not categorias.empty:
            cat_meta = st.selectbox(
                "Categoria",
                categorias["nome"],
                key="meta_categoria"
            )
            pct = st.slider("Percentual Máximo", 0.0, 1.0, 0.3)

            cat_id = categorias[categorias.nome == cat_meta].iloc[0].categoria_id

            if st.button("Salvar Meta"):
                cursor.execute(
                    "INSERT INTO metas_categoria VALUES (NULL,?,?,?)",
                    (tenant_id, cat_id, pct)
                )
                conn.commit()
                st.success("Meta salva")
