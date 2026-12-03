# AI-Based Stock Market Analysis and Prediction

An AI and Machine Learning-based web application designed to analyze historical stock market data and predict stock price trends using Python.

## Project Overview

This project provides an interactive dashboard for analyzing stock market data and understanding historical price movements. It uses Python, Machine Learning, and Streamlit to present stock information through an easy-to-use interface.

## Technologies Used

- Python
- Streamlit
- Machine Learning
- Scikit-learn
- Pandas
- NumPy
- YFinance
- Plotly
- Matplotlib

## Key Features

- Stock market data analysis
- Historical stock price visualization
- Multiple stock selection
- Interactive dashboard
- Machine Learning-based price prediction
- Model performance evaluation
- Graphical representation of stock trends

## Supported Stocks

- RELIANCE
- TCS
- INFOSYS
- HDFC BANK
- SBI

## Project Structure

```text
AI-Based-Stock-Market-Analysis/
│
├── app.py
├── download_stock_data.py
├── fix_csv.py
├── requirements.txt
├── README.md
│
└── Stock_Data/
    ├── HDFC_BANK_stock_data.csv
    ├── INFOSYS_stock_data.csv
    ├── RELIANCE_stock_data.csv
    ├── SBI_stock_data.csv
    └── TCS_stock_data.csv
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/lucky07-cs/AI-Based-Stock-Market-Analysis.git
```

2. Navigate to the project directory:

```bash
cd AI-Based-Stock-Market-Analysis
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
streamlit run app.py
```

5. Open the local URL displayed in your terminal.

## Machine Learning Evaluation

The project evaluates prediction performance using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)

## Project Purpose

The main objective is to demonstrate how Machine Learning and Python can be used for historical stock market analysis and predictive modeling through an interactive dashboard.

## Disclaimer

This project is developed for educational and academic purposes. Stock market predictions are not guaranteed to be accurate and should not be considered financial advice.

## Developed By

**Lucky Kumar & Gargi Rathore**

MCA Project  
Roorkee Institute of Technology

## Project Screenshots

### Dashboard Overview
![Dashboard](screenshots/dashboard-overview.png)

### Historical Stock Price
![Historical Stock Price](screenshots/historical-stock-price.png)

### Prediction Performance
![Prediction Performance](screenshots/prediction-performance.png)
