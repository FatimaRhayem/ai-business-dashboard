import pandas as pd 
import matplotlib.pyplot as plt

def load_data():
    df = pd.read_csv(
        "OnlineRetail.csv",
        encoding="ISO-8859-1"
    )
    return df

def inspect_data(df):
    print(df.head())
    print(df.info())
    print(df.isnull().sum())
    
    
def clean_data(df):
    # Remove missing values
    df = df.dropna()

    # Remove canceled invoices
    df = df[~df["InvoiceNo"].astype(str).str.contains("C")]

    # Keep only positive quantity
    df = df[df["Quantity"] > 0]

    # Keep only positive unit prices
    df = df[df["UnitPrice"] > 0]

    # Create revenue column
    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

    return df

def get_kpis(df):
    total_revenue = df["TotalPrice"].sum()
    total_orders = df["InvoiceNo"].nunique()
    total_customers = df["CustomerID"].nunique()
    avg_order_value = total_revenue / total_orders if total_orders != 0 else 0

    return total_revenue, total_orders, total_customers, avg_order_value

def top_products(df):
    return (
        df.groupby("Description")["TotalPrice"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

def top_countries(df):
    return (
        df.groupby("Country")["TotalPrice"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )
    
def daily_revenue(df):
     
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    return (
        df.groupby(df["InvoiceDate"].dt.date)["TotalPrice"]
        .sum()
    )
    
def ai_insight(question, df):
    q = question.lower()

    if "revenue" in q:
        return f"Total revenue is ${df['TotalPrice'].sum():,.2f}."

    if "top product" in q or "best product" in q:
        return top_products(df).to_string()

    if "country" in q:
        return top_countries(df).to_string()

    if "customers" in q:
        return df.groupby("CustomerID")["TotalPrice"].sum().sort_values(ascending=False).head(10).to_string()

    return "Try asking about revenue, top product, country, or customers."
    
   