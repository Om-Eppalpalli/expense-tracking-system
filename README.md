# Expense Management System

A full-stack expense tracking and analytics application built with FastAPI (backend) and Streamlit (frontend), featuring comprehensive expense management, category-wise analytics, and month-wise trend analysis.

## Features

### 1. Add/Update Expenses

- **Date-based expense entry**: Select any date and add up to 5 expenses for that day
- **Multiple categories**: Rent, Food, Shopping, Entertainment, Others
- **Smart form population**: Automatically loads existing expenses when you select a date
- **Notes support**: Add custom notes to each expense for better tracking
- **Live summary**: Real-time display of total expenses and count for the selected date
- **Bulk update**: Update or delete all expenses for a specific date in one operation

### 2. Category Analytics

- **Flexible date range**: Analyze expenses between any two dates
- **Category breakdown**: View total spending by category with percentage distribution
- **Visual charts**: Interactive bar charts showing expense distribution
- **Summary metrics**:
  - Total expenses for the period
  - Number of active categories
  - Top spending category
- **Detailed tables**: Formatted currency display with percentages

### 3. Monthly Analytics

- **Year-at-a-glance**: View all 12 months of the current year
- **Comprehensive metrics**:
  - Total yearly expenses
  - Monthly average spending
  - Highest spending month
  - Peak amount
- **Trend visualization**: Bar chart showing monthly spending patterns
- **Smart insights**: Automatic analysis of spending patterns
- **Includes empty months**: Shows all months even if no expenses recorded

## Technology Stack

### Backend

- **FastAPI**: High-performance REST API framework
- **MySQL**: Relational database with recursive CTEs for monthwise queries
- **Pydantic**: Data validation and serialization
- **mysql-connector-python**: Database connectivity
- **Python logging**: Comprehensive logging with file and console handlers
- **Context managers**: Safe database connection handling

### Frontend

- **Streamlit**: Interactive web application framework
- **Pandas**: Data manipulation and analysis
- **Requests**: HTTP client for API communication
- **Custom CSS**: Professional styling with metrics, cards, and animations

### Testing

- **Pytest**: Unit testing framework
- **pytest-mock**: Mocking for database operations

## Project Structure

```
project_resources/
├── frontend/
│   ├── app.py                    # Main Streamlit application
│   ├── add_update_ui.py          # Add/Update expenses tab
│   ├── analytics_ui.py           # Category analytics tab
│   └── monthly_analytics_ui.py   # Monthly analytics tab
├── backend/
│   ├── server.py                 # FastAPI application with endpoints
│   ├── db_helper.py              # Database operations and queries
│   └── logging_setup.py          # Logging configuration
├── tests/
│   ├── conftest.py               # Pytest fixtures
│   ├── test_db_helper.py         # Database function tests
│   └── test_server.py            # API endpoint tests
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## Database Schema

Create a MySQL database with the following schema:

```sql
CREATE DATABASE codebasics_expense_manager;

USE codebasics_expense_manager;

CREATE TABLE expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    expense_date DATE NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    category VARCHAR(50) NOT NULL,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_expense_date (expense_date),
    INDEX idx_category (category)
);
```

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- MySQL Server 5.7 or higher
- Virtual environment (recommended)

### 1. Database Setup

```bash
# Login to MySQL
mysql -u root -p

# Run the schema creation commands above
# Update database credentials in backend/db_helper.py if needed
```

### 2. Install Dependencies

```bash
# Navigate to project directory
cd project_resources

# Install required packages
pip install -r requirements.txt
```

Required packages:

- fastapi
- uvicorn
- streamlit
- pandas
- mysql-connector-python
- pydantic
- requests
- pytest
- pytest-mock

### 3. Configure Database Connection

Update the database credentials in [backend/db_helper.py](backend/db_helper.py) if your MySQL configuration differs:

```python
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  # Update with your MySQL password
    database="codebasics_expense_manager"
)
```

### 4. Run the Application

**Terminal 1 - Start FastAPI Backend:**

```bash
cd backend
uvicorn server:app --reload
```

The API will be available at `http://localhost:8000`

**Terminal 2 - Start Streamlit Frontend:**

```bash
cd frontend
streamlit run app.py
```

The UI will open automatically in your browser at `http://localhost:8501`

### 5. Run Tests (Optional)

```bash
# From project root directory
pytest tests/ -v
```

## API Endpoints

### GET `/expenses/{expense_date}`

Fetch all expenses for a specific date.

**Response:**

```json
[
  {
    "amount": 100.5,
    "category": "Food",
    "notes": "Lunch at restaurant"
  }
]
```

### POST `/expenses/{expense_date}`

Add or update expenses for a specific date (replaces all existing expenses for that date).

**Request:**

```json
{
  "expenses": [
    {
      "amount": 100.5,
      "category": "Food",
      "notes": "Lunch"
    }
  ]
}
```

### POST `/analytics/`

Get category-wise expense summary for a date range.

**Request:**

```json
{
  "start_date": "2024-01-01",
  "end_date": "2024-01-31"
}
```

**Response:**

```json
{
  "Food": {
    "total": 5000.0,
    "percentage": 45.5
  },
  "Rent": {
    "total": 3000.0,
    "percentage": 27.3
  }
}
```

### POST `/analytics/monthwise`

Get month-wise expense summary for the current year (all 12 months).

**Response:**

```json
{
  "Jan-25": {
    "total": 15000.0,
    "percentage": 25.5
  },
  "Feb-25": {
    "total": 0.0,
    "percentage": 0.0
  }
}
```

## Key Features & Implementation Details

### Smart Form State Management

The application uses date-based form keys to ensure proper re-rendering when switching between dates:

```python
form_key = f"expense_form_{selected_date}"
```

### Bulk Update Pattern

When updating expenses for a date, the system:

1. Deletes all existing expenses for that date
2. Inserts all new expenses in a single transaction
3. Ensures data consistency

### Recursive CTE for Monthly Data

The monthwise analytics uses MySQL recursive CTE to generate all 12 months of the current year, including months with zero expenses:

```sql
WITH RECURSIVE months AS (
    SELECT DATE_FORMAT(CURDATE(), '%Y-01-01') AS first_day
    UNION ALL
    SELECT DATE_ADD(first_day, INTERVAL 1 MONTH)
    FROM months
    WHERE first_day < DATE_FORMAT(CURDATE(), '%Y-12-01')
)
```

### Professional UI Styling

Custom CSS provides:

- Responsive card-based layouts
- Hover effects on buttons
- Formatted currency display (₹)
- Color-coded metrics
- Shadow effects and rounded corners

## Usage Tips

1. **Adding Expenses**: Select a date, enter amounts (only non-zero amounts will be saved), choose categories, and add optional notes
2. **Editing Expenses**: Select the date with existing expenses, modify the values, and click "Save Expenses" to update
3. **Category Analytics**: Choose a date range and click "Get Analytics" to see spending breakdown by category
4. **Monthly Trends**: Click "Get Monthly Analytics" to see your spending pattern across all months of the current year

## Development Notes

- The system uses context managers for safe database connection handling
- All database operations are logged to `server.log`
- The frontend includes debug expandable sections to view raw API responses
- Session state management ensures forms refresh correctly when dates change
- Currency is formatted with Indian Rupee symbol (₹) throughout the application
