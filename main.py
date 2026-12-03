# main.py
# '두근두근 급식실' 스트림릿 앱 (메뉴 그림 + 떨어지는 별 배경 + 하트 순위 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import random  # 별의 위치, 크기, 속도를 무작위로 정하기 위한 도구

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 보이는 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")


# 2. 떨어지는 별 배경 만들기
def show_falling_stars(star_count=30):
    # 별 색깔 6가지: 보라, 빨강, 파랑, 초록, 노랑, 핑크
    colors = ["#9b59b6", "#e74c3c", "#3498db", "#2ecc71", "#f1c40f", "#ff69b4"]

    # 고정된 씨앗(seed)을 쓰면 버튼을 눌러 화면이 새로고침되어도
    # 별의 위치가 똑같이 유지되어 애니메이션이 끊기지 않는다.
    rng = random.Random(42)

    stars_html = ""
    for _ in range(star_count):
        left = rng.randint(0, 100)            # 가로 위치(0~100%)
        size = rng.randint(14, 32)            # 별 크기(px)
        duration = rng.uniform(6, 14)         # 떨어지는 데 걸리는 시간(초)
        delay = rng.uniform(-14, 0)           # 음수 지연: 처음부터 여러 별이 이미 떨어지는 중
        color = rng.choice(colors)            # 색깔 하나 고르기

        # 별 하나(★)를 HTML 조각으로 만들어 이어 붙인다.
        stars_html += (
            f'<div class="star" style="left:{left}%; font-size:{size}px; '
            f'color:{color}; animation-duration:{duration:.1f}s; '
            f'animation-delay:{delay:.1f}s;">★</div>'
        )

    # CSS(꾸미기 규칙)와 별 HTML을 함께 화면에 넣는다.
    # 줄 앞에 공백을 넣으면 코드 블록으로 오해할 수 있어서 왼쪽에 붙여 쓴다.
    css = """
<style>
/* 별 하나하나의 기본 모양 */
.star {
    position: fixed;          /* 화면에 고정 */
    top: -50px;               /* 화면 위쪽 바깥에서 시작 */
    z-index: 0;               /* 내용보다 뒤쪽에 두기 */
    pointer-events: none;     /* 별 때문에 버튼 클릭이 막히지 않게 하기 */
    text-shadow: 0 0 4px rgba(0, 0, 0, 0.25);  /* 노란 별이 잘 보이도록 그림자 */
    animation-name: fall;
    animation-timing-function: linear;
    animation-iteration-count: infinite;       /* 계속 반복 */
}

/* 위에서 아래로 떨어지면서 빙글빙글 도는 동작 */
@keyframes fall {
    0%   { transform: translateY(0) rotate(0deg); opacity: 1; }
    100% { transform: translateY(115vh) rotate(360deg); opacity: 0.8; }
}

/* 앱의 실제 내용(제목, 그림, 버튼)은 별보다 앞에 보이게 하기 */
.block-container {
    position: relative;
    z-index: 1;
}
</style>
"""
    st.markdown(css + stars_html, unsafe_allow_html=True)


# 별 배경 보여주기
show_falling_stars()

# 3. 앱 제목 보여주기
st.title("두근두근 급식실")

# 4. 날짜와 안내 문구
st.subheader("12월 3일(목) 점심 메뉴")
st.write("마음에 드는 메뉴의 하트 버튼을 눌러 보세요!")

# 5. 메뉴 목록
# 딕셔너리: '이름표(키): 값' 짝으로 저장하는 상자
# 여기서는 '메뉴 이름: 그림 주소' 짝으로 저장한다.
menus = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 6. 하트 수 저장하기
# session_state는 버튼을 눌러 화면이 새로고침되어도 값을 기억해 주는 저장 공간이야.
# 처음 실행할 때만 메뉴마다 하트 수를 0으로 만들어 둔다.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menus}


# 7. 버튼을 눌렀을 때 실행할 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 올린다.
    st.session_state["hearts"][menu_name] += 1


# 8. 메뉴를 한 줄씩 보여주기
# menus.items()는 (메뉴 이름, 그림 주소)를 하나씩 꺼내 준다.
for menu, image_url in menus.items():
    # 화면을 세 칸으로 나눈다. (왼쪽: 그림, 가운데: 메뉴 이름, 오른쪽: 버튼)
    col_img, col_name, col_btn = st.columns([2, 3, 2], vertical_alignment="center")

    # 왼쪽 칸: 메뉴 그림 보여주기
    with col_img:
        st.image(image_url, use_container_width=True)

    # 가운데 칸: 메뉴 이름을 글자로 보여주기
    with col_name:
        st.write(f"**{menu}**")

    # 오른쪽 칸: 하트 버튼 (버튼에 하트 수가 보이도록 글자를 만든다)
    with col_btn:
        count = st.session_state["hearts"][menu]
        st.button(
            f"❤️ {count}",
            key=f"heart_{menu}",      # 버튼마다 서로 다른 이름표(key)가 필요해
            on_click=add_heart,       # 버튼을 누르면 add_heart 함수 실행
            args=(menu,),             # 함수에 메뉴 이름을 전달
        )


# 9. 하트 순위 보여주기
st.divider()  # 구분선
st.subheader("🏆 하트 순위")

# sorted(): 목록을 정렬해 주는 함수
# - st.session_state["hearts"].items(): (메뉴 이름, 하트 수) 짝을 하나씩 꺼낸다.
# - key=lambda item: item[1]: 짝의 두 번째 값(하트 수)을 기준으로 정렬한다.
# - reverse=True: 큰 숫자부터(내림차순) 정렬한다.
ranking = sorted(
    st.session_state["hearts"].items(),
    key=lambda item: item[1],
    reverse=True,
)

# 순위 매기기 (하트 수가 같으면 같은 순위)
medals = {1: "🥇", 2: "🥈", 3: "🥉"}   # 1~3등에 붙일 메달
current_rank = 0       # 지금 표시할 순위
previous_count = None  # 바로 앞 메뉴의 하트 수

for index, (menu, count) in enumerate(ranking, start=1):
    # enumerate: 번호(1, 2, 3...)와 값을 함께 꺼내 준다.
    # 앞 메뉴와 하트 수가 다르면 현재 번호(index)가 새 순위가 된다.
    if count != previous_count:
        current_rank = index
    previous_count = count

    # 1~3등은 메달, 나머지는 "4위"처럼 글자로 표시
    # 하트가 하나도 없는 상태(0개)에서는 메달을 주지 않는다.
    if count > 0 and current_rank in medals:
        rank_label = medals[current_rank]
    else:
        rank_label = f"{current_rank}위"

    st.write(f"{rank_label} **{menu}** - ❤️ {count}개")
