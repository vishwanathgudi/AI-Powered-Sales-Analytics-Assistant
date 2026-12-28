# AI-Powered Sales Analytics Assistant

An interactive sales analytics dashboard built with **Python, Pandas, Streamlit, and Ollama (Llama 3.2 3B)**. The application reads sales records from an Excel workbook, calculates key metrics with Python, displays charts in a Streamlit dashboard, and uses a locally running language model to respond to open-ended sales questions.

## Project objective

The goal is to make sales data easier to explore by combining reliable Python calculations with a conversational AI interface.

## Features

- Reads the `Sales Data` worksheet from an Excel workbook.
- Displays total sales, order count, and total quantity.
- Visualizes sales by region, month, and product.
- Provides a preview of the source dataset.
- Answers common numerical questions directly with Python.
- Sends other sales-related questions to a local Ollama model for natural-language explanations.

## Technology stack

| Technology | Purpose |
|---|---|
| Microsoft Excel | Source sales dataset |
| Python | Application logic and calculations |
| Pandas | Data loading, grouping, and aggregation |
| Streamlit | Interactive browser-based dashboard |
| Ollama | Local model runtime |
| Llama 3.2 (3B) | Natural-language sales explanations |

## Repository structure

```text
AI-Powered-Sales-Analytics-Assistant/
├── app.py
├── ai_sales_assistant.py
├── check_sales_data.py
├── Sales_Data_500_Simple.xlsx
├── README.md
└── Reports/
    ├── AI_Powered_Sales_Analytics_Project_Documentation.pdf
    └── Executive_Report_AI_Powered_Sales_Analytics.pdf
```

## Dataset

The sample workbook contains **500 sales records** and the following fields:

`Order_ID`, `Order_Date`, `Region`, `Product`, `Category`, `Quantity`, `Unit_Price`, `Discount`, `Sales_Amount`, `Payment_Method`, `Order_Status`, and `Month`.

The prepared dataset validation script reported 500 rows, 12 columns, no missing values, and no duplicate records. Revalidate any replacement dataset before relying on the results.

## Key results from this sample dataset

| Metric | Result |
|---|---:|
| Total sales | INR 23,626,426.37 |
| Number of orders | 500 |
| Total quantity | 2,304 |
| Highest-sales region | West — INR 7,072,832.09 |
| Lowest-sales region | East — INR 3,859,156.24 |
| Highest-sales month | December — INR 3,390,853.10 |
| Lowest-sales month | February — INR 791,505.60 |
| Top-selling product | Laptop — INR 8,636,734.93 |

These are findings from the included sample workbook, not predictions or universal business conclusions.

## How the application works

1. Pandas loads the Excel worksheet.
2. Python calculates totals and groups sales by region, month, and product.
3. Streamlit displays KPI metrics, charts, and a data preview.
4. Python handles selected numerical questions using deterministic calculations.
5. Other questions are sent to Ollama with a sales summary as context.

**Why use a hybrid approach?** Language models can misread or incorrectly compare figures. Python is used for exact calculations; the language model is used for natural-language explanations. Always validate AI-generated interpretations against the source data.

## Requirements

- Python installed on your computer.
- Git (if you want to clone this repository).
- Ollama installed locally.
- The Ollama model `llama3.2:3b`.
- Python packages: `pandas`, `openpyxl`, `streamlit`, and `ollama`.

## Setup and run

### 1. Get the project files

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd AI-Powered-Sales-Analytics-Assistant
```

Or download the repository ZIP and extract it.

### 2. Install Python dependencies

```bash
py -m pip install pandas openpyxl streamlit ollama
```

### 3. Prepare Ollama

Install Ollama, then download the model:

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running locally before using the AI question feature.

### 4. Check the Excel workbook

Keep `Sales_Data_500_Simple.xlsx` in the same project folder as `app.py`. The app expects a worksheet named `Sales Data`.

### 5. Start the dashboard

```bash
py -m streamlit run app.py
```

Open the local URL shown in the terminal (usually `http://localhost:8501`).

To run the terminal-based assistant instead:

```bash
py ai_sales_assistant.py
```

## Reports

Project documentation and the executive report are stored in the `Reports/` folder in this repository.

## Limitations and future improvements

- The current numerical question handler supports a defined set of common question patterns; it is not a general-purpose natural-language query engine.
- Ollama responses may take time depending on the computer and local model performance.
- AI-generated explanations can contain mistakes; verify important conclusions with Python calculations.
- Future enhancements could include region/product/date filters, stronger input validation, downloadable summaries, and broader deterministic question support.

## Author

Add your name, LinkedIn profile, and contact details here if you want them displayed publicly.

---
*Built as a Data Analyst portfolio project.*
