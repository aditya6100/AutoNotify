# AutoNotify/process_sales.py

import csv
import yaml
from typing import List, Dict, Any

def load_config(config_path: str) -> Dict[str, Any]:
    """Loads configuration from a YAML file."""
    print("Loading configuration...")
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    print(f"Configuration loaded: {config}")
    return config

def read_sales_data(file_path: str) -> List[Dict[str, str]]:
    """Reads sales data from a CSV file."""
    print(f"Reading sales data from {file_path}...")
    with open(file_path, mode='r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        data = [row for row in reader]
    print(f"Found {len(data)} sales records.")
    return data

def process_data(sales_data: List[Dict[str, str]], stock_threshold: int) -> (float, List[Dict[str, Any]]):
    """
    Calculates total revenue and identifies low-stock products.

    Args:
        sales_data: A list of sales records (dictionaries).
        stock_threshold: The stock level below which a product is considered "low stock".

    Returns:
        A tuple containing:
        - total_revenue (float)
        - low_stock_products (list of dictionaries)
    """
    print("Processing sales data...")
    total_revenue = 0.0
    low_stock_products = []
    processed_products = set()

    for record in sales_data:
        try:
            price = float(record['Price'])
            quantity_sold = int(record['QuantitySold'])
            stock_level = int(record['StockLevel'])
            product_id = record['ProductID']

            # Calculate revenue from this transaction
            total_revenue += price * quantity_sold

            # Check for low stock (only once per product)
            if product_id not in processed_products:
                if stock_level < stock_threshold:
                    low_stock_products.append({
                        'ProductID': product_id,
                        'ProductName': record['ProductName'],
                        'StockLevel': stock_level
                    })
                processed_products.add(product_id)
        except (ValueError, KeyError) as e:
            print(f"Warning: Skipping malformed record: {record}. Error: {e}")
            continue

    print("Data processing complete.")
    return total_revenue, low_stock_products

def generate_summary(total_revenue: float, revenue_threshold: float, low_stock_products: List[Dict[str, Any]], stock_threshold: int) -> str:
    """Generates a summary report based on the processed data."""
    print("Generating summary report...")
    summary = []
    revenue_alert = total_revenue < revenue_threshold
    stock_alert = bool(low_stock_products)

    summary.append("--- Daily Sales & Stock Summary ---")
    summary.append(f"Total Revenue: ${total_revenue:, .2f}")

    if revenue_alert:
        summary.append(f"** ALERT: Revenue is BELOW the threshold of ${revenue_threshold:,.2f} **")
    else:
        summary.append(f"Status: Revenue is above the threshold of ${revenue_threshold:,.2f}.")

    summary.append("\n--- Inventory Status ---")
    if stock_alert:
        summary.append(f"** ALERT: The following products are below the stock threshold of {stock_threshold} units **")
        for product in low_stock_products:
            summary.append(
                f"  - Product: {product['ProductName']} (ID: {product['ProductID']}) - "
                f"Stock Level: {product['StockLevel']} units"
            )
    else:
        summary.append("Status: All product stock levels are sufficient.")

    summary.append("\n--- End of Report ---")
    return "\n".join(summary)


def main():
    """Main function to run the data processing and reporting."""
    try:
        config = load_config('config.yaml')
        revenue_threshold = float(config['revenue_threshold'])
        stock_threshold = int(config['stock_threshold'])
        sales_data_file = config['sales_data_file']

        sales_data = read_sales_data(sales_data_file)
        if not sales_data:
            print("No sales data found. Exiting.")
            return

        total_revenue, low_stock_products = process_data(sales_data, stock_threshold)

        summary_report = generate_summary(total_revenue, revenue_threshold, low_stock_products, stock_threshold)

        print("\n" + "="*50)
        print(summary_report)
        print("="*50 + "\n")

    except FileNotFoundError as e:
        print(f"Error: {e}. Please ensure config.yaml and the sales data file exist.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
