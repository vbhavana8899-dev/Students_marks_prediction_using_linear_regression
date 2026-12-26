import streamlit as st, pandas as pd, joblib

model = joblib.load('model.pkl')
pre = joblib.load('preprocessor.pkl')
features = joblib.load('features.pkl')
st.title('Exam Score Prediction')

data = {col: st.number_input(col, 0.0, 100.0) for col in features[:3]}
for col, opts in zip(features[3:], pre.transformers_[0][1].categories_):
    data[col] = st.selectbox(col, opts)

if st.button('Predict'):
    score = model.predict(pre.transform(pd.DataFrame([data])[features]))[0]
    st.success(f'Score: {min(max(score, 0), 100):.1f}')
