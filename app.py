
import streamlit as st
from database.init_db import init_db
from backend.auth import ensure_admin, login, logout
from frontend.dashboard import render_dashboard
from frontend.pos import render_pos
from frontend.tables import render_tables
from frontend.kitchen import render_kitchen
from frontend.menu_management import render_menu
from frontend.reports import render_reports
from frontend.customer import render_customer
from chatbot.assistant import render_chatbot

st.set_page_config(
    page_title="HOTPOT MENU",
    page_icon="🍲",
    layout="wide"
)

init_db()
ensure_admin()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] {
    font-family: 'Be Vietnam Pro', sans-serif;
}
.stApp {
    background: #F4EFE5;
}
section[data-testid="stSidebar"] {
    background: #292622;
}
section[data-testid="stSidebar"] * {
    color: #F4EFE5;
}
div[data-testid="stMetric"] {
    background: #fffaf1;
    border: 1px solid #e7ddcc;
    padding: 14px;
    border-radius: 14px;
}
.stButton>button {
    border-radius: 10px;
    font-weight: 600;
}
h1, h2, h3 {
    color: #762C28;
}
</style>
""", unsafe_allow_html=True)

if "user" not in st.session_state:
    st.session_state.user = None

# KHÁCH HÀNG: KHÔNG CẦN ĐĂNG NHẬP
if not st.session_state.user:

    with st.sidebar:
        st.markdown("# 火锅")
        st.markdown("## HOTPOT MENU")
        st.caption("ASIAN RESTAURANT")
        st.divider()

        with st.expander("🔐 Đăng nhập Admin"):
            with st.form("admin_login"):
                username = st.text_input("Tên đăng nhập")
                password = st.text_input(
                    "Mật khẩu",
                    type="password"
                )
                submitted = st.form_submit_button(
                    "Đăng nhập",
                    use_container_width=True
                )

                if submitted:
                    user = login(username.strip(), password)

                    if user:
                        st.session_state.user = user
                        st.rerun()
                    else:
                        st.error("Sai tên đăng nhập hoặc mật khẩu.")

    render_customer()
    st.stop()

# KHU VỰC QUẢN LÝ: BẮT BUỘC ĐĂNG NHẬP
user = st.session_state.user

with st.sidebar:
    st.markdown("# 火锅")
    st.markdown("## HOTPOT MENU")
    st.caption("ASIAN RESTAURANT SYSTEM")
    st.divider()

    st.write(f"Xin chào, **{user['full_name']}**")
    st.caption(f"Vai trò: {user['role']}")

    pages = [
        "Dashboard",
        "POS – Gọi món",
        "Quản lý bàn",
        "Màn hình bếp",
        "Quản lý menu",
        "Báo cáo",
        "AI Assistant"
    ]

    if user["role"] == "Staff":
        pages = [
            "POS – Gọi món",
            "Quản lý bàn",
            "Màn hình bếp",
            "AI Assistant"
        ]

    page = st.radio(
        "ĐIỀU HƯỚNG",
        pages,
        label_visibility="collapsed"
    )

    st.divider()

    if st.button("Đăng xuất", use_container_width=True):
        logout()
        st.rerun()

if page == "Dashboard":
    render_dashboard()
elif page == "POS – Gọi món":
    render_pos(user)
elif page == "Quản lý bàn":
    render_tables(user)
elif page == "Màn hình bếp":
    render_kitchen(user)
elif page == "Quản lý menu":
    render_menu(user)
elif page == "Báo cáo":
    render_reports(user)
elif page == "AI Assistant":
    render_chatbot()
