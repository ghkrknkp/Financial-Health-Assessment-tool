# Financial Health Assessment Tool 📊

A simple MVP for analyzing SME financial data using AI-powered insights.

## Project Structure
```
financial-health-tool/
├── backend/
│   ├── venv/              # Virtual environment (created by you)
│   ├── app.py             # Flask API
│   ├── analyzer.py        # Financial calculations
│   ├── requirements.txt   # Python dependencies
│   └── .env              # API keys (add your key here!)
├── frontend/
│   └── index.html         # Web interface
└── data/
    └── sample_transactions.csv  # Sample data for testing
```

## Setup Instructions

### 1. Backend Setup

Open a terminal and navigate to the backend folder:

```bash
cd financial-health-tool/backend
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**On Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Add Your API Key

Edit the `.env` file and add your Anthropic API key:
```
ANTHROPIC_API_KEY=sk-ant-xxxxx
```

Get your API key from: https://console.anthropic.com/

### 3. Run the Backend

```bash
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
```

### 4. Open the Frontend

In a new terminal window, navigate to the frontend folder and open the HTML file:

**On Mac:**
```bash
cd financial-health-tool/frontend
open index.html
```

**On Windows:**
```bash
cd financial-health-tool/frontend
start index.html
```

**On Linux:**
```bash
cd financial-health-tool/frontend
xdg-open index.html
```

Or simply double-click `index.html` in your file explorer!

## How to Use

1. Click "Choose CSV File" and select a CSV file with your transaction data
2. The CSV should have these columns: `date`, `category`, `description`, `amount`, `type`
3. Click "Analyze Finances"
4. View your financial summary and AI-powered insights!

## CSV Format

Your CSV should look like this:

```csv
date,category,description,amount,type
2024-01-15,Revenue,Product Sales,50000,income
2024-01-20,Expense,Raw Materials,15000,expense
2024-01-25,Expense,Salaries,20000,expense
```

**Columns:**
- `date`: Transaction date (YYYY-MM-DD)
- `category`: Category name (Revenue, Salaries, Rent, etc.)
- `description`: Brief description
- `amount`: Amount in your currency
- `type`: Either "income" or "expense"

## What It Does

✅ Calculates total income, expenses, net profit, and profit margin
✅ Breaks down expenses by category
✅ Uses Claude AI to provide:
   - Financial health score
   - Strengths and risks
   - Cost optimization recommendations
   - Creditworthiness assessment

## Next Steps to Improve

Once this works, you can add:
- [ ] Excel file support (.xlsx)
- [ ] Charts and graphs
- [ ] Database to save results
- [ ] Multiple file comparison
- [ ] PDF report generation
- [ ] Industry benchmarking
- [ ] Cash flow forecasting

## Troubleshooting

**Backend won't start:**
- Make sure you activated the virtual environment
- Check if port 5000 is already in use
- Verify your API key is correct in `.env`

**Frontend can't connect:**
- Make sure the backend is running on http://localhost:5000
- Check browser console for errors (F12 or Right-click → Inspect)

**CSV upload fails:**
- Verify your CSV has the correct column names
- Make sure dates are in YYYY-MM-DD format
- Check that 'type' column only has 'income' or 'expense'

## Technology Stack

- **Backend**: Python, Flask, Pandas
- **AI**: Anthropic Claude
- **Frontend**: HTML, CSS, JavaScript
- **Future**: PostgreSQL, React, Chart.js

---

Built for the hackathon problem statement: Financial Health Assessment Tool
