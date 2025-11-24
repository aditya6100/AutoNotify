# AutoNotify Workflow Diagram

This document provides a visual representation of the AutoNotify workflow using a Mermaid.js flowchart.

## Flowchart

The diagram below illustrates the logic from the daily trigger to the final notification.

```mermaid
flowchart TD
    A[Start: Daily Schedule] --> B{Read Sales Data};
    B --> C{Process Data: Calculate Revenue & Check Stock};
    C --> D{Is Revenue < Threshold OR Any Stock < Threshold?};
    
    subgraph "Evaluation"
        D;
    end

    D -- Yes --> E[Generate Summary Report];
    D -- No --> F[End Workflow];
    
    E --> G{Send Email Notification to Stakeholders};
    G --> H[End Workflow];

    style A fill:#9f7aea,stroke:#333,stroke-width:2px,color:#fff
    style F fill:#48bb78,stroke:#333,stroke-width:2px,color:#fff
    style H fill:#48bb78,stroke:#333,stroke-width:2px,color:#fff
    style G fill:#f56565,stroke:#333,stroke-width:2px,color:#fff
    style D fill:#f6e05e,stroke:#333,stroke-width:2px,color:#333
```

## Explanation of Steps

1.  **Start (Daily Schedule):** The workflow is initiated automatically at a fixed time each day.
2.  **Read Sales Data:** The system connects to a data source (like a CSV file, database, or API) to fetch the latest sales records.
3.  **Process Data:** Core logic is executed to:
    *   Sum the total revenue from all sales.
    *   Check the current stock level for each product mentioned in the sales data.
4.  **Conditional Check:** This is the main decision point. The system evaluates the results from the processing step against the thresholds defined in `config.yaml`. It proceeds if either the revenue is too low or if any product's stock is insufficient.
5.  **Generate Summary Report:** If a condition is met, a formatted report is created. This report includes the calculated total revenue and a list of all products that are below the stock threshold.
6.  **Send Email Notification:** The generated report is embedded in an email and sent to the list of recipients defined in `config.yaml`.
7.  **End Workflow:** The process concludes.
