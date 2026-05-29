import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
import streamlit as st

# 앱 제목 설정
st.title("🔢 스마트 구구단 앱")
st.write("원하는 단의 탭을 클릭해서 구구단을 확인해보세요!")

# 2단부터 9단까지의 탭 생성
tabs = st.tabs([f"{i}단" for i in range(2, 10)])

# 각 탭별로 구구단 출력
for idx, i in enumerate(range(2, 10)):
    with tabs[idx]:
        st.header(f"== {i}단 ==")
        for j in range(1, 10):
            # 문자열을 깔끔하고 크게 출력하기 위해 subheader 또는 text 사용
            st.write(f"### {i} × {j} = {i*j}")