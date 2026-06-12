import streamlit as st

# 앱 제목 설정
st.title("🌙 요일별 수면 패턴 체크 앱")
st.write("요일을 선택하고 수면 시간을 입력해 보세요.")

# 구분선
st.markdown("---")

# 1. 요일 선택 (사이드바 또는 메인 화면에 드롭다운 메뉴 생성)
days = ["월", "화", "수", "목", "금", "토", "일"]
selected_day = st.selectbox("요일을 선택하세요", days)

# 2. 수면시간 입력 (숫자 입력창 또는 슬라이더)
# min_value, max_value, 기본값(value)을 지정할 수 있습니다.
sleep = st.number_input(
    f"{selected_day}요일의 수면시간을 입력하세요 (시간 단위)", 
    min_value=0, 
    max_value=24, 
    value=7
)

# 3. 결과 확인 버튼
if st.button("결과 분석하기"):
    st.markdown("### 📊 분석 결과")
    
    # 결과 출력
    st.info(f"**{selected_day}요일**의 수면시간은 **{sleep}시간** 입니다.")
    
    # 4. 수면시간 충분 여부 판단 (7시간 기준)
    if sleep >= 7:
        st.success("✅ 수면시간 충분! 아주 잘 자고 계시네요.")
    else:
        st.warning("⚠️ 수면시간 부족! 조금 더 휴식이 필요합니다.")

# 5. 앱 종료 안내 (웹 앱이므로 0을 입력해 종료하는 대신 안내 문구로 대체)
st.caption("Tip: 스트림릿 앱은 웹 브라우저 탭을 닫으면 자동으로 종료됩니다.")