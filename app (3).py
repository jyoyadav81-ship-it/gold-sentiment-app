import streamlit as st
import pandas as pd

df = pd.read_csv("final_data.csv")

st.title("📊 Gold Price + Sentiment App")

date_input = st.date_input("Select Date")

if st.button("Get Result"):

    df['Date'] = pd.to_datetime(df['Date'])
    user_date = pd.to_datetime(date_input)

    df['diff'] = abs(df['Date'] - user_date)
    result = df.loc[df['diff'].idxmin()]

    price = result['Price']
    sentiment = result['sentiment_num']

    if sentiment > 0:
        label = "😊 Positive"
    elif sentiment < 0:
        label = "😡 Negative"
    else:
        label = "😐 Neutral"

    st.success(f"💰 Gold Price: {price}")
    st.info(f"📊 Sentiment Score: {sentiment}")
    st.write(f"🧠 Market Mood: {label}")
