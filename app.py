import streamlit as st
from datetime import datetime, timedelta

st.title("마그네슘 병용 복약 시간 계산 프로그램")

st.caption(
    "※ 본 프로그램은 탐구 결과와 문헌 조사를 바탕으로 만든 교육용 보조 도구입니다. "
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
        "guide": "마그네슘은 테트라사이클린계 항생제의 흡수를 크게 감소시킬 수 있으므로 최소 4시간 이상의 간격을 두고 복용하는 것을 권장합니다.",
        "basis": "문헌 연구에 따르면 마그네슘은 테트라사이클린과 결합하여 체내 흡수를 크게 감소시킬 수 있습니다. 일부 연구에서는 흡수율이 약 50~65% 감소하는 것으로 보고되었습니다."
    },
    ("마그네슘 영양제", "아스피린/살리실산"): {
        "gap": 2,
        "risk": "주의",
        "guide": "마그네슘은 살리실산의 흡수와 작용에 영향을 줄 수 있으므로 최소 2시간 이상의 간격을 두고 복용하는 것을 권장합니다.",
        "basis": "본 연구에서 마그네슘 농도에 따라 살리실산의 반응 변화가 관찰되었습니다. 문헌 자료에서도 생체이용률 감소 가능성이 보고되었으나 그 정도는 비교적 작을 것으로 추정됩니다."
    },
    ("마그네슘 영양제", "카테킨"): {
        "gap": 2,
        "risk": "주의",
        "guide": "마그네슘과 카테킨은 서로 영향을 줄 가능성이 있으므로 최소 2시간 이상의 간격을 두고 복용하는 것을 권장합니다.",
        "basis": "카테킨은 폴리페놀류 물질로 금속 이온과 결합하여 복합체를 형성할 수 있습니다. 본 연구에서도 마그네슘 농도에 따라 카테킨의 반응 변화가 관찰되었으나, 실제 체내 흡수율 변화에 대한 정량적 자료는 아직 충분하지 않습니다."
    },
    ("마그네슘 영양제", "철분제"): {
        "gap": 2,
        "risk": "주의",
        "guide": "마그네슘과 철분은 서로의 흡수에 영향을 줄 수 있으므로 최소 2시간 이상의 간격을 두고 복용하는 것을 권장합니다.",
        "basis": "철분과 마그네슘은 모두 무기질 성분으로, 동시에 복용할 경우 장에서 흡수 경쟁이 발생할 수 있습니다."
    }
}

def find_rule(first, second):
    if first == second:
        return "same"

    if (first, second) in rules:
        return rules[(first, second)]

    if (second, first) in rules:
        return rules[(second, first)]

    return "unknown"


st.subheader("1. 복용 정보 입력")

first_item = st.selectbox("이미 복용한 약 또는 영양제", items)
taken_time = st.time_input("복용한 시각")
second_item = st.selectbox("다음에 복용하려는 약 또는 영양제", items)

if st.button("다음 복용 가능 시간 계산하기"):
    result = find_rule(first_item, second_item)

    st.subheader("2. 계산 결과")

    if result == "same":
        st.error("같은 성분을 선택했습니다. 서로 다른 약 또는 영양제를 선택해 주세요.")

    elif result == "unknown":
        st.warning("현재 프로그램에는 해당 조합에 대한 연구 자료가 없어 상호작용 여부를 확인할 수 없습니다.")
        st.info("상호작용이 없다고 판단할 수 없으므로, 복용 전 의약품 설명서 또는 의사·약사의 안내를 확인하시기 바랍니다.")

    else:
        taken_datetime = datetime.combine(datetime.today(), taken_time)
        next_datetime = taken_datetime + timedelta(hours=result["gap"])

        st.write(f"이미 복용한 성분: **{first_item}**")
        st.write(f"다음 복용 예정 성분: **{second_item}**")
        st.write(f"상호작용 위험도: **{result['risk']}**")
        st.warning(f"권장 복용 간격: **최소 {result['gap']}시간 이상**")
        st.success(f"다음 복용 가능 시각: **{next_datetime.strftime('%H:%M')} 이후**")

        st.subheader("복약 안내")
        st.info(result["guide"])

        st.subheader("판단 근거")
        st.write(result["basis"])

st.divider()

st.subheader("3. 프로그램 기준표")

st.table({
    "조합": [
        "마그네슘 - 테트라사이클린계 항생제",
        "마그네슘 - 아스피린/살리실산",
        "마그네슘 - 카테킨",
        "마그네슘 - 철분제"
    ],
    "권장 간격": [
        "4시간",
        "2시간",
        "2시간",
        "2시간"
    ],
    "위험도": [
        "높음",
        "주의",
        "주의",
        "주의"
    ],
    "판단 기준": [
        "문헌상 흡수 저해율 약 50~65%",
        "완만한 저해 가능성",
        "정량 자료 부족, 폴리페놀-금속 이온 결합 가능성",
        "무기질 간 흡수 경쟁 가능성"
    ]
})

st.divider()

st.subheader("4. 프로그램 사용 시 유의사항")

st.write(
    "본 프로그램은 마그네슘과 일부 약물 또는 영양제의 병용 복용 가능성을 안내하기 위한 교육용 도구입니다. "
    "프로그램에 등록되지 않은 조합은 안전하다는 의미가 아니라, 현재 프로그램의 자료만으로 판단하기 어렵다는 의미입니다."
)

st.write(
    "따라서 실제 복약 여부와 복용 간격은 개인의 건강 상태, 처방 내용, 의약품 설명서, 의사·약사의 안내를 우선적으로 따라야 합니다."
)