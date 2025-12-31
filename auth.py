import streamlit as st
import hashlib
from db import cursor, conn

def hash_pwd(pwd):
    return hashlib.sha256(pwd.encode()).hexdigest()

def login(email, pwd):
    q = """
    SELECT u.user_id, u.tenant_id, u.role, t.name, t.primary_color
    FROM users u
    JOIN tenants t ON t.tenant_id = u.tenant_id
    WHERE email=? AND password_hash=?
    """
    return cursor.execute(q, (email, hash_pwd(pwd))).fetchone()

def auth_screen():
    tab1, tab2 = st.tabs(["Login", "Criar Conta"])

    with tab1:
        email = st.text_input("Email", key="login_email")
        pwd = st.text_input("Senha", type="password", key="login_pwd")

        if st.button("Entrar", key="login_btn"):
            auth = login(email, pwd)
            if auth:
                st.session_state.auth = {
                    "user_id": auth[0],
                    "tenant_id": auth[1],
                    "role": auth[2],
                    "tenant_name": auth[3],
                    "color": auth[4],
                }
                st.rerun()
            else:
                st.error("Credenciais inválidas")

    with tab2:
        tenant = st.text_input("Nome da Conta", key="signup_tenant")
        email = st.text_input("Email Admin", key="signup_email")
        pwd = st.text_input("Senha", type="password", key="signup_pwd")
        color = st.color_picker("Cor Primária", "#1F4FD8", key="signup_color")

        if st.button("Criar Conta", key="signup_btn"):
            cursor.execute(
                "INSERT INTO tenants VALUES (NULL,?,?,date('now'))",
                (tenant, color)
            )
            tenant_id = cursor.lastrowid
            cursor.execute(
                "INSERT INTO users VALUES (NULL,?,?,?,?)",
                (tenant_id, email, hash_pwd(pwd), "admin")
            )
            conn.commit()
            st.success("Conta criada. Faça login.")
