import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="MBTI 진로 탐색 가이드",
    page_icon="✨",
    layout="wide"
)

# 화려하고 현대적인 커스텀 CSS 적용
st.markdown("""
    <style>
    /* 전체 배경 그라데이션 */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #311042 100%);
        color: #f8fafc;
    }
    
    /* 메인 타이틀 스타일 */
    .main-title {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(90deg, #ff7eb3, #ff758c, #764ba2, #6b8dd6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    
    .sub-title {
        text-align: center;
        color: #cbd5e1;
        font-size: 1.2rem;
        margin-bottom: 2.5rem;
    }

    /* 카드 스타일 */
    .css-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 25px;
        margin-bottom: 20px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }
    
    .job-badge {
        display: inline-block;
        background: linear-gradient(90deg, #f72585, #7209b7);
        color: white;
        padding: 6px 16px;
        border-radius: 50px;
        font-weight: bold;
        margin: 5px;
        box-shadow: 0 4px 15px rgba(247, 37, 133, 0.4);
    }
    </style>
""", unsafe_allow_html=True)

# MBTI 데이터 세트
mbti_data = {
    "INTJ": {
        "title": "전략가 (Architect)",
        "tagline": "상상력이 풍부하며 철저한 계획을 세우는 전략가 형",
        "jobs": ["AI 연구원", "데이터 사이언티스트", "경영 컨설턴트", "소프트웨어 아키텍트"],
        "desc": "논리적 인과관계를 중시하며, 복잡한 문제를 분석하고 장기적인 시스템을 설계하는 직업군이 잘 맞습니다."
    },
    "INTP": {
        "title": "아이디어 파이프 (Logician)",
        "tagline": "지적 호기심이 넘치는 공격적인 문제 해결사",
        "jobs": ["시스템 분석가", "물리학자", "게임 디자이너", "보안 전문가"],
        "desc": "원리를 파악하고 혁신적인 독창성을 발휘할 수 있는 연구 및 개발 분야에서 능력을 발휘합니다."
    },
    "ENTJ": {
        "title": "통찰력 있는 리더 (Commander)",
        "tagline": "대담하고 상상력이 풍부한 강한 의지의 리더",
        "jobs": ["벤처 캐피탈리스트", "CEO/창업가", "프로젝트 총괄 디렉터", "변호사"],
        "desc": "목표를 설정하고 조직을 효율적으로 이끌며 장기적인 전략을 수립하는 분야에 적합합니다."
    },
    "ENTP": {
        "title": "뜨거운 논쟁을 즐기는 변론가 (Debater)",
        "tagline": "지적인 도전을 두려워하지 않는 똑똑한 호기심쟁이",
        "jobs": ["스타트업 기획자", "마케팅 크리에이티브 디렉터", "정치 전략가", "방송 PD"],
        "desc": "새로운 아이디어를 끊임없이 도출하고 다방면의 사람들과 소통하며 변화를 주도하는 환경이 좋습니다."
    },
    "INFJ": {
        "title": "통찰력 있는 선도자 (Advocate)",
        "tagline": "조용하고 신비로우며 샘솟는 영감을 가진 이상주의자",
        "jobs": ["심리치료사", "콘텐츠 에디터", "ESG 컨설턴트", "아동 복지 전문가"],
        "desc": "타인의 성장을 돕고 깊이 있는 가치를 창출하는 직업군에서 높은 만족도를 느낍니다."
    },
    "INFP": {
        "title": "이타적인 중재자 (Mediator)",
        "tagline": "상냥하고 이타적인 성격의 친절한 자선가",
        "jobs": ["소설가/작가", "UX/UI 디자이너", "환경 운동가", "브랜드 스토리텔러"],
        "desc": "개인의 창의성과 진정성을 발휘할 수 있으며 자율성이 보장되는 환경을 선호합니다."
    },
    "ENFJ": {
        "title": "정의로운 주인공 (Protagonist)",
        "tagline": "청중을 사로잡는 카리스마와 영감을 주는 리더",
        "jobs": ["교육 기획자", "인재개발(HRD) 전문가", "비영리단체 운영자", "PR 전문가"],
        "desc": "사람들의 잠재력을 끌어내고 공동체의 긍정적인 변화를 도모하는 일에 뛰어납니다."
    },
    "ENFP": {
        "title": "재기발랄한 활동가 (Campaigner)",
        "tagline": "창의적이며 풍부한 상상력과 열정을 가진 자유로운 영혼",
        "jobs": ["이벤트 기획자", "카피라이터", "여행 크리에이터", "엔터테이너"],
        "desc": "다양한 사람들과 교류하고 열정적으로 새로운 프로젝트를 시작할 수 있는 자유로운 직무가 맞습니다."
    },
    "ISTJ": {
        "title": "청렴결백한 논리주의자 (Logistician)",
        "tagline": "사실에 바탕을 두고 사고하는 현실주의자",
        "jobs": ["회계사", "자산관리사", "공공기관 행정관", "품질 관리자"],
        "desc": "체계적이고 명확한 규칙이 있으며 정확성이 요구되는 전문 직무에서 최고의 역량을 발휘합니다."
    },
    "ISFJ": {
        "title": "용감한 수호자 (Defender)",
        "tagline": "소중한 이들을 지킬 준비가 되어 있는 헌신적인 수호자",
        "jobs": ["간호사", "초등교사", "HR 매니저", "사회복지사"],
        "desc": "타인을 세심하게 세심하게 세심하게 배려하고 실질적인 도움을 주는 안정적인 환경이 적합합니다."
    },
    "ESTJ": {
        "title": "엄격한 관리자 (Executive)",
        "tagline": "사물이나 사람을 관리하는 데 타의 추종을 불허하는 관리자",
        "jobs": ["운영 총괄 이사(COO)", "호텔 지배인", "재무 분석가", "경찰관"],
        "desc": "조직의 질서를 유지하고 명확한 기준에 따라 프로젝트를 추진하는 환경에서 빛을 발합니다."
    },
    "ESFJ": {
        "title": "사교적인 외교관 (Consul)",
        "tagline": "타인에게 세심하게 배려하고 사교성이 뛰어난 인맥가",
        "jobs": ["고객경험(CX) 매니저", "항공 승무원", "행사 진행자", "병원 코디네이터"],
        "desc": "사람들과 가깝게 소통하며 조화로운 분위기를 만들고 서비스를 제공하는 직업이 잘 맞습니다."
    },
    "ISTP": {
        "title": "만능 재주꾼 (Virtuoso)",
        "tagline": "대담하고 실용적인 성향의 손재주 좋은 장인",
        "jobs": ["로봇 공학자", "데이터베이스 관리자", "항공기 정비사", "응급구조사"],
        "desc": "도구나 기술을 활용해 실질적인 문제를 즉각적으로 해결하는 능력이 탁월합니다."
    },
    "ISFP": {
        "title": "호기심 많은 예술가 (Adventurer)",
        "tagline": "새로운 경험을 추구하는 유연하고 매력적인 예술가",
        "jobs": ["패션 디자이너", "영상 편집자", "플로리스트", "조향사"],
        "desc": "감각적이고 미적인 감각을 활용하여 직접 작품이나 결과물을 만들어내는 일에 잘 맞습니다."
    },
    "ESTP": {
        "title": "모험을 즐기는 사업가 (Entrepreneur)",
        "tagline": "직관과 위트가 넘치며 위험을 두려워하지 않는 해결사",
        "jobs": ["스포츠 매니지먼트", "부동산 개발자", "투자 트레이더", "스타트업 영업 이사"],
        "desc": "역동적이고 빠르게 변하는 환경에서 직접 발로 뛰며 성과를 내는 직무가 잘 어울립니다."
    },
    "ESFP": {
        "title": "자유로운 영혼의 연예인 (Entertainer)",
        "tagline": "주변 사람들을 지루할 틈 없게 만드는 에너제틱한 주역",
        "jobs": ["공연 기획자", "쇼호스트", "유튜버/크리에이터", "여레저 스포츠 강사"],
        "desc": "현장의 활기를 주도하고 사람들에게 즐거움과 감동을 전하는 직무에서 뛰어난 성과를 냅니다."
    }
}

