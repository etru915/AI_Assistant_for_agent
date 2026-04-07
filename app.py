
#  streamlit run C:\Users\socar\PycharmProjects\PythonProject\agent_AI_assistant\app.py
import streamlit as st

# 페이지 설정
st.set_page_config(
    page_title="쏘카 상담사용 AI Assistant",
    page_icon="🚗",
    layout="wide",
)

# ── 답변 템플릿 데이터 ──
TEMPLATES = {
    "단기": [
        "고객님, 단기 예약 취소는 이용 시작 1시간 전까지 무료 취소가 가능합니다.",
        "반납 시간 연장은 앱 내 [예약 상세 > 반납 시간 변경]에서 가능합니다.",
        "쿠폰 적용은 결제 전 쿠폰함에서 선택하시면 자동 할인됩니다.",
    ],
    "핸들": [
        "핸들 서비스 이용 가능 지역은 앱에서 확인하실 수 있습니다.",
        "핸들 기사 배정까지 평균 10~15분 소요됩니다.",
    ],
    "사고": [
        "사고 접수는 앱 내 [사고 접수] 메뉴 또는 고객센터 전화로 가능합니다.",
        "사고 발생 시 경찰 신고 후 사고 접수를 진행해 주세요.",
        "자기부담금 관련 안내는 보험 약관을 참고해 주시기 바랍니다.",
    ],
    "구독": [
        "구독 해지는 현재 구독 기간 종료 7일 전까지 가능합니다.",
        "구독 차량 변경은 월 1회 가능하며, 앱에서 신청하실 수 있습니다.",
    ],
}

# 세션 상태 초기화
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "안녕하세요 쏘카 상담사님 무엇을 도와드릴까요?"}
    ]
if "history" not in st.session_state:
    st.session_state.history = []
if "show_history" not in st.session_state:
    st.session_state.show_history = False
if "feedback" not in st.session_state:
    st.session_state.feedback = {}

# ── 사이드바 ──
with st.sidebar:
    st.header("상담 설정")

    st.subheader("상담 분류")
    category = st.selectbox(
        "상담 분류를 선택하세요",
        ["단기", "핸들", "사고", "구독"],
        label_visibility="collapsed",
    )

    st.subheader("상담 채널")
    channel = st.selectbox(
        "상담 채널을 선택하세요",
        ["콜", "챗", "게시판"],
        label_visibility="collapsed",
    )

    st.divider()

    # 자주 쓰는 답변 템플릿
    st.subheader("📝 자주 쓰는 답변 템플릿")
    templates = TEMPLATES.get(category, [])
    template_labels = [tpl[:25] + "..." if len(tpl) > 25 else tpl for tpl in templates]
    selected_tpl = st.selectbox(
        "템플릿을 선택하세요",
        options=range(len(templates)),
        format_func=lambda i: template_labels[i],
        label_visibility="collapsed",
        key=f"tpl_select_{category}",
    )
    if selected_tpl is not None:
        st.info(templates[selected_tpl])
        if st.button("💬 이 템플릿 사용하기", key=f"tpl_use_{category}", use_container_width=True):
            tpl = templates[selected_tpl]
            st.session_state.messages.append({"role": "user", "content": tpl})
            st.session_state.history.append(tpl)
            mock_reply = f"'{tpl}' 템플릿을 고객에게 전달했습니다."
            st.session_state.messages.append({"role": "assistant", "content": mock_reply})
            st.rerun()

    st.divider()

    # CS-백과사전 바로가기
    st.subheader("📖 CS-백과사전")
    st.link_button(
        "CS-백과사전 바로가기",
        url="https://socar.notion.site",  # 목업용 링크
        use_container_width=True,
    )

    st.divider()

    # 이전 질문 확인하기
    if st.button("📋 이전 질문 확인하기", use_container_width=True):
        if st.session_state.history:
            st.session_state.show_history = not st.session_state.show_history
        else:
            st.toast("이전 질문이 없습니다.")

    # 대화 초기화하기
    if st.button("🗑️ 대화 초기화하기", use_container_width=True):
        st.session_state.messages = [
            {"role": "assistant", "content": "안녕하세요 쏘카 상담사님 무엇을 도와드릴까요?"}
        ]
        st.session_state.history = []
        st.session_state.show_history = False
        st.session_state.feedback = {}
        st.rerun()

    # 이전 질문 목록 표시
    if st.session_state.show_history:
        st.subheader("이전 질문 목록")
        for i, q in enumerate(st.session_state.history, 1):
            st.markdown(f"**{i}.** {q}")

# ── 버튼 스타일 ──
st.markdown(
    """
    <style>
    /* 버튼 텍스트 줄바꿈 방지 */
    div[data-testid="stButton"] button {
        white-space: nowrap !important;
        padding: 0.25rem 0.5rem !important;
        font-size: 0.85rem !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── 메인 화면 ──
st.title("🚗 쏘카 상담사용 AI Assistant")
st.caption(f"상담 분류: **{category}** · 상담 채널: **{channel}**")

# 목업용 출처 데이터
MOCK_SOURCES = [
    "쏘카 이용약관 제12조",
    "CS 운영 매뉴얼 v3.2 – 환불 정책",
    "사고 처리 가이드라인 2024.01",
]

# 대화 메시지 표시
for idx, msg in enumerate(st.session_state.messages):
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

    # assistant 메시지에 복사 / 출처 / 피드백 표시
    if msg["role"] == "assistant":
        fb_key = f"fb_{idx}"
        fb_icon = ""
        if fb_key in st.session_state.feedback:
            fb_icon = " · 피드백: 👍" if st.session_state.feedback[fb_key] == "up" else " · 피드백: 👎"

        btn_cols = st.columns([3, 3, 3, 9])
        with btn_cols[0]:
            if st.button("📋 복사", key=f"copy_{idx}", use_container_width=True):
                st.toast("답변이 클립보드에 복사되었습니다!")
        with btn_cols[1]:
            if st.button("👍 좋아요", key=f"up_{idx}", use_container_width=True):
                st.session_state.feedback[fb_key] = "up"
                st.rerun()
        with btn_cols[2]:
            if st.button("👎 아쉬워요", key=f"down_{idx}", use_container_width=True):
                st.session_state.feedback[fb_key] = "down"
                st.rerun()
        with btn_cols[3]:
            if fb_icon:
                st.caption(fb_icon)

        with st.expander("📎 출처/근거 보기"):
            for src in MOCK_SOURCES:
                st.markdown(f"- {src}")

# 사용자 입력
if prompt := st.chat_input("메시지를 입력하세요"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.session_state.history.append(prompt)

    # 목업 응답
    mock_reply = (
        f"[목업 응답] '{prompt}'에 대한 답변을 준비 중입니다. "
        f"(상담 분류: {category}, 채널: {channel})"
    )
    st.session_state.messages.append({"role": "assistant", "content": mock_reply})
    st.rerun()
