import sys
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton,
    QLabel, QMessageBox
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

try:
    orders = pd.read_csv("orders.csv")
    customers = pd.read_csv("customers.csv")
    returns = pd.read_csv("returns.csv")
    products = pd.read_csv("products.csv")
except FileNotFoundError as e:
    print("Error loading CSV files:", e)
    orders = customers = returns = products = None

if orders is not None:
    orders["order_date"] = pd.to_datetime(orders["order_date"])
    returns["return_date"] = pd.to_datetime(returns["return_date"])

    orders["gross_sales"] = orders["quantity"] * orders["unit_price"]
    orders["net_sales"] = orders["gross_sales"] * (1 - orders["discount"].fillna(0))

    orders = orders.merge(
        returns[["order_id"]].assign(is_returned=True),
        on="order_id",
        how="left"
    )
    orders["is_returned"] = orders["is_returned"].fillna(False)

    orders = orders.merge(products, on="product_id", how="left")

    orders["month"] = orders["order_date"].dt.to_period("M")


class EcommerceDashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("E-commerce Sales Analytics Dashboard")
        self.setGeometry(200, 200, 600, 500)

        self.setStyleSheet("""
            QWidget {
                background-color: #f5f5f5;
            }
            QPushButton {
                background-color: #1976D2;
                color: white;
                font-size: 15px;
                padding: 10px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #1565C0;
            }
            QLabel {
                color: #222222;
            }
        """)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignTop)

        title = QLabel("E-commerce Sales Analytics")
        title.setFont(QFont("Arial", 22, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        layout.addSpacing(15)

        btn_monthly_rev = QPushButton("Monthly Revenue Trend")
        btn_monthly_rev.clicked.connect(self.show_monthly_revenue)
        layout.addWidget(btn_monthly_rev)

        btn_top_products = QPushButton("Top Products by Revenue")
        btn_top_products.clicked.connect(self.show_top_products)
        layout.addWidget(btn_top_products)

        btn_customer_segments = QPushButton("Customer Segments (Repeat Buyers)")
        btn_customer_segments.clicked.connect(self.show_customer_segments)
        layout.addWidget(btn_customer_segments)

        btn_returns = QPushButton("Returns Impact on Revenue")
        btn_returns.clicked.connect(self.show_returns_impact)
        layout.addWidget(btn_returns)

        btn_forecast = QPushButton("Revenue Forecast (Moving Average)")
        btn_forecast.clicked.connect(self.show_forecast)
        layout.addWidget(btn_forecast)

        self.setLayout(layout)

    def check_data(self):
        if orders is None:
            QMessageBox.warning(
                self,
                "Error",
                "CSV files not found. Please keep orders.csv, customers.csv, returns.csv, products.csv in the same folder."
            )
            return False
        return True

    def show_monthly_revenue(self):
        if not self.check_data():
            return

        monthly_rev = (
            orders[orders["order_status"] == "Completed"]
            .groupby("month")["net_sales"]
            .sum()
            .sort_index()
            .to_timestamp()
        )

        plt.figure(figsize=(8, 4))
        monthly_rev.plot(marker="o")
        plt.title("Monthly Revenue")
        plt.xlabel("Month")
        plt.ylabel("Net Revenue")
        plt.grid(True)
        plt.tight_layout()
        plt.show()

    def show_top_products(self):
        if not self.check_data():
            return

        top_products = (
            orders[orders["order_status"] == "Completed"]
            .groupby(["product_id", "product_name"])["net_sales"]
            .sum()
            .sort_values(ascending=False)
            .head(5)
        )

        plt.figure(figsize=(8, 4))
        top_products.plot(kind="bar")
        plt.title("Top 5 Products by Revenue")
        plt.xlabel("Product")
        plt.ylabel("Net Revenue")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        plt.show()

    def show_customer_segments(self):
        if not self.check_data():
            return

        customer_orders = (
            orders[orders["order_status"] == "Completed"]
            .groupby("customer_id")["order_id"]
            .nunique()
        )

        segments = pd.cut(
            customer_orders,
            bins=[0, 1, 3, 10, np.inf],
            labels=["New (1 order)", "Occasional (2–3)", "Regular (4–10)", "Loyal (10+)"]
        )

        segment_counts = segments.value_counts().sort_index()

        plt.figure(figsize=(6, 4))
        segment_counts.plot(kind="bar")
        plt.title("Customer Segments by Number of Orders")
        plt.xlabel("Segment")
        plt.ylabel("Number of Customers")
        plt.xticks(rotation=15)
        plt.tight_layout()
        plt.show()

    def show_returns_impact(self):
        if not self.check_data():
            return

        completed = orders[orders["order_status"] == "Completed"]
        returned = orders[orders["order_status"] == "Returned"]

        total_rev = completed["net_sales"].sum()
        returned_rev = returned["net_sales"].sum()

        msg = (
            f"Total completed revenue: {total_rev:.2f}\n"
            f"Returned revenue (if counted): {returned_rev:.2f}\n"
            f"Return count: {returned.shape[0]} out of {orders.shape[0]} orders "
            f"({returned.shape[0] / orders.shape[0] * 100:.2f}%)"
        )

        QMessageBox.information(self, "Returns Impact", msg)

    def show_forecast(self):
        if not self.check_data():
            return

        monthly_rev = (
            orders[orders["order_status"] == "Completed"]
            .groupby("month")["net_sales"]
            .sum()
            .sort_index()
            .to_timestamp()
        )

        ma_window = 3
        monthly_rev_ma = monthly_rev.rolling(window=ma_window).mean()

        plt.figure(figsize=(8, 4))
        monthly_rev.plot(marker="o", label="Actual")
        monthly_rev_ma.plot(marker="o", label=f"{ma_window}-Month MA")
        plt.title("Monthly Revenue with Moving Average Forecast")
        plt.xlabel("Month")
        plt.ylabel("Net Revenue")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.show()

        next_month_forecast = monthly_rev_ma.iloc[-1]
        QMessageBox.information(
            self,
            "Forecast",
            f"Next month revenue forecast (naive MA): {next_month_forecast:.2f}"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = EcommerceDashboard()
    window.show()
    sys.exit(app.exec_())