"""
Filename: list_toys.py
Title: M6_Hwk_1
Description: MySQL Monitoring
Author: Colorado Online
Student Name: [Enter your full name here]
"""
import mysql.connector
from configparser import ConfigParser
from getpass import getpass

# Read database configuration from db.ini
parser = ConfigParser()
parser.read('db.ini')

db_config = {
    'host': parser.get('mysql', 'host'),
    'user': parser.get('mysql', 'user'),
    'password': parser.get('mysql', 'password'),
    'database': parser.get('mysql', 'database'),
    'port': parser.getint('mysql', 'port', fallback=3306)
}

# Connect to the MySQL database using the configuration
conn = mysql.connector.connect(**db_config)
print("✅ Successfully connected to the database.")

# Prompt user for a toy age range
age_range = input("Enter a toy age range: ")

# SQL injection vulnerable code
cursor = conn.cursor()
sql = f"SELECT id, name, age_range FROM toys WHERE age_range = '{age_range}'"
print(sql)
cursor.execute(sql)

# Fetch and display results
results = cursor.fetchall()
if results:
    print("Toys in age range '{}':".format(age_range))
    for row in results:
        print(f"ID: {row[0]}, Name: {row[1]}, Age Range: {row[2]}")
else:
    print(f"\nNo products found in age range '{age_range}'.")

# close connection
conn.close()