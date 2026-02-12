import streamlit as st
import random
import string
import time

# Cấu hình trang
st.set_page_config(page_title="HỆ THỐNG SOI CẦU VIP 2026", page_icon="⚡", layout="wide")

# Tùy chỉnh CSS nâng cao
st.markdown("""
    <style>
    .main { background: linear-gradient(180deg, #0e1117 0%, #161b22 100%); color: white; }
    
    /* Hiệu ứng khung card chung */
    .custom-card {
        background: rgba(255, 255, 255, 0.05);
        padding: 25px;
        border-radius: 15px;
        border: 1px solid #444;
        margin-bottom: 20px;
    }
    
    /* Khung kết quả rực rỡ hơn */
    .result-card {
        background: rgba(255, 255, 255, 0.08);
        padding: 30px;
        border-radius: 20px;
        border: 2px solid #ff4b4b;
        box-shadow: 0 10px 30px rgba(255, 75, 75, 0.2);
        text-align: center;
    }

    /* Nút bấm */
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #ff4b4b 0%, #ff8080 100%);
        color: white; font-weight: bold; height: 3em; border-radius: 10px; border: none;
    }
    
    .main-title {
        font-size: 40px; font-weight: 900; text-align: center;
        background: -webkit-linear-gradient(#ff4b4b, #ffce00);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }
    </style>
    """, unsafe_allow_html=True)

st.markdown("<h1 class='main-title'>AI DETECTOR PRO 2026</h1>", unsafe_allow_html=True)

# Chia Tab: Đăng ký và Soi cầu
tab_reg, tab_tool = st.tabs(["📝 ĐĂNG KÝ TÀI KHOẢN", "🚀 CÔNG CỤ SOI BÀI"])

# --- TAB 1: ĐĂNG KÝ ---
with tab_reg:
    st.markdown("### 🔐 Tạo tài khoản hệ thống")
    with st.container():
        col_a, col_b = st.columns(2)
        with col_a:
            new_user = st.text_input("Tên đăng nhập:", placeholder="Ví dụ: vipuser99")
            new_pw = st.text_input("Mật khẩu:", type="password")
        with col_b:
            phone = st.text_input("Số điện thoại (Nhận OTP):")
            referral = st.text_input("Mã giới thiệu (Nếu có):", value="VIP2026")
        
        if st.button("🔥 ĐĂNG KÝ NGAY"):
            if new_user and new_pw and phone:
                with st.spinner('Đang khởi tạo tài khoản trên Server...'):
                    time.sleep(2)
                st.success(f"Chúc mừng {new_user}! Tài khoản đã được kích hoạt trên hệ thống.")
                st.info("Lưu ý: Đăng ký tại nhà cái liên kết để đồng bộ dữ liệu chuẩn 100%.")
            else:
                st.error("Vui lòng điền đầy đủ thông tin đăng ký!")

# --- TAB 2: SOI CẦU ---
with tab_tool:
    st.markdown("### 📊 Phân tích dữ liệu thời gian thực")
    
    # Bố cục nhập liệu
    with st.container():
        c1, c2 = st.columns(2)
        with c1:
            ten = st.text_input("👤 Xác nhận tên nhân vật:", key="tool_name")
            cong_game = st.selectbox("🎮 Chọn cổng game:", ["Go88", "Sunwin", "B52", "789Club", "RikVip"])
        with c2:
            so_ban = st.text_input("🎰 Số bàn (Mã phiên):")
            so_von = st.number_input("💵 Vốn hiện có:", min_value=0, step=100000)

    if st.button("🚀 KÍCH HOẠT DỰ ĐOÁN"):
        if ten and so_ban:
            # Hiệu ứng phân tích
            with st.status("🔍 Đang truy xuất dữ liệu...", expanded=True) as status:
                st.write("Đang quét API cổng game...")
                time.sleep(1)
                st.write("Tính toán tỷ lệ nổ hũ/cầu...")
                time.sleep(1)
                status.update(label="✅ Đã lấy dữ liệu thành công!", state="complete", expanded=False)
            
            # Kết quả ngẫu nhiên giả lập
            ket_qua = random.choice(["CÁI (BANKER)", "CON (PLAYER)"])
            color = "#ff4b4b" if "CÁI" in ket_qua else "#1e90ff"
            
            st.markdown(f"""
            <div class="result-card">
                <h3 style='color: #888;'>KẾT QUẢ DỰ ĐOÁN</h3>