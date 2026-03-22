import streamlit as st
import yfinance as yf
import pandas as pd

st.title("NAS100 Trading App")

data = yf.download("^NDX", period="1d", interval="5m")

data['High_zone'] = data['High'].rolling(10).max()
data['Low_zone'] = data['Low'].rolling(10).min()

st.line_chart(data[['Close', 'High_zone', 'Low_zone']])

last = data.iloc[-1]

if last['Close'] <= last['Low_zone']:
    st.success("BUY (Demand Zone)")
elif last['Close'] >= last['High_zone']:
    st.error("SELL (Supply Zone)")
