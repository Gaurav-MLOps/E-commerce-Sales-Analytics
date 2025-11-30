# E-commerce Sales Analytics

This project analyzes real-style e-commerce datasets (orders, customers, products, returns) to uncover business insights such as best-selling products, repeat buyers, revenue trends, and the impact of returns.  
It includes both a **Jupyter Notebook** for exploratory analysis and a **PyQt5 Desktop Dashboard** for interactive visualization.

---

## Project Structure

```
E-commerce Sales Analytics/
│
├── Ecommerce_Sales_Analytics.ipynb      # Full Jupyter notebook
├── ecommerce_dashboard.py               # PyQt5 analytics dashboard
│
├── orders.csv                           # Orders dataset
├── customers.csv                        # Customers dataset
├── products.csv                         # Products dataset
├── returns.csv                          # Returns dataset
│
├── README.md                            # Project documentation
```

---

## Features

### 1. Jupyter Notebook (Data Science)
- Data cleaning & preprocessing  
- Product-level analytics  
- Best-selling items (quantity & revenue)  
- Customer segmentation (repeat buyers vs new customers)  
- Monthly revenue trends  
- Return analysis  
- Moving average forecasting  

### 2. PyQt5 Dashboard (Interactive Application)
- Monthly revenue trend plot  
- Top 5 products by revenue  
- Customer segments (New, Occasional, Regular, Loyal)  
- Returns impact summary  
- Forecast using moving averages  
- Modern, styled GUI  

---

## Dataset Details

### orders.csv
```
order_id,order_date,customer_id,product_id,quantity,unit_price,discount,order_status
...
```

### customers.csv
```
customer_id,customer_name,city,state,signup_date
...
```

### products.csv
```
product_id,product_name,category
...
```

### returns.csv
```
return_id,order_id,return_date,reason
...
```

These files must be in the same folder as the notebook and PyQt5 script.

---

## Installation

Install required libraries:

```
pip install pandas matplotlib pyqt5 numpy
```

---

## Running the Jupyter Notebook

Launch Jupyter:

```
jupyter notebook
```

Open:

```
Ecommerce_Sales_Analytics.ipynb
```

Run all cells.

---

## Running the PyQt5 Dashboard

Inside the project folder:

```
python ecommerce_dashboard.py
```

A dashboard window will open with analysis buttons.

---

## What You Learn From This Project

- Practical data analysis for business insights  
- GUI application development with PyQt5  
- Building end-to-end analytics pipelines  
- Time-series trend analysis  
- Forecasting with moving averages  
- Project structuring for GitHub  

---

## Future Improvements

- Add category-wise dashboards  
- Add city/state heatmaps  
- Add embedded plots in PyQt (no pop-ups)  
- Add inventory prediction  
- Add SQL database backend  

---

## Author

**Gaurav Singh**