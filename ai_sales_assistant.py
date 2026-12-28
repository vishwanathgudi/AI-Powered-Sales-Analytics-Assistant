
import pandas as pd
import ollama

# Load sales dataset
df = pd.read_excel(
    "Sales_Data_500_Simple.xlsx",
    sheet_name="Sales Data"
)

# Calculate total sales
total_sales = df["Sales_Amount"].sum()

# Calculate regional sales
region_sales = df.groupby("Region")["Sales_Amount"].sum()
highest_region = region_sales.idxmax()
highest_region_sales = region_sales.max()

# Calculate monthly sales
monthly_sales = df.groupby("Month")["Sales_Amount"].sum()
highest_month = monthly_sales.idxmax()
highest_month_sales = monthly_sales.max()

# Calculate product sales
product_sales = df.groupby("Product")["Sales_Amount"].sum()
highest_product = product_sales.idxmax()
highest_product_sales = product_sales.max()

# Display verified results
print("\n===== VERIFIED SALES INSIGHTS =====")
print(f"Total Sales: ₹{total_sales:,.2f}")
print(f"Highest Region: {highest_region} - ₹{highest_region_sales:,.2f}")
print(f"Highest Month: {highest_month} - ₹{highest_month_sales:,.2f}")
print(f"Top Product: {highest_product} - ₹{highest_product_sales:,.2f}")

# Prepare verified context for Ollama
sales_context = f"""
You are a sales analytics assistant.

Use these verified facts. Never change or contradict them.

Total Sales: ₹{total_sales:,.2f}

Highest Sales Region:
{highest_region} - ₹{highest_region_sales:,.2f}

Highest Sales Month:
{highest_month} - ₹{highest_month_sales:,.2f}

Top Selling Product:
{highest_product} - ₹{highest_product_sales:,.2f}

Answer in simple language.
Always use Indian Rupees (₹).
"""

print("\nAI Sales Analytics Assistant is ready!")

while True:

    question = input("\nAsk your sales question (or type exit): ")

    if question.lower().strip() == "exit":
        print("Thank you!")
        break

    q = question.lower()

    # Python gives exact numerical answers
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

    print("\nAI ANSWER:")
    print(answer)
