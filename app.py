import streamlit as st
from auth import auth_screen
from admin import admin_panel
from dashboard import dashboard
from components import receita_form, despesa_form

if "auth" not in st.session_state:
    st.session_state.auth = None

if not st.session_state.auth:
    auth_screen()
    st.stop()

tenant_id = st.session_state.auth["tenant_id"]
role = st.session_state.auth["role"]

st.title(f"📊 {st.session_state.auth['tenant_name']}")

if role == "admin":
    admin_panel(tenant_id)

receita_form(tenant_id)
despesa_form(tenant_id)
dashboard(tenant_id)
