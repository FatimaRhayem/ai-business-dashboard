import streamlit as st
from analysis import (
    ai_insight,
    load_data,
    clean_data,
    get_kpis,
    top_products,
    top_countries,
    daily_revenue
)

import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Business Dashboard", layout="wide")
st.title("📊 AI-Powered Business Operations Dashboard")

df = load_data()
df = clean_data(df) 

total_revenue, total_orders, total_customers, avg_order_value = get_kpis(df)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"${total_revenue:,.2f}")
col2.metric("Total Orders", total_orders)
col3.metric("Total Customers", total_customers)
col4.metric("Average Order Value", f"${avg_order_value:,.2f}")

st.subheader("Top Products")
fig1, ax1 = plt.subplots()
top_products(df).plot(kind="bar", ax=ax1)
ax1.set_xlabel("Product")
ax1.set_ylabel("Revenue")
ax1.set_title("Top Products by Revenue")
st.pyplot(fig1)


st.subheader("Top Countries")
fig2, ax2 = plt.subplots()
top_countries(df).plot(kind="bar", ax=ax2)
ax2.set_xlabel("Country")
ax2.set_ylabel("Revenue")
ax2.set_title("Top Countries by Revenue")
st.pyplot(fig2)

st.subheader("Daily Revenue Trend")
fig3, ax3 = plt.subplots()
daily_revenue(df).plot(kind="line", ax=ax3)
ax3.set_xlabel("Date")
ax3.set_ylabel("Revenue")
ax3.set_title("Revenue Over Time")
st.pyplot(fig3)

st.subheader("AI Business Assistant")
question = st.text_input("Ask a question about the business:")

if question:
    answer = ai_insight(question, df)
    st.write(answer)
    
    
    