# ShopAnalytics – Sales Data Analytics Dashboard

## Project Overview

ShopAnalytics is a data analytics web application developed using Python, Pandas, MySQL, and FastAPI. It processes sales data, stores information in a relational database, and generates meaningful business insights through an interactive dashboard.

The application helps analyze sales performance, product revenue, customer purchases, and overall business performance.

## Features

- **CSV Data Processing:** Upload and process sales-related CSV files.
- **Data Cleaning and Transformation:** Use Pandas to clean, merge, and transform datasets.
- **MySQL Database Integration:** Store and manage customer, product, and order information.
- **Sales Analytics:** Calculate total revenue, order counts, and quantities sold.
- **Product Analysis:** Identify product-wise sales and revenue.
- **Customer Analysis:** Analyze customer-wise purchasing behavior.
- **REST API Development:** Build API endpoints using FastAPI.
- **Interactive Dashboard:** Display sales summaries and analytical reports through a web interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Pandas | Data processing and analysis |
| MySQL | Database management |
| SQLAlchemy | Database connectivity |
| FastAPI | REST API development |
| HTML, CSS, JavaScript | Frontend development |
| Chart.js | Data visualization |
| Git & GitHub | Version control |

## Project Structure

```text
ShopAnalytics/
│
├── backend/
│   ├── analytics.py
│   ├── database.py
│   ├── init_db.py
│   ├── main.py
│   ├── models.py
│   └── processing.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── frontend/
│   └── index.html
│
├── scripts/
│   ├── load_sales_to_mysql.py
│   ├── process_files.py
│   └── sales_analysis.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/bommepallipadmalatha/ShopAnalytics.git
```

### 2. Navigate to the Project Directory

```bash
cd ShopAnalytics
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL

- Install and start MySQL Server.
- Create the `shopanalytics` database.
- Configure your database connection credentials in the `.env` file.
- Initialize the database tables using the project's database initialization script.

### 7. Run the Application

```bash
python -m uvicorn backend.main:app --reload
```

## Access the Application

**Dashboard:**

http://127.0.0.1:8000/dashboard/

**FastAPI Swagger Documentation:**

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/upload` | Upload and process sales data |
| GET | `/analytics/summary` | Retrieve overall sales summary |
| GET | `/analytics/products` | Retrieve product-wise analytics |
| GET | `/analytics/customers` | Retrieve customer-wise analytics |

## Sample Analytics Results

The application was tested with sample sales data.

| Metric | Result |
|---|---:|
| Total Orders | 5 |
| Total Revenue | ₹1,38,000 |
| Total Quantity Sold | 8 |

## Key Learning Outcomes

- Practical experience in Python-based data analytics.
- Data cleaning, merging, and transformation using Pandas.
- Relational database integration using MySQL.
- REST API development using FastAPI.
- Building an end-to-end data processing workflow.
- Connecting backend analytics with a frontend dashboard.
- Managing project code using Git and GitHub.

## Future Enhancements

- Deploy the application to a cloud platform.
- Add advanced sales forecasting.
- Implement user authentication and role-based access.
- Add date-wise and region-wise sales analysis.
- Improve dashboard visualizations and reporting.

## Author

**Bommepalli Sri Harika Padma Latha**

GitHub: https://github.com/bommepallipadmalatha

---

*ShopAnalytics – Transforming sales data into meaningful business insights.*
