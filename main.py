import streamlit as st

# 페이지 기본 설정
st.set_page_config(page_title="나와 찰떡인 포켓몬은?", page_icon="🐾", layout="centered")

# CSS로 귀여운 폰트 및 스타일 적용
st.markdown("""
    <style>
    .main-title { font-size: 40px; color: #ff4b4b; text-align: center; font-weight: bold; }
    .sub-title { font-size: 20px; color: #4f8bf9; text-align: center; margin-bottom: 30px; }
    .result-box { background-color: #f0f2f6; padding: 20px; border-radius: 15px; margin-top: 20px; text-align: center; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🐾 나의 MBTI 포켓몬은?! 🐾</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">20개의 질문에 답하고 나와 찰떡인 포켓몬을 찾아보세요! ⚡</div>', unsafe_allow_html=True)

# 20개의 MBTI 질문 리스트 (E/I, S/N, T/F, J/P)
questions = [
    # E vs I
    {"q": "1. 금요일 저녁, 일주일을 마무리하는 나의 선택은?", "A": "친구들과 신나는 불금 파티! 🎉", "A_type": "E", "B": "따뜻한 이불 속에서 넷플릭스 힐링 🛌", "B_type": "I"},
    {"q": "2. 처음 나가는 동아리 모임, 나의 행동은?", "A": "먼저 다가가서 말을 걸고 분위기를 띄운다 🙋‍♂️", "A_type": "E", "B": "조용히 앉아 누군가 말을 걸어주길 기다린다 ☕", "B_type": "I"},
    {"q": "3. 스트레스가 극에 달했을 때 푸는 방법은?", "A": "밖으로 나가 사람들과 수다를 떤다 🗣️", "A_type": "E", "B": "혼자만의 시간을 가지며 생각을 정리한다 🎧", "B_type": "I"},
    {"q": "4. 엘리베이터에서 이웃을 마주쳤을 때 나는?", "A": "날씨 이야기 등 가볍게 스몰토크를 한다 ☀️", "A_type": "E", "B": "가볍게 목례만 하고 조용히 층수만 본다 🤫", "B_type": "I"},
    {"q": "5. 머릿속에 아이디어가 떠올랐을 때 나는?", "A": "일단 말하면서 생각을 구체화한다 💬", "A_type": "E", "B": "머릿속으로 완벽히 정리한 후 말한다 🧠", "B_type": "I"},
    
    # S vs N
    {"q": "6. '사과'를 떠올리면 가장 먼저 생각나는 것은?", "A": "빨갛다, 달콤하다, 아삭하다 🍎", "A_type": "S", "B": "백설공주, 뉴턴, 아이폰 📱", "B_type": "N"},
    {"q": "7. 멍 때릴 때 나의 머릿속은?", "A": "진짜 말 그대로 '아무 생각 없음' 😐", "A_type": "S", "B": "'만약 좀비가 나타난다면?' 꼬리에 꼬리를 무는 상상 🧟", "B_type": "N"},
    {"q": "8. 요리를 할 때 나의 스타일은?", "A": "레시피에 적힌 정량(스푼, ml)을 정확히 지킨다 🥄", "A_type": "S", "B": "내 느낌과 감을 믿고 눈대중으로 넣는다 ✨", "B_type": "N"},
    {"q": "9. 노래를 들을 때 내가 더 끌리는 것은?", "A": "신나는 비트와 멜로디 🎶", "A_type": "S", "B": "가사의 의미와 숨겨진 스토리 📜", "B_type": "N"},
    {"q": "10. 물건을 조립할 때 나는?", "A": "설명서를 처음부터 꼼꼼히 읽고 순서대로 한다 📖", "A_type": "S", "B": "대충 그림만 보고 직관적으로 조립을 시작한다 🛠️", "B_type": "N"},
    
    # T vs F
    {"q": "11. 친구가 '나 우울해서 앞머리 잘랐어'라고 한다면?", "A": "오 진짜? 앞머리 어떻게 잘랐어? 사진 좀! 📸", "A_type": "T", "B": "헉 왜 우울해 ㅠㅠ 무슨 일 있었어? 🥺", "B_type": "F"},
    {"q": "12. 고민 상담을 하는 친구에게 해주는 위로는?", "A": "문제를 해결할 수 있는 현실적인 조언과 방법 💡", "A_type": "T", "B": "친구의 마음에 온전히 공감해주는 따뜻한 위로 ❤️", "B_type": "F"},
    {"q": "13. 팀원이 실수를 했을 때 나의 첫 반응은?", "A": "어디서 잘못됐는지 원인을 분석한다 🔍", "A_type": "T", "B": "팀원이 많이 당황했겠다 싶어 먼저 다독여준다 🤝", "B_type": "F"},
    {"q": "14. 의사결정을 할 때 더 중요하게 생각하는 것은?", "A": "논리와 객관적인 팩트 📊", "A_type": "T", "B": "관련된 사람들의 감정과 조화 🕊️", "B_type": "F"},
    {"q": "15. 내가 더 기분 좋은 칭찬은?", "A": "'너의 기획안은 정말 논리적이고 완벽해!' 👍", "A_type": "T", "B": "'너랑 같이 일하면 너무 행복하고 든든해!' 🥰", "B_type": "F"},
    
    # J vs P
    {"q": "16. 여행을 떠날 때 나의 계획 스타일은?", "A": "시간별, 동선별 플랜 A부터 C까지 완벽하게! 📝", "A_type": "J", "B": "일단 출발! 발길 닿는 곳이 곧 나의 목적지 🚀", "B_type": "P"},
    {"q": "17. 시험이나 과제를 할 때 나는?", "A": "미리미리 스케줄을 짜서 여유롭게 끝낸다 📅", "A_type": "J", "B": "마감일 직전, 아드레날린과 함께 폭발적인 벼락치기 ⚡", "B_type": "P"},
    {"q": "18. 내 방 혹은 책상의 상태는?", "A": "물건마다 각자의 자리가 깔끔하게 정해져 있다 🗂️", "A_type": "J", "B": "조금 어지럽지만 내 나름의 규칙으로 다 찾을 수 있다 🌪️", "B_type": "P"},
    {"q": "19. 갑자기 주말 약속이 취소되었다면?", "A": "아... 내 완벽한 계획이 틀어졌어! (스트레스) 🤦", "A_type": "J", "B": "오히려 좋아! 집에서 뒹굴거려야지 (행복) 🥳", "B_type": "P"},
    {"q": "20. 스마트폰 앱의 '빨간 숫자(알림)' 표시는?", "A": "거슬려서 바로바로 다 확인하고 지운다 🔴", "A_type": "J", "B": "999+개가 쌓여 있어도 전혀 신경 쓰지 않는다 📱", "B_type": "P"},
]

# 포켓몬 데이터베이스 (16가지 MBTI 매칭 및 짝꿍 추가)
pokemon_db = {
    "INTJ": {"name": "뮤츠", "emoji": "🧠", "desc": "냉철한 분석가! 전략적이고 지능적인 당신은 뮤츠를 닮았어요.", "partner": "ENFP (피카츄 ⚡)"},
    "INTP": {"name": "야돈", "emoji": "🐢", "desc": "느긋해 보이지만 천재적인 두뇌! 엉뚱한 매력의 야돈!", "partner": "ENTJ (리자몽 🔥)"},
    "ENTJ": {"name": "리자몽", "emoji": "🔥", "desc": "불타는 열정의 리더십! 당당하고 강력한 리자몽!", "partner": "INTP (야돈 🐢)"},
    "ENTP": {"name": "팬텀", "emoji": "👻", "desc": "장난기 가득, 번뜩이는 아이디어의 소유자 팬텀!", "partner": "INFJ (라프라스 🌊)"},
    "INFJ": {"name": "라프라스", "emoji": "🌊", "desc": "평화를 사랑하는 통찰력의 소유자! 다정하고 신비로운 라프라스.", "partner": "ENTP (팬텀 👻)"},
    "INFP": {"name": "뮤", "emoji": "✨", "desc": "자유롭고 호기심 많은 몽상가! 무한한 가능성을 가진 뮤!", "partner": "ENFJ (망나뇽 🐉)"},
    "ENFJ": {"name": "망나뇽", "emoji": "🐉", "desc": "마음씨 따뜻한 인싸! 모두를 품어주는 든든한 망나뇽!", "partner": "INFP (뮤 ✨)"},
    "ENFP": {"name": "피카츄", "emoji": "⚡", "desc": "에너지 뿜뿜! 어딜 가나 사랑받는 분위기 메이커 피카츄!", "partner": "INTJ (뮤츠 🧠)"},
    "ISTJ": {"name": "꼬부기", "emoji": "🐢", "desc": "책임감 강하고 성실해! 원칙을 잘 지키는 듬직한 꼬부기.", "partner": "ESFP (루디파 💃)"},
    "ISFJ": {"name": "럭키", "emoji": "🥚", "desc": "따뜻한 배려심의 아이콘! 남을 돕는 걸 좋아하는 천사 럭키!", "partner": "ESTP (개굴닌자 🐸)"},
    "ESTJ": {"name": "괴력몬", "emoji": "💪", "desc": "체계적이고 추진력 갑! 뚝심 있게 밀고 나가는 괴력몬!", "partner": "ISFP (잠만보 💤)"},
    "ESFJ": {"name": "푸린", "emoji": "🎤", "desc": "모두의 관심을 즐기는 다정한 인싸! 사랑스러운 푸린!", "partner": "ISTP (루카리오 ⚔️)"},
    "ISTP": {"name": "루카리오", "emoji": "⚔️", "desc": "상황 판단이 빠르고 쿨한 성격! 뛰어난 감각의 루카리오.", "partner": "ESFJ (푸린 🎤)"},
    "ISFP": {"name": "잠만보", "emoji": "💤", "desc": "평화롭고 여유로워! 현재를 가장 즐길 줄 아는 힐링 요정 잠만보.", "partner": "ESTJ (괴력몬 💪)"},
    "ESTP": {"name": "개굴닌자", "emoji": "🐸", "desc": "행동력 200%! 스릴을 즐기고 적응력이 뛰어난 개굴닌자!", "partner": "ISFJ (럭키 🥚)"},
    "ESFP": {"name": "루디파", "emoji": "💃", "desc": "파티가 제일 좋아! 언제나 유쾌하고 낙천적인 흥부자 루디파!", "partner": "ISTJ (꼬부기 🐢)"}
}

# 폼(Form)을 사용해 한 번에 답변을 받습니다.
with st.form("mbti_form"):
    answers = []
    for i, q in enumerate(questions):
        st.markdown(f"**{q['q']}**")
        choice = st.radio(
            f"질문 {i+1}", 
            [q['A'], q['B']], 
            key=f"q_{i}", 
            label_visibility="collapsed",
            index=None
        )
        answers.append({"choice": choice, "q_data": q})
        st.write("---")

    submit_button = st.form_submit_button(label="나의 포켓몬 확인하기! 🚀")

if submit_button:
    # 모든 질문에 답했는지 체크
    if None in [ans["choice"] for ans in answers]:
        st.warning("⚠️ 앗! 아직 대답하지 않은 질문이 있어요. 모든 질문에 답해주세요!")
    else:
        # MBTI 점수 계산 로직
        scores = {"E": 0, "I": 0, "S": 0, "N": 0, "T": 0, "F": 0, "J": 0, "P": 0}
        
        for ans in answers:
            q_data = ans["q_data"]
            if ans["choice"] == q_data["A"]:
                scores[q_data["A_type"]] += 1
            else:
                scores[q_data["B_type"]] += 1
                
        # 4가지 지표 판별하여 mbti_result 문자열 완성
        mbti_result = ""
        mbti_result += "E" if scores["E"] >= scores["I"] else "I"
        mbti_result += "S" if scores["S"] >= scores["N"] else "N"
        mbti_result += "T" if scores["T"] >= scores["F"] else "F"
        mbti_result += "J" if scores["J"] >= scores["P"] else "P"
        
        # 딕셔너리에서 도출된 MBTI에 맞는 포켓몬 데이터 가져오기
        pokemon = pokemon_db[mbti_result]
        
        st.balloons()
        st.success("테스트 완료! 분석 결과를 공개합니다 🎉")
        
        # 결과 화면 출력
        st.markdown("<div class='result-box'>", unsafe_allow_html=True)
        st.markdown(f"<h2>당신의 MBTI는: {mbti_result}</h2>", unsafe_allow_html=True)
        st.markdown(f"<h1 style='font-size: 80px;'>{pokemon['emoji']}</h1>", unsafe_allow_html=True)
        st.markdown(f"<h3 style='color: #ff4b4b;'>{pokemon['name']}</h3>", unsafe_allow_html=True)
        st.markdown(f"<p style='font-size: 18px;'>✨ <b>특징:</b> {pokemon['desc']}</p>", unsafe_allow_html=True)
        st.markdown(f"<p style='font-size: 16px; color: #4f8bf9;'>💖 <b>나와 환상의 짝꿍:</b> {pokemon['partner']}</p>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
            
        st.markdown("<br><p style='text-align: center; font-size: 14px; color: gray;'>※ 당곡고 프로그래밍 학습을 위해 만들어진 웹앱입니다! 📚</p>", unsafe_allow_html=True)
