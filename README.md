# Real-Time-Data-Engineering-Pipeline-and-Business-Intelligence
Business intelligence and sales analytics dashboard for ClearVue Ltd using MongoDB, ODBC, Python pandas, Kafka and Power BI.

# ClearVue Ltd – NoSQL Business Intelligence & Real-Time Data Pipeline

## 📊 Project Overview

This project was developed as a NoSQL Business Intelligence prototype for **ClearVue Ltd**.

The goal was to build a complete data pipeline that takes raw and uncleaned business data, processes and cleans the data, streams transaction data using **Apache Kafka**, stores the data in **MongoDB**, and finally connects the database to **Microsoft Power BI** for business intelligence and interactive dashboard reporting.

The project demonstrates how different technologies can work together to create a modern data pipeline for both historical analysis and real-time data processing.

---

## 🎯 Project Objectives

The main objectives of the project were to:

- Clean and prepare unstructured/uncleaned business data.
- Design and work with a NoSQL database using MongoDB.
- Set up Apache Kafka for real-time data streaming.
- Stream transaction data through Kafka producers and consumers.
- Load processed data into MongoDB.
- Connect MongoDB to Power BI using the MongoDB ODBC driver.
- Build relationships between business datasets.
- Create interactive Power BI dashboards.
- Analyse sales, customers, products, regions and financial periods.
- Demonstrate a pipeline capable of supporting real-time business intelligence.

---

# 🏗️ System Architecture

The overall pipeline developed for the project follows this structure:

```text
                 RAW / UNCLEANED DATA
                         │
                         ▼
                  Python / Pandas
                         │
                         ▼
                  DATA CLEANING
                         │
                         ▼
                Apache Kafka Producer
                         │
                         ▼
                  Kafka Topic
                         │
                         ▼
                Apache Kafka Consumer
                         │
                         ▼
                    MongoDB
                         │
                         ▼
                 MongoDB ODBC Driver
                         │
                         ▼
                    Power BI
                         │
                         ▼
              Interactive Dashboards

1. Data Cleaning & Preparation

The project began with raw business data that required cleaning and preparation before it could be used for analysis.

Python and Pandas were used as part of the data preparation process.

The cleaning process included tasks such as:

Inspecting the raw datasets.
Identifying missing values.
Identifying inconsistent data.
Standardising column names.
Checking data types.
Removing unnecessary fields.
Preparing datasets for MongoDB.
Ensuring financial period fields were suitable for analysis.
Preparing categorical fields such as stock indicators.
Checking relationships between datasets.

The cleaned datasets were then prepared for loading into the MongoDB environment.

<img width="450" height="294" alt="MongoDB" src="https://github.com/user-attachments/assets/c60b5451-8cfc-4e16-a4f6-0a469f185548" />
🐍 2. Python Data Processing

Python was used to assist with data preparation and processing.

Pandas was used to work with the datasets and prepare the data before it entered the database and streaming pipeline.

⚡ 3. Apache Kafka Setup

Apache Kafka was introduced to demonstrate real-time data streaming.

Kafka was configured locally and used to create a producer/consumer workflow.

The Kafka environment consisted of:

Kafka Broker
Kafka Topic
Producer
Consumer

The producer is responsible for publishing transaction data to a Kafka topic.

The consumer subscribes to the topic and receives the incoming transaction data.

The basic architecture was:
Producer
    │
    ▼
Kafka Topic
    │
    ▼
Consumer

<img width="879" height="408" alt="Kafka setup" src="https://github.com/user-attachments/assets/43a86789-8929-44be-a172-5182c198370b" />


📡 4. Real-Time Data Streaming

After setting up Kafka, transaction data was streamed through the Kafka producer.

Instead of treating the entire dataset as one static file, transaction records could be published as individual messages.

The process was:
Transaction Data
       ↓
Kafka Producer
       ↓
Kafka Topic
       ↓
Kafka Consumer

This demonstrates how incoming business transactions could be processed as streaming data.
Kafka producer running Picture
<img width="381" height="255" alt="Kafka Producer" src="https://github.com/user-attachments/assets/9ad06215-014a-47e5-82f4-37ee47364a8c" />
Kafka consumer running Picture
<img width="410" height="259" alt="Kafka Consumer" src="https://github.com/user-attachments/assets/142be377-c866-4f8d-90f2-086a205adce9" />
.

🍃 5. MongoDB Database

MongoDB was used as the NoSQL database for the project.

The database was designed to store the processed ClearVue business data.

The MongoDB environment contained collections representing different business entities.

Some of the collections included:

Customers
Customer Categories
Customer Parameters
Customer Regions
Payments
Payment Headers
Products
Product Brands
Product Categories
Product Ranges
Product Styles
Purchase Headers
Purchase Lines
Representatives
Sales Headers
Sales Lines
Suppliers
Transaction Types

The database was structured to allow the different business datasets to be analysed together.

<img width="194" height="148" alt="Database in MongoDB" src="https://github.com/user-attachments/assets/790c3a76-3674-455e-8cdf-cd174107db92" />

<img width="450" height="294" alt="MongoDB" src="https://github.com/user-attachments/assets/bd888f65-03f2-48c9-8d39-26b7f22a00b9" />

🔄 6. Loading Data into MongoDB

Processed data was loaded into MongoDB so that it could be queried and used by downstream applications.

The general pipeline was:
Processed Data
      ↓
MongoDB
      ↓
Collections
      ↓
Business Intelligence

7. MongoDB ODBC Configuration

To allow Power BI to communicate with the MongoDB SQL interface, the MongoDB ODBC driver was installed and configured.

A Data Source Name (DSN) was created for the ClearVue database.

The ODBC configuration was tested to confirm that the connection was successful.
<img width="442" height="309" alt="ODBC" src="https://github.com/user-attachments/assets/6607ec8c-f265-4685-af5d-83aab074fc8b" />

📊 8. Connecting MongoDB to Power BI

Power BI was connected to MongoDB through the configured ODBC data source.

The Power BI Navigator displayed the available ClearVue database tables/collections.

The required datasets were selected and loaded into Power Query.

<img width="1352" height="760" alt="image" src="https://github.com/user-attachments/assets/8ab99aa0-2e69-4683-9b47-e498f0c6b014" />
<img width="312" height="255" alt="image" src="https://github.com/user-attachments/assets/bd08a4b4-2c2c-40e6-b240-eae12b613f1b" />

🧹 9. Power Query Data Transformation

After connecting to MongoDB, Power Query was used to further prepare the data for analysis.

The transformation process included:

Reviewing columns.
Removing unnecessary fields.
Checking data types.
Converting fields to appropriate data types.
Preparing financial period fields.
Preparing Yes/No indicators.
Reviewing relationships between datasets.
Ensuring the data was suitable for visualisation.

The transformed data was then loaded into the Power BI data model.
<img width="898" height="689" alt="image" src="https://github.com/user-attachments/assets/b48d7281-d2ea-475b-abae-d27d07b5683d" />
<img width="1892" height="906" alt="image" src="https://github.com/user-attachments/assets/09961ecf-24f0-494b-95ae-b6aeeda56635" />
🔗 10. Data Model & Relationships

A Power BI data model was created to connect the different business datasets.
<img width="580" height="279" alt="relationships" src="https://github.com/user-attachments/assets/c0741324-3adc-4d9d-8e97-2c6fe772771d" />
📈 11. Power BI Dashboard

Power BI was used to create an interactive Business Intelligence dashboard for ClearVue Ltd.

The dashboard provides an overview of important business metrics.

Key KPIs include:

Total Sales
Total Quantity
Total Customers
Total Sales Documents
Average Sales

The dashboard also provides visual analysis of sales trends across different dimensions.

<img width="489" height="281" alt="FIRST_DESHBOARD" src="https://github.com/user-attachments/assets/fd1481e4-50d4-4c0d-b877-d8c5758d3ab5" />

📅 12. Sales Trend Analysis

A sales trend visual was created to analyse total sales across different months.

This allows users to identify:

High-performing months.
Low-performing months.
Seasonal patterns.
Changes in sales over time.

A Year slicer was also included to allow users to filter the dashboard by financial year.
<img width="485" height="279" alt="2ND DESHBOARD" src="https://github.com/user-attachments/assets/e6450a98-2600-406a-93e5-d1364027e00b" />

13. Regional Sales Analysis

The dashboard also analyses sales performance across different regions.

This allows ClearVue Ltd to identify regions generating higher or lower sales.

Regional analysis can assist management with:

Identifying strong markets.
Identifying underperforming regions.
Comparing regional performance.
Supporting business decisions.
<img width="467" height="266" alt="LAST_DESHBOARD" src="https://github.com/user-attachments/assets/665a2b95-6dcc-4581-87fd-014b0ca8db42" />



🧮 14. DAX Measures

DAX measures were created to calculate important business metrics.

Examples include:

Total Sales
Total Sales = SUM(sales_line[total_line_price])
Total Quantity
Total Quantity = SUM(sales_line[quantity])
Average Sales
Average Sales = AVERAGE(sales_line[total_line_price])

Additional measures can be created as the dashboard is expanded.

🛠️ Technologies Used

| Technology          | Purpose                                   |
| ------------------- | ----------------------------------------- |
| Python              | Data processing and cleaning              |
| Pandas              | Data manipulation                         |
| Apache Kafka        | Real-time data streaming                  |
| MongoDB             | NoSQL database                            |
| MongoDB Compass     | Database management and inspection        |
| MongoDB ODBC Driver | Database connectivity                     |
| Power BI            | Business Intelligence and visualisation   |
| Power Query         | Data transformation                       |
| DAX                 | Data analysis and calculations            |
| GitHub              | Version control and project documentation |

🔄 End-to-End Pipeline
                    CLEARVUE DATA
                         │
                         ▼
                Python / Pandas
                         │
                         ▼
                  DATA CLEANING
                         │
                         ▼
                 KAFKA PRODUCER
                         │
                         ▼
                    KAFKA TOPIC
                         │
                         ▼
                 KAFKA CONSUMER
                         │
                         ▼
                      MONGODB
                         │
                         ▼
                  ODBC CONNECTION
                         │
                         ▼
                    POWER BI
                         │
                         ▼
              POWER BI DATA MODEL
                         │
                         ▼
                 DAX CALCULATIONS
                         │
                         ▼
              INTERACTIVE DASHBOARD

<img width="485" height="279" alt="2ND DESHBOARD" src="https://github.com/user-attachments/assets/671b7eca-b59b-4824-820d-2d768d9b7aa5" />
<img width="489" height="281" alt="FIRST_DESHBOARD" src="https://github.com/user-attachments/assets/431325ad-933f-4d7c-a3ae-61d0a6bd4f74" />

<img width="82" height="200" alt="Structure" src="https://github.com/user-attachments/assets/94752c6c-5a83-4038-a9c1-03b902c8523b" />

💡 Business Value

The prototype demonstrates how ClearVue Ltd could use a modern data pipeline to transform raw business data into actionable business intelligence.

The solution provides:

Centralised data storage.
Data cleaning and preparation.
Real-time data streaming capabilities.
NoSQL data storage.
Automated analytical calculations.
Interactive reporting.
Sales trend analysis.
Product performance analysis.
Regional performance analysis.
KPI monitoring.

The dashboard allows decision-makers to move from raw transactional data to meaningful business insights.

🚀 Future Improvements

Possible future improvements include:

Deploying Kafka and MongoDB in the cloud.
Automating the complete ETL pipeline.
Connecting Kafka directly to MongoDB through a production-grade streaming connector.
Adding real-time Power BI reporting.
Adding automated data quality checks.
Adding more advanced DAX measures.
Adding forecasting and predictive analytics.
Implementing role-based access.
Adding automated dashboard refreshes.
Deploying the solution using Docker.
Adding CI/CD through GitHub Actions.
👨‍💻 Project Status

Status: Completed Prototype

The project demonstrates an end-to-end NoSQL Business Intelligence pipeline incorporating data cleaning, real-time streaming, NoSQL storage, database connectivity and interactive business intelligence reporting.
