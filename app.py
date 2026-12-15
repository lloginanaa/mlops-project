# анализ предсказаний: базовая и новая выборка
import pandas as pd
import streamlit as st

st.title("анализ предсказаний оттока")

base_file = st.file_uploader("базовая выборка (csv)", type="csv")
new_file = st.file_uploader("новая выборка (csv)", type="csv")

if base_file and new_file:
    base = pd.read_csv(base_file)
    new = pd.read_csv(new_file)

    st.subheader("статистики")
    st.write("объектов: базовая", len(base), ", новая", len(new))
    st.write(pd.DataFrame({
        "базовая": base["probability"].describe(),
        "новая": new["probability"].describe(),
    }))

    st.subheader("доля предсказанных уходов (churn = 1)")
    st.bar_chart(pd.DataFrame({
        "базовая": base["churn"].value_counts(normalize=True),
        "новая": new["churn"].value_counts(normalize=True),
    }))

    st.subheader("распределение вероятности ухода")
    bins = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1]
    st.bar_chart(pd.DataFrame({
        "базовая": pd.cut(base["probability"], bins).value_counts(normalize=True, sort=False),
        "новая": pd.cut(new["probability"], bins).value_counts(normalize=True, sort=False),
    }).set_index(pd.Index([str(b) for b in bins[1:]], name="до")))
