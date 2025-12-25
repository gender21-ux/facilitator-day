import streamlit as st

# 페이지 설정
st.set_page_config(page_title="퍼실리테이터 만남의 날", layout="wide")

# 감성 스타일
st.markdown("""
    <style>
    .polaroid { background-color: white; padding: 15px; box-shadow: 0 4px 8px 0 rgba(0,0,0,0.2); text-align: center; border-radius: 5px; }
    .main { background-color: #fdfaf5; }
    h1 { color: #5d5d5d; }
    </style>
    """, unsafe_allow_html=True)

st.title("🕯️ 퍼실리테이터 만남의 날")
st.subheader("2025년을 기억하고, 2026년을 그리는 우리들의 기록")

# 입력창
with st.expander("✨ 오늘의 기록 남기기", expanded=True):
    name = st.text_input("성함")
    memory_25 = st.text_area("2025년, 나에게 어떤 의미였나요?")
    wish_26 = st.text_input("2026년, 꼭 이루고 싶은 한 가지")
    if st.button("기록 저장하기"):
        st.success(f"{name}님의 기록이 담겼습니다!")

# 샘플 전시
st.divider()
st.header("📸 우리의 기록들")
cols = st.columns(3)
with cols[0]:
    st.markdown('<div class="polaroid">🖼️<br><b>참가자</b><br><p>"25년의 추억"</p><hr><p style="color:orange;">🚀 26년 목표</p></div>', unsafe_allow_html=True)