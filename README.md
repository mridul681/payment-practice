# Payment Practice Project

## Project Overview
This project generates 1000 sample payment records using Python
and stores them in a MySQL database using Pandas.

## Technologies Used
- Python
- Pandas
- MySQL
- Git and GitHub

## Project Files
- generate_data.py - Generates payment data
- payments.csv - Stores 1000 sample payment records
- check_csv.py - Checks CSV data
- import_csv.py - Imports data into MySQL

## How to Run

1. Install Libraries
pip install pandas mysql-connector-python

2. Generate CSV
python generate_data.py

3. Check CSV
python check_csv.py

4. Import Data into MySQL
python import_csv.py

## Database
Database Name: payment_practice_db

Tables
- users
- payments

## SQL Concepts
- INNER JOIN
- LEFT JOIN
- ROW_NUMBER()
- PARTITION BY
- RANK()
- Indexes

## Verify Data
Run in MySQL Workbench

SELECT COUNT(*) FROM payments;