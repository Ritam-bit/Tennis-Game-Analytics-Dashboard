# 🎾 Tennis Game Analytics Dashboard

An end-to-end **Tennis Game Analytics** project that collects tennis data from the **Sportradar API**, transforms and cleans the data using Python, stores it in a relational **MySQL database**, performs SQL-based analysis, and presents insights through an interactive **Streamlit dashboard**.

---

## 📌 Project Overview

Raw sports API data is often returned in complex, nested JSON structures, making it difficult to analyze directly.

This project provides a complete data analytics workflow:

**Sportradar API → JSON Data → Data Cleaning & Transformation → MySQL → SQL Analysis → Streamlit Dashboard**

The project focuses on ATP and WTA tennis data, including competitors, rankings, competitions, venues, complexes, and categories.

---

## 🎯 Objectives

* Extract tennis data from Sportradar API endpoints
* Convert nested JSON data into structured datasets
* Clean and transform data using Python and Pandas
* Design and populate a relational MySQL database
* Perform analytical SQL queries
* Export SQL query results for further use
* Build an interactive Streamlit dashboard
* Generate meaningful insights about players, rankings, competitions, venues, and countries

---

## 🛠️ Technologies Used

| Technology                 | Purpose                                  |
| -------------------------- | ---------------------------------------- |
| **Python**                 | Data extraction, cleaning and processing |
| **Pandas**                 | Data manipulation and transformation     |
| **Sportradar API**         | Tennis data source                       |
| **MySQL**                  | Relational database storage              |
| **MySQL Workbench**        | Database creation and management         |
| **SQLAlchemy**             | Python–MySQL connectivity                |
| **mysql-connector-python** | MySQL database connection                |
| **SQL**                    | Data analysis and querying               |
| **Streamlit**              | Interactive dashboard                    |
| **Plotly**                 | Interactive data visualization           |
| **VS Code**                | Development environment                  |

---

## 🔄 Project Workflow

### 1. Data Extraction

Tennis data is collected from multiple Sportradar API endpoints.

The extracted information includes:

* Competitions
* Categories
* Seasons
* Complexes
* Venues
* Competitors
* Competitor rankings

The API responses are initially stored as JSON data.

### 2. Data Transformation

The raw JSON data contains nested structures and unnecessary fields.

Python and Pandas are used to:

* Parse nested JSON
* Select relevant fields
* Handle missing values
* Remove duplicates
* Standardize data
* Create structured CSV files

### 3. Database Design

The cleaned datasets are stored in a normalized MySQL database named:

`tennis_analytics`

The database contains six main tables:

```text
Categories
     ↓
Competitions
     ↓
Seasons

Complexes
     ↓
Venues

Competitors
     ↓
Competitor_Rankings
```

Primary keys and foreign keys are used to maintain relationships between related entities.

### 4. Data Loading

The cleaned CSV files are imported into MySQL using MySQL Workbench.

The data is loaded in the appropriate relational tables while maintaining foreign-key relationships.

### 5. SQL Analysis

SQL queries are executed through the Python–MySQL connection.

The analysis covers:

* Competition analysis
* Venue analysis
* Competitor analysis
* Country analysis
* Ranking analysis
* Leaderboards

The query results are exported as CSV files into the `query_outputs` directory.

### 6. Streamlit Dashboard

The processed data and SQL results are used to build an interactive Streamlit dashboard.

The dashboard contains:

* 🏠 Home Dashboard
* 🔎 Search Competitor
* 👤 Competitor Details
* 🌍 Country Analysis
* 🏆 Leaderboards

Interactive filters, KPIs, charts, and tables allow users to explore the tennis data.

---

## 📊 Dataset Highlights

The project contains approximately:

* **24** API endpoints
* **1,000** ranked players
* **79** countries
* **6,582** competitions
* **6** main database tables
* **20** SQL analytical queries
* **1** interactive Streamlit dashboard

---

## 📁 Project Structure

```text
Game-Analytics-Unlocking-Tennis-Data/
│
├── pages/
│   ├── 1_Home.py
│   ├── 2_Search_Competitor.py
│   ├── 3_Competitor_Details.py
│   ├── 4_Country_Analysis.py
│   └── 5_Leaderboards.py
│
├── csv_data/
│   └── Cleaned CSV datasets
│
├── json_data/
│   └── Raw API JSON data
│
├── query_outputs/
│   └── SQL analysis results
│
├── api_fetch.py
├── JSON_to_CSV.py
├── cleaning.ipynb
├── db_connect.py
│
├── README.md
├── requirements.txt
└── Tennis-Game-Analytics_Report.pdf
```

> Sensitive credentials such as MySQL passwords and API keys should not be committed to GitHub.

---

## 🔍 SQL Analysis

The project contains **20 SQL analytical queries** covering three major areas.

### Competition Analysis

Examples include:

* List competitions with their category names
* Count competitions by category
* Find doubles competitions
* Filter competitions by category
* Identify parent and sub-competitions
* Analyze competition types by category
* Find top-level competitions

### Venue Analysis

Examples include:

* List venues with their associated complexes
* Count venues per complex
* Find venues in a specific country
* Analyze venue timezones
* Identify complexes with multiple venues
* Group venues by country
* Find venues belonging to a specific complex

### Competitor & Ranking Analysis

Examples include:

* Get competitors with their rank and points
* Find top-5 ranked competitors
* Identify competitors with stable rankings
* Calculate total points for competitors from a country
* Count competitors by country
* Find competitors with the highest points

---

## 🚀 Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/your-username/your-repository-name.git
cd your-repository-name
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not available, install the main packages:

```bash
pip install pandas mysql-connector-python sqlalchemy streamlit plotly requests
```

### 3. Configure MySQL

Create the MySQL database:

```sql
CREATE DATABASE tennis_analytics;
```

Make sure the required tables and cleaned datasets are available in the database.

### 4. Configure database credentials

Do **not** hard-code your password in the GitHub repository.

Use environment variables or a local configuration file for:

```text
MYSQL_HOST
MYSQL_USER
MYSQL_PASSWORD
MYSQL_DATABASE
```

### 5. Run the Streamlit dashboard

From the project root directory:

```bash
streamlit run pages/1_Home.py
```

The Streamlit application will open in your browser.

---

## 📈 Dashboard Features

### Home Dashboard

Provides an overview of the tennis analytics project and key statistics.

### Search Competitor

Allows users to search for individual competitors.

### Competitor Details

Displays competitor-related ranking and performance information.

### Country Analysis

Provides country-wise analysis and comparison.

### Leaderboards

Displays top-ranked competitors based on ranking and points.

---

## ⚠️ Challenges

During development, several challenges were addressed:

* Parsing deeply nested JSON API responses
* Handling missing and inconsistent data
* Removing duplicates during transformation
* Mapping API entities to relational database tables
* Maintaining primary-key and foreign-key relationships
* Performing SQL joins across multiple related tables
* Managing API data availability and limitations

---

## 🔮 Future Scope

The project can be further improved by adding:

* Real-time API data updates
* Match-winner prediction using Machine Learning
* Player performance prediction
* Historical performance trend analysis
* Cloud deployment
* Mobile-friendly dashboard
* Automated data refresh pipelines

---

## 👥 Team

**Tennis Game Analytics Dashboard**

* Shivek Mallick
* Ritam Nath
* Mansi Kurne
* Nikita Mane

---

## 📄 Project Report

A detailed project report is included in the repository covering the project architecture, ETL process, database design, SQL analysis, dashboard, challenges, and future scope.

---

## ⭐ Conclusion

This project demonstrates a complete **data analytics pipeline**, starting from API-based data extraction and ending with an interactive business intelligence dashboard.

It combines **Python, Pandas, SQL, MySQL, SQLAlchemy, and Streamlit** to transform raw tennis data into structured, searchable, and visually meaningful insights.