# 헤더 영역
st.markdown('<div class="main-title">✨ MBTI 진로 탐색 유니버스 ✨</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">당신의 성격 유형 속에 숨겨진 최고의 직업을 발견하세요</div>', unsafe_allow_html=True)

# MBTI 선택 드롭다운
selected_mbti = st.selectbox(
    "당신의 MBTI 유형을 선택하세요:",
    list(mbti_data.keys()),
    index=0
)

info = mbti_data[selected_mbti]

# 결과 출력 레이아웃
st.write("")
col1, col2 = st.columns([1, 2])

with col1:
    st.markdown(f"""
        <div class="css-card" style="text-align: center;">
            <h1 style="font-size: 3.5rem; color: #ff758c; margin: 0;">{selected_mbti}</h1>
            <h3 style="color: #e2e8f0; margin-top: 10px;">{info['title']}</h3>
            <p style="color: #94a3b8; font-style: italic;">"{info['tagline']}"</p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="css-card">
            <h3 style="color: #a855f7;">🎯 성격 및 직업 적성</h3>
            <p style="font-size: 1.1rem; line-height: 1.6; color: #cbd5e1;">{info['desc']}</p>
            <hr style="border-color: rgba(255,255,255,0.1); margin: 20px 0;">
            <h3 style="color: #ec4899; margin-bottom: 15px;">💎 추천 대표 직업</h3>
            <div>
                {''.join([f'<span class="job-badge">{job}</span>' for job in info['jobs']])}
            </div>
        </div>
    """, unsafe_allow_html=True)

# 하단 정보 인터랙션
st.markdown("<br>", unsafe_allow_html=True)
with st.expander("💡 진로 탐색 활용 팁"):
    st.write("""
    - MBTI는 진로 결정의 절대적인 기준이 아닌 **참고용 가이드**입니다.
    - 자신의 흥미, 적성, 가치관을 함께 고려하여 진로를 설계하는 것이 중요합니다.
    - 추천된 직업들의 핵심 역량이 무엇인지 추가로 조사해 보세요.
    """)
