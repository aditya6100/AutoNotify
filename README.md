# AutoNotify: Automated Sales & Inventory Monitoring

<p align="center">
  <em>A command-line tool to automatically monitor sales data, track revenue, and flag low-stock products based on custom thresholds.</em>
</p>

<p align="center">
  <img alt="Project Status" src="https://img.shields.io/badge/status-active-brightgreen">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-blue">
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white">
  <img alt="YAML" src="https://img.shields.io/badge/YAML-CB171E?logo=yaml&logoColor=white">
</p>

---

## ✨ Features

-   **Sales Data Processing**: Reads and processes sales records from a `sales_data.csv` file.
-   **Revenue Calculation**: Aggregates total revenue from all sales transactions.
-   **Low Stock Alerts**: Identifies products with inventory levels below a configurable threshold.
-   **Dynamic Configuration**: Easily manage file paths and alert thresholds via `config.yaml`.
-   **Console Reporting**: Prints a clean, easy-to-read summary of the analysis to the terminal.

## 🛠️ Tech Stack

-   **Core**: Python
-   **Configuration**: PyYAML

## 📂 Folder Structure

```
AutoNotify/
├── .gitignore
├── config.yaml
├── LICENSE
├── process_sales.py
├── README.md
├── requirements.txt
├── sales_data.csv
├── WORKFLOW_LOGIC.json
└── WORKFLOW.md
```
*   `WORKFLOW_LOGIC.json`: A JSON file that defines the conditional logic for the workflow. (Future use)

## 📸 Screenshots

*This is a command-line tool. The output is a text-based report.*

**Example Output:**
```
Total Revenue: $10389.00
Revenue is above the threshold of $5000.00.

Low Stock Alerts:
- Product 'Laptop' has low stock: 5 units remaining.
- Product 'Mouse' has low stock: 8 units remaining.
```
*(Screenshot placeholder: `/screenshots/output.png`)*

## ⚙️ Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/aditya6100/AutoNotify.git
    cd AutoNotify
    ```

2.  **Install dependencies:**
    Install the required packages from `requirements.txt`.
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure the application:**
    Open `config.yaml` to modify the settings:
    -   `sales_data_file`: Path to your sales data CSV.
    -   `revenue_threshold`: The revenue amount to monitor.
    -   `stock_threshold`: The stock level that triggers a low stock alert.
    -   `recipient_emails`: (For future use) A list of emails for notifications.

## ▶️ How to Run

Execute the main script to process the data and generate a report:

```bash
python process_sales.py
```

The script will read the `sales_data.csv` file, perform the analysis based on `config.yaml`, and print the summary directly to your console.

## 🌊 Data Flow & Architecture

The project follows a simple, linear data flow. A Mermaid diagram illustrating the conceptual workflow is included below.

```mermaid
graph TD
    A[Start: Manual Trigger] --> B{Read Config};
    B --> C[Read sales_data.csv];
    C --> D{Process Data};
    D --> E{Check Revenue > Threshold?};
    E -- Yes --> F[Log Revenue OK];
    E -- No --> G[Log Revenue Low];
    D --> H{Check Stock < Threshold?};
    H -- For Each Low Stock Item --> I[Generate Low Stock Alert];
    F & G & I --> J[Print Summary to Console];
```

## 🎯 Use Cases

-   **Automated Reporting**: Schedule the script to run periodically (e.g., using cron jobs) for daily sales and inventory reports.
-   **Small Business Monitoring**: Ideal for small e-commerce stores or retailers to keep a close eye on product performance and stock levels without complex software.
-   **Data Analysis Practice**: Serves as a great example for learning data processing and automation with Python.

## 🚀 Future Enhancements

-   **Email Notifications**: Implement email functionality to send reports and alerts to the `recipient_emails` listed in `config.yaml`.
-   **Multiple Data Sources**: Add support for other data formats like JSON or connecting to a live database.
-   **Web Dashboard**: Create a simple web interface (e.g., using Flask or Django) to display the reports visually.
-   **Error Handling**: Improve robustness with more comprehensive error handling for file I/O and data processing.

## 🤝 Contributing

Contributions are welcome! If you have suggestions for improvements, please feel free to fork the repository, make your changes, and create a pull request.

1.  **Fork the Project**
2.  **Create your Feature Branch** (`git checkout -b feature/AmazingFeature`)
3.  **Commit your Changes** (`git commit -m 'Add some AmazingFeature'`)
4.  **Push to the Branch** (`git push origin feature/AmazingFeature`)
5.  **Open a Pull Request**

## 📄 License

This project is licensed under the MIT License. See the LICENSE file for details.