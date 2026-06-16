import streamlit as st
from datetime import datetime, timedelta

st.title("마그네슘 병용 복약 시간 계산 프로그램")

st.caption(
    "※ 본 프로그램은 탐구 결과를 바탕으로 만든 교육용 보조 도구이며, "
    "실제 복약은 반드시 의사·약사 지시에 따라야 합니다."
)

items = [
    "마그네슘 영양제",
    "테트라사이클린계 항생제",
    "아스피린/살리실산",
    "카테킨",
    "철분제"
]

rules = {
    ("마그네슘 영양제", "테트라사이클린계 항생제"): {
        "gap": 4,
        "risk": "높음",
        "basis": "Mg²⁺가 테트라사이클린계 항생제와 킬레이트를 형성하여 항생제 흡수를 감소시킬 수 있습니다.",
        "source": "문헌 근거 + 본 탐구의 테트라사이클린-Mg²⁺ 실험"
    },
    ("마그네슘 영양제", "철분제"): {
        "gap": 2,
        "risk": "높음",
        "basis": "마그네슘과 철은 모두 무기질로, 동시에 복용할 경우 흡수 경쟁이 일어날 수 있습니다.",
        "source": "문헌 근거"
    },
    ("마그네슘 영양제", "카테킨"): {
        "gap": 2,
        "risk": "주의",
        "basis": "카테킨은 pH와 금속 이온에 따라 구조 및 발색 반응이 달라질 수 있으며, 본 실험에서도 Mg²⁺ 조건에서 흡광도 변화가 관찰되었습니다.",
        "source": "본 탐구의 카테킨-Mg²⁺ 실험"
    },
    ("마그네슘 영양제", "아스피린/살리실산"): {
        "gap": 2,
        "risk": "주의",
        "basis": "살리실산과 Mg²⁺ 조건에서 발색 반응 변화가 관찰되어 상호작용 가능성을 고려하였습니다.",
        "source": "본 탐구의 살리실산-Mg²⁺ 실험"
    }
}

def find_rule(first, second):
    if first == second:
        return None

    if (first, second) in rules:
        return rules[(first, second)]

    if (second, first) in rules:
        return rules[(second, first)]

    return {
        "gap": 0,
        "risk": "낮음",
        "basis": "현재 프로그램 기준표상 특별한 마그네슘 관련 상호작용 정보가 없습니다.",
        "source": "기준표 미해당"
    }

st.subheader("1. 복용 정보 입력")

first_item = st.selectbox("이미 복용한 약 또는 영양제", items)
taken_time = st.time_input("복용한 시각")
second_item = st.selectbox("다음에 복용하려는 약 또는 영양제", items)

if st.button("다음 복용 가능 시간 계산하기"):
    rule = find_rule(first_item, second_item)

    st.subheader("2. 계산 결과")

    if rule is None:
        st.error("같은 성분을 선택했습니다. 서로 다른 약 또는 영양제를 선택해 주세요.")

    else:
        today = datetime.today()
        taken_datetime = datetime.combine(today, taken_time)
        next_datetime = taken_datetime + timedelta(hours=rule["gap"])

        st.write(f"이미 복용한 성분: **{first_item}**")
        st.write(f"다음 복용 예정 성분: **{second_item}**")
        st.write(f"상호작용 위험도: **{rule['risk']}**")

        if rule["gap"] == 0:
            st.success("현재 기준표상 특별한 복용 간격 제한은 없습니다.")
        else:
            st.warning(f"권장 복용 간격: **최소 {rule['gap']}시간 이상**")
            st.success(f"다음 복용 가능 시각: **{next_datetime.strftime('%H:%M')} 이후**")

        st.info(rule["basis"])
        st.caption(f"근거: {rule['source']}")

st.divider()

st.subheader("3. 프로그램 기준표")

st.table({
    "조합": [
        "마그네슘 - 테트라사이클린계 항생제",
        "마그네슘 - 철분제",
        "마그네슘 - 카테킨",
        "마그네슘 - 아스피린/살리실산"
    ],
    "권장 간격": [
        "4시간",
        "2시간",
        "2시간",
        "2시간"
    ],
    "위험도": [
        "높음",
        "높음",
        "주의",
        "주의"
    ],
    "근거": [
        "킬레이트 형성 가능성",
        "무기질 흡수 경쟁",
        "본 실험 결과",
        "본 실험 결과"
    ]
})

st.divider()

st.subheader("4. 프로그램 활용 의의")

st.write(
    "본 프로그램은 마그네슘 영양제와 특정 약물 또는 건강기능식품을 함께 복용할 때 "
    "발생할 수 있는 상호작용 가능성을 복용 시간 계산으로 연결한 교육용 도구입니다. "
    "사용자는 복용 시각을 입력함으로써 다음 복용 가능 시각을 직관적으로 확인할 수 있으며, "
    "이를 통해 청소년의 안전한 영양제 및 의약품 병용 복용에 도움을 줄 수 있습니다."
)