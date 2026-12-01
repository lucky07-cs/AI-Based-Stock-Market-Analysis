import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error, r2_score

# Page Configuration
st.set_page_config(
    page_title="AI Stock Market Analysis",
    page_icon="📈",
    layout="wide"
)

# Dashboard Title
st.title("📈 AI-Based Stock Market Analysis")
st.subheader("Stock Price Prediction Using Machine Learning")

st.markdown("### Developed by Gargi Rathore & Lucky Kumar")

# Company Selection
companies = {
    "Reliance Industries": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "SBI": "SBIN.NS"
}

company_name = st.sidebar.selectbox(
    "Select Company",
    list(companies.keys())
)

ticker = companies[company_name]

# Download Stock Data
@st.cache_data(ttl=3600)
def get_data(ticker):

    data = yf.download(
        ticker,
        period="2y",
        interval="1d",
        progress=False,
        auto_adjust=True
    )

    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    return data.dropna()

data = get_data(ticker)

if data.empty:
    st.error("Stock data not available.")
    st.stop()

# Feature Engineering
df = data.copy()

df["Previous_Close"] = df["Close"].shift(1)
df["Previous_2_Days"] = df["Close"].shift(2)
df["Previous_3_Days"] = df["Close"].shift(3)

df["Moving_Average_5"] = df["Close"].rolling(5).mean()
df["Moving_Average_10"] = df["Close"].rolling(10).mean()

df["Daily_Return"] = df["Close"].pct_change()

# Target: Next Trading Day Close
df["Target"] = df["Close"].shift(-1)

features = [
    "Previous_Close",
    "Previous_2_Days",
    "Previous_3_Days",
    "Moving_Average_5",
    "Moving_Average_10",
    "Daily_Return",
    "Volume"
]

df = df.dropna()

if len(df) < 30:
    st.error("Not enough data to train the model.")
    st.stop()

X = df[features]
y = df["Target"]

# Train Test Split
split = int(len(df) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]

y_train = y.iloc[:split]
y_test = y.iloc[split:]

# Machine Learning Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Next Day Prediction
latest_features = X.iloc[[-1]]
predicted_price = model.predict(latest_features)[0]

latest_price = float(data["Close"].iloc[-1])

change = predicted_price - latest_price

# Model Evaluation
mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

r2 = r2_score(y_test, predictions)

# Dashboard Metrics
st.markdown("---")
st.subheader(f"Stock Analysis: {company_name}")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Latest Price",
    f"₹{latest_price:.2f}"
)

col2.metric(
    "Predicted Next Price",
    f"₹{predicted_price:.2f}"
)

col3.metric(
    "Expected Change",
    f"₹{change:.2f}",
    f"{(change/latest_price)*100:.2f}%"
)

trend = "Bullish" if change > 0 else "Bearish"

col4.metric("Predicted Trend", trend)

# Historical Chart
st.markdown("---")
st.subheader("📊 Historical Stock Price")

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=data.index,
    y=data["Close"],
    mode="lines",
    name="Stock Price"
))

fig.update_layout(
    title=company_name + " Stock Price History",
    xaxis_title="Date",
    yaxis_title="Price (₹)",
    template="plotly_white"
)

st.plotly_chart(fig, use_container_width=True)

# Actual vs Predicted Graph
st.subheader("🤖 Actual vs Predicted Prices")

comparison = go.Figure()

comparison.add_trace(go.Scatter(
    x=y_test.index,
    y=y_test.values,
    mode="lines",
    name="Actual Price"
))

comparison.add_trace(go.Scatter(
    x=y_test.index,
    y=predictions,
    mode="lines",
    name="Predicted Price"
))

comparison.update_layout(
    title="Actual vs Predicted Stock Prices",
    template="plotly_white"
)

st.plotly_chart(comparison, use_container_width=True)

# Model Performance
st.markdown("---")
st.subheader("🎯 Model Performance")

c1, c2, c3 = st.columns(3)

c1.metric("MAE", f"{mae:.2f}")
c2.metric("RMSE", f"{rmse:.2f}")
c3.metric("R2 Score", f"{r2:.2f}")

# Download CSV
st.markdown("---")

csv = data.to_csv().encode("utf-8")

st.download_button(
    label="📥 Download Stock Data CSV",
    data=csv,
    file_name="stock_data.csv",
    mime="text/csv"
)

st.success("Stock Market Analysis Completed!")

st.info(
    "Note: Predictions are experimental and "
    "should not be treated as financial advice."
)