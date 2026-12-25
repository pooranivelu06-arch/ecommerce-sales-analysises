import pandas as pd

orders = pd.read_csv("olist_orders_dataset.csv")
order_items = pd.read_csv("olist_order_items_dataset.csv")
products = pd.read_csv("olist_products_dataset.csv")
customers = pd.read_csv("olist_customers_dataset.csv")

# Merge orders and order items
sales_data = pd.merge(
    orders,
    order_items,
    on="order_id",
    how="inner"
)

# Merge product details
sales_data = pd.merge(
    sales_data,
    products,
    on="product_id",
    how="left"
)

# Merge customer details
sales_data = pd.merge(
    sales_data,
    customers,
    on="customer_id",
    how="left"
)

print("Datasets Merged Successfully!")
print("Final Dataset Shape:", sales_data.shape)

print("\nFinal Dataset Preview:")
print(sales_data.head())

# Total Revenue
total_revenue = sales_data["price"].sum()

# Total Orders
total_orders = sales_data["order_id"].nunique()

# Total Products Sold
total_products = sales_data["order_item_id"].count()

# Average Order Value
average_order_value = total_revenue / total_orders

print("\n===== SALES SUMMARY =====")
print("Total Revenue: R$", round(total_revenue, 2))
print("Total Orders:", total_orders)
print("Total Products Sold:", total_products)
print("Average Order Value: R$", round(average_order_value, 2))

# Convert order date into datetime
sales_data["order_purchase_timestamp"] = pd.to_datetime(
    sales_data["order_purchase_timestamp"]
)

# Extract month
sales_data["Month"] = sales_data[
    "order_purchase_timestamp"
].dt.to_period("M")

# Monthly Revenue
monthly_revenue = sales_data.groupby("Month")["price"].sum()

print("\n===== MONTHLY REVENUE =====")
print(monthly_revenue)

# Top 10 Product Categories

category_sales = sales_data.groupby(
    "product_category_name"
)["order_id"].count().sort_values(ascending=False)

print("\n===== TOP 10 PRODUCT CATEGORIES =====")
print(category_sales.head(10))

# Customer State Analysis

state_sales = sales_data.groupby(
    "customer_state"
).agg(
    Total_Orders=("order_id", "nunique"),
    Total_Revenue=("price", "sum")
).sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\n===== CUSTOMER STATE ANALYSIS =====")
print(state_sales.head(10))

import matplotlib.pyplot as plt

# Monthly Revenue Chart
monthly_revenue.plot(
    kind="line",
    figsize=(12, 6),
    marker="o",
    title="Monthly Revenue Trend"
)

plt.xlabel("Month")
plt.ylabel("Revenue (R$)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("monthly_revenue.png")
plt.show()

# Top 10 Categories Chart

top_categories = category_sales.head(10)

plt.figure(figsize=(12, 6))

top_categories.sort_values().plot(
    kind="barh",
    color="skyblue"
)

plt.title("Top 10 Best-Selling Product Categories")
plt.xlabel("Number of Orders")
plt.ylabel("Product Category")

plt.tight_layout()
plt.savefig("top_categories.png")
plt.show()

payments = pd.read_csv("olist_order_payments_dataset.csv")

payment_analysis = payments.groupby(
    "payment_type"
)["payment_value"].sum().sort_values(ascending=False)

print("\n===== PAYMENT METHOD ANALYSIS =====")
print(payment_analysis)

# Payment Chart
plt.figure(figsize=(8, 5))

payment_analysis.plot(
    kind="bar",
    color="skyblue"
)

plt.title("Revenue by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Payment Value (R$)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("payment_analysis.png")
plt.show()

reviews = pd.read_csv("olist_order_reviews_dataset.csv")

# Rating Analysis
rating_counts = reviews["review_score"].value_counts().sort_index()

print("\n===== CUSTOMER REVIEW ANALYSIS =====")
print("Average Rating:", reviews["review_score"].mean())
print("\nRating Distribution:")
print(rating_counts)

# Rating Chart
plt.figure(figsize=(8, 5))

rating_counts.plot(kind="bar", color="orange")

plt.title("Customer Review Ratings")
plt.xlabel("Rating (1 to 5)")
plt.ylabel("Number of Reviews")

plt.tight_layout()
plt.savefig("customer_reviews.png")
plt.show()

# Export Analysis Results

sales_data.to_csv("merged_sales_data.csv", index=False)

monthly_revenue.to_csv("monthly_revenue_summary.csv")

category_sales.to_csv("category_sales_summary.csv")

state_sales.to_csv("state_sales_summary.csv")

payment_analysis.to_csv("payment_analysis_summary.csv")

rating_counts.to_csv("customer_ratings_summary.csv")

print("\nAll Analysis Results Exported Successfully!")