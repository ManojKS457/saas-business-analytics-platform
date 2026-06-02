# Sample Excel File Structures

Use these templates to prepare your Excel files for the SaaS Analytics platform.

## 1. SaaS Revenue & Customer Data (Recommended)

```
Date         | Customer_ID | Company_Name | Revenue | Plan_Type      | MRR    | ARR     | Status
2024-01-01   | CUST001     | Acme Inc     | 5000    | Premium        | 5000   | 60000   | Active
2024-01-02   | CUST002     | Tech Corp    | 7500    | Enterprise     | 7500   | 90000   | Active
2024-01-03   | CUST001     | Acme Inc     | 5000    | Premium        | 5000   | 60000   | Active
2024-01-04   | CUST003     | StartUp LLC  | 2000    | Starter        | 2000   | 24000   | Churned
2024-02-01   | CUST001     | Acme Inc     | 5000    | Premium        | 5000   | 60000   | Active
2024-02-01   | CUST004     | Global Ltd   | 10000   | Enterprise     | 10000  | 120000  | Active
```

**Auto-Detected:**
- Revenue Column: "Revenue" or "MRR" or "ARR"
- Customer Column: "Customer_ID" or "Company_Name"
- Churn Status: "Status" column with "Churned" values

---

## 2. Simple Sales Data

```
Date       | Sales  | Units_Sold | Region
2024-01-01 | 15000  | 50         | North
2024-01-02 | 22000  | 75         | South
2024-01-03 | 18500  | 60         | East
2024-01-04 | 25000  | 85         | West
2024-01-05 | 19000  | 65         | North
```

**Use This For:** Simple revenue tracking

---

## 3. Customer Churn Analysis

```
CustomerID | Tenure_Months | Monthly_Charges | Contract_Type | Internet_Service | Churn_Status
CUST001    | 24            | 65.50          | Month-to-month| Fiber            | No
CUST002    | 2             | 29.85          | Month-to-month| DSL              | Yes
CUST003    | 60            | 105.00         | Two year      | Fiber            | No
CUST004    | 1             | 45.00          | Month-to-month| Fiber            | Yes
CUST005    | 48            | 75.00          | One year      | DSL              | No
```

**Use This For:** Churn prediction and analysis

---

## 4. Product Performance Data

```
Product_Name      | Release_Date | Units_Sold | Revenue   | Customer_Count | Rating
Premium Suite     | 2023-06-15   | 1250       | 375000    | 125            | 4.8
Starter Pack      | 2023-09-20   | 5000       | 150000    | 500            | 4.2
Enterprise Pro    | 2024-01-10   | 380        | 760000    | 38             | 4.9
Basic Tools       | 2024-02-05   | 2100       | 105000    | 210            | 3.9
Advanced Suite    | 2024-03-01   | 850        | 425000    | 85             | 4.7
```

**Use This For:** Product analytics and performance comparison

---

## 5. Customer Lifetime Value (CLV) Analysis

```
Customer | Acquisition_Date | Total_Revenue | Payment_Count | Avg_Payment | Account_Age_Days | Status
CUST001  | 2022-01-15      | 45000         | 24            | 1875        | 750              | Active
CUST002  | 2022-06-20      | 89000         | 18            | 4944        | 595              | Active
CUST003  | 2022-11-10      | 12500         | 5             | 2500        | 480              | Inactive
CUST004  | 2023-03-05      | 78000         | 12            | 6500        | 450              | Active
CUST005  | 2023-08-12      | 23000         | 8             | 2875        | 265              | Active
```

**Use This For:** Customer value analysis and retention metrics

---

## 6. Time Series Sales Data (Monthly)

```
Month        | Revenue | Expenses | Profit | Customer_Count | Churn_Count | New_Customers
2023-01-01   | 50000   | 30000    | 20000  | 100            | 3           | 12
2023-02-01   | 55000   | 32000    | 23000  | 109            | 2           | 13
2023-03-01   | 58000   | 33000    | 25000  | 120            | 4           | 15
2023-04-01   | 62000   | 35000    | 27000  | 131            | 3           | 14
2023-05-01   | 68000   | 38000    | 30000  | 142            | 5           | 16
```

**Use This For:** Trend analysis over time

---

## 7. Multi-Product Revenue Analysis

```
Date       | Product_A | Product_B | Product_C | Total_Revenue | Market_Share_A | Market_Share_B | Market_Share_C
2024-01-01 | 25000     | 15000     | 10000     | 50000         | 50%            | 30%            | 20%
2024-02-01 | 28000     | 18000     | 12000     | 58000         | 48%            | 31%            | 21%
2024-03-01 | 31000     | 20000     | 14000     | 65000         | 48%            | 31%            | 22%
2024-04-01 | 35000     | 22000     | 15000     | 72000         | 49%            | 31%            | 21%
```

**Use This For:** Product mix analysis and portfolio tracking

---

## Best Practices for Excel Files 📋

### Column Names
✅ **Good:**
- Revenue, Sales, Amount
- Customer_ID, Customer, Company
- Date, Order_Date, Transaction_Date
- Status, Churn_Status, Active

❌ **Avoid:**
- "Rev", "$ Amount", "Cust ID"
- Spaces only: "Revenue " (trailing space)
- Special characters: "Revenue$", "Sales*"

### Data Types
✅ **Numbers:** 1000, 1000.50, -500
✅ **Dates:** 2024-01-01, 1/1/2024
✅ **Text:** "Active", "Premium", "North"

❌ **Avoid:** "$1,000" (remove currency symbols), "1.000" (comma as thousands separator)

### File Size
- Recommended: < 50 MB
- Maximum: < 100 MB
- For larger datasets: split into multiple files

### Row Count
- Recommended: 100-100,000 rows
- Minimum: 10 rows (for meaningful analysis)
- Maximum: Limited by memory (typically 1M+ rows)

### Consistency
- Keep column names consistent
- Use same data types in each column
- Remove or handle missing values
- Avoid merged cells

---

## Pro Tips 🎯

1. **Date Formatting:** Use YYYY-MM-DD format (2024-01-15)
2. **Numeric Precision:** Keep 2 decimal places for currency (1000.50)
3. **No Headers Row:** System expects headers in the first row
4. **One Sheet:** Upload single-sheet files (export specific sheet)
5. **Export Date:** Remove Excel metadata before sharing

---

## Export Instructions 📤

### From Google Sheets
1. File → Download → Microsoft Excel (.xlsx)

### From CSV
1. Open in Excel
2. File → Save As → Excel Workbook (.xlsx)

### From Other Systems
1. Export as CSV
2. Open in Excel
3. Save as .xlsx

---

Ready to upload? Go to **Upload & Analyze** section in the app! 📊
