import streamlit as st
import pandas as pd
import ollama

# Page configuration
st.set_page_config(
    page_title="AI Sales Analytics Assistant",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 AI-Powered Sales Analytics Assistant")
st.write("Analyze your sales data using Python and AI.")

# Load Excel data
df = pd.read_excel(
    "Sales_Data_500_Simple.xlsx",
    sheet_name="Sales Data"
)

# Calculate insights
total_sales = df["Sales_Amount"].sum()
total_orders = df["Order_ID"].nunique()
total_quantity = df["Quantity"].sum()

region_sales = df.groupby("Region")["Sales_Amount"].sum()
monthly_sales = df.groupby("Month")["Sales_Amount"].sum()
product_sales = df.groupby("Product")["Sales_Amount"].sum()

# Dashboard metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"₹{total_sales:,.2f}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Total Quantity", f"{total_quantity:,}")

# Regional sales
st.subheader("Regional Sales Analysis")
st.bar_chart(region_sales)

# Monthly sales
st.subheader("Monthly Sales Analysis")
st.bar_chart(monthly_sales)

# Top products
st.subheader("Product Sales Analysis")
st.bar_chart(product_sales.sort_values(ascending=False))

# Dataset preview
st.subheader("Sales Data Preview")
st.dataframe(df.head(10), use_container_width=True)

# AI Sales Assistant
st.subheader("🤖 Ask Your AI Sales Assistant")

# Prepare verified sales insights
highest_region = region_sales.idxmax()
highest_region_sales = region_sales.max()

highest_month = monthly_sales.idxmax()
highest_month_sales = monthly_sales.max()

highest_product = product_sales.idxmax()
highest_product_sales = product_sales.max()

sales_context = f"""
You are an AI Sales Analytics Assistant.
Answer questions using these actual sales figures.

Total Sales: ₹{total_sales:,.2f}

Regional Sales:
{region_sales.to_string()}

Monthly Sales:
{monthly_sales.to_string()}

Product Sales:
{product_sales.to_string()}

Always use Indian Rupees.
Do not invent figures.
"""

# Question input
question = st.text_input(
    "Enter your sales question:",
    placeholder="Example: Which region has the highest sales?"
)

if st.button("Ask AI"):

    if question.strip() == "":
        st.warning("Please enter a question.")

    else:
        q = question.lower()

        # Exact answers calculated by Python
        if "total sales" in q:
            answer = f"Total sales are ₹{total_sales:,.2f}."

        elif "region" in q and ("highest" in q or "top" in q):
            answer = (
                f"{highest_region} has the highest sales "
                f"with ₹{highest_region_sales:,.2f}."
            )

        elif "month" in q and ("highest" in q or "top" in q):
            answer = (
                f"{highest_month} has the highest sales "
                f"with ₹{highest_month_sales:,.2f}."
            )

        elif "product" in q and ("highest" in q or "top" in q):
            answer = (
                f"{highest_product} generated the highest sales "
                f"with ₹{highest_product_sales:,.2f}."
            )

        else:
            with st.spinner("AI is analyzing your question..."):
                response = ollama.chat(
                    model="llama3.2:3b",
                    messages=[
                        {
                            "role": "system",
                            "content": sales_context
                        },
                        {
                            "role": "user",
                            "content": question
                        }
                    ]
                )

                answer = response["message"]["content"]

        st.success("AI Answer")
        st.write(answer)
