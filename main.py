# main.py
# '두근두근 급식실' 스트림릿 앱
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 보이는 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 앱 제목 보여주기
st.title("두근두근 급식실")

# 3. 날짜와 안내 문구
st.subheader("12월 3일(목) 점심 메뉴")
st.write("마음에 드는 메뉴의 하트 버튼을 눌러 보세요!")

# 4. 메뉴 목록 (리스트: 여러 값을 한 번에 담는 상자)
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 5. 하트 수 저장하기
# session_state는 버튼을 눌러 화면이 새로고침되어도 값을 기억해 주는 저장 공간이야.
# 처음 실행할 때만 메뉴마다 하트 수를 0으로 만들어 둔다.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menus}


# 6. 버튼을 눌렀을 때 실행할 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 올린다.
    st.session_state["hearts"][menu_name] += 1


# 7. 메뉴를 한 줄씩 보여주기
for menu in menus:
    # 화면을 두 칸(왼쪽: 메뉴 이름, 오른쪽: 버튼)으로 나눈다.
    col1, col2 = st.columns([3, 2])

    # 왼쪽 칸: 메뉴 이름을 글자로 보여주기
    with col1:
        st.write(f"**{menu}**")

    # 오른쪽 칸: 하트 버튼 (버튼에 하트 수가 보이도록 글자를 만든다)
    with col2:
        count = st.session_state["hearts"][menu]
        st.button(
            f"❤️ {count}",
            key=f"heart_{menu}",      # 버튼마다 서로 다른 이름표(key)가 필요해
            on_click=add_heart,       # 버튼을 누르면 add_heart 함수 실행
            args=(menu,),             # 함수에 메뉴 이름을 전달
        )
