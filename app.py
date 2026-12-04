
import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(
    page_title="Traffic Flow Prediction",
    page_icon="🚦",
    layout="wide"
)

# Train model automatically if not available
if not os.path.exists("model.pkl"):
    import train_model

model = joblib.load("model.pkl")

# Custom styling
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
h1 {
    color: #15345b;
}
</style>
""", unsafe_allow_html=True)

st.title("🚦 Traffic Flow Prediction System")
st.write("Predict traffic volume using Machine Learning.")

st.divider()

# Input section
st.subheader("Enter Traffic Details")

col1, col2 = st.columns(2)

with col1:
    hour = st.slider("Select Hour", 0, 23, 9)
    day = st.selectbox(
        "Select Day",
        options=list(range(7)),
        format_func=lambda x: [
            "Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday", "Sunday"
        ][x]
    )

with col2:
    temperature = st.slider(
        "Temperature (°C)", 0, 50, 25
    )
    rain = st.selectbox(
        "Is it raining?",
        ["No", "Yes"]
    )

# Prediction
if st.button("Predict Traffic", type="primary"):

    input_data = pd.DataFrame([{
        "hour": hour,
        "day": day,
        "temperature": temperature,
        "rain": 1 if rain == "Yes" else 0
    }])

    prediction = model.predict(input_data)[0]

    if prediction < 700:
        condition = "Low Traffic 🟢"
    elif prediction < 1400:
        condition = "Moderate Traffic 🟡"
    else:
        condition = "Heavy Traffic 🔴"

    st.divider()
    st.subheader("Prediction Results")

    col1, col2 = st.columns(2)

    col1.metric(
        "Predicted Traffic Volume",
        f"{prediction:.0f} vehicles/hour"
    )

    col2.metric(
        "Traffic Condition",
        condition
    )

    st.success("Traffic prediction generated successfully!")

# Historical dataset visualization
st.divider()
st.subheader("Traffic Data Analysis")

if os.path.exists("traffic.csv"):
    df = pd.read_csv("traffic.csv")

    st.write("Sample historical traffic dataset")

    st.dataframe(df.head(10), width="stretch")

    chart_data = (
        df.groupby("hour")["traffic_volume"]
        .mean()
        .reset_index()
    )

    st.write("Average Traffic by Hour")

    st.line_chart(
        chart_data.set_index("hour")
    )

st.caption("Traffic Flow Prediction | Machine Learning Project")
