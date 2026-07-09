# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
import math

# 1. 웹사이트 제목 설정
st.set_page_config(page_title="대전시 도시행정 의사결정 시스템", layout="centered")
st.title("🚓 대전광역시 도시행정 의사결정 지원 시스템")
st.markdown("고등학교 확률과 통계(조건부확률, 기댓값, 중복조합)를 활용한 자원 최적 배분 모델입니다.")

# 2. 대전광역시 데이터 준비
data = {
    '자치구': ['서구', '유성구', '중구', '동구', '대덕구'],
    '특성': ['행정·상업 중심지', '연구단지·대학가', '원도심·고령인구', '교통 허브(대전역)', '공단·화물차 통행'],
    '기초사고확률': [0.35, 0.25, 0.20, 0.22, 0.18],
    '피해심각도': [6, 7, 5, 6, 9],
    '우천시가중치': [1.2, 1.3, 1.1, 1.15, 1.5]
}
df = pd.DataFrame(data)

# 3. 사이드바 (사용자 조작 환경)
st.sidebar.header("🌐 실시간 환경 설정")
weather = st.sidebar.selectbox("현재 날씨 상태를 선택하세요", ["맑음 (Normal)", "우천 및 폭설 (Rain/Snow)"])
patrol_cars = st.sidebar.slider("추가 배치할 순찰차 개수", 1, 5, 3)

# 4. 수학적 확률 계산 (조건부확률 및 기댓값)
if weather == "우천 및 폭설 (Rain/Snow)":
    # 비가 오면 기초 확률에 가중치를 곱함
    df['현재사고확률'] = df['기초사고확률'] * df['우천시가중치']
    st.warning("🌧️ 우천 조건 발령: 대덕구(화물차) 및 유성구의 위험률이 크게 가중됩니다.")
else:
    df['현재사고확률'] = df['기초사고확률']

# 기댓값 = 확률 * 피해심각도
df['위험_기댓값'] = df['현재사고확률'] * df['피해심각도']

# 5. 결과 화면 출력
st.write("### 📊 자치구별 실시간 위험 기댓값 분석")
st.dataframe(df)

# 6. 의사결정 결과 도출 (기댓값이 가장 높은 곳 찾기)
st.write("### 🚨 행정 자원 최우선 배치 지역")
highest_risk_district = df.loc[df['위험_기댓값'].idxmax()]['자치구']
st.info(f"분석 결과, 현재 조건에서 위험 기댓값이 가장 높은 지역은 **[{highest_risk_district}]** 입니다.")

# 7. 중복조합 계산 및 시각화
n = len(df) # 구 개수 (5개)
r = patrol_cars # 순찰차 대수
combination_ways = math.comb(n + r - 1, r)

st.success(f"가용 자원 {r}개를 5개 자치구에 배분하는 모든 경우의 수는 중복조합에 의해 **{combination_ways} 가지** 입니다.")

# 막대그래프 출력
st.bar_chart(df.set_index('자치구')['위험_기댓값'])