import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Sales Forecasting Dashboard", layout="wide")

st.title("Sales Forecasting Dashboard")

# Load Dataset
df = pd.read_csv("train.csv", encoding="latin1")

# Convert Order Date
df["Order Date"] = pd.to_datetime(df["Order Date"],dayfirst=True)

st.subheader("Dataset")
st.dataframe(df.head())

st.subheader("Dataset Information")
st.write(df.describe())

# Sales Trend
monthly = df.groupby(pd.Grouper(key="Order Date", freq="ME"))["Sales"].sum().reset_index()

st.subheader("Monthly Sales Trend")

fig, ax = plt.subplots(figsize=(10,5))
ax.plot(monthly["Order Date"], monthly["Sales"], marker='o')
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
ax.set_title("Monthly Sales")
plt.xticks(rotation=45)

st.pyplot(fig)

# Category-wise Sales
st.subheader("Category-wise Sales")

cat = df.groupby("Category")["Sales"].sum()

fig2, ax2 = plt.subplots()
ax2.bar(cat.index, cat.values)
ax2.set_xlabel("Category")
ax2.set_ylabel("Sales")

st.pyplot(fig2)

# Region-wise Sales
st.subheader("Region-wise Sales")

region = df.groupby("Region")["Sales"].sum()

fig3, ax3 = plt.subplots()
ax3.pie(region.values, labels=region.index, autopct="%1.1f%%")
st.pyplot(fig3)

# Forecast (Naive Method)
st.subheader("Sales Forecast")

future_months = st.slider("Forecast Months", 1, 12, 6)

last_sales = monthly["Sales"].iloc[-1]

future = pd.DataFrame({
    "Month": range(1, future_months + 1),
    "Forecast Sales": [last_sales] * future_months
})

st.table(future)

fig4, ax4 = plt.subplots(figsize=(8,4))
ax4.plot(monthly["Order Date"], monthly["Sales"], label="Actual")

future_dates = pd.date_range(
    monthly["Order Date"].max(),
    periods=future_months + 1,
    freq="ME"
)[1:]

ax4.plot(future_dates, future["Forecast Sales"],
         color="red", marker="o", label="Forecast")

ax4.legend()
st.pyplot(fig4)