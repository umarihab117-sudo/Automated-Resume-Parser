
# Automated Resume Parser

## Description
An automated resume parsing application built using Python that extracts candidate information from PDF and DOCX resumes.

## Technologies Used
- Python
- Flask
- spaCy
- PDFPlumber
- PostgreSQL
- Psycopg
- HTML
- CSS

## Features
- Upload PDF and DOCX resumes
- Extract candidate names
- Extract email addresses
- Extract mobile numbers
- Extract education details
- Extract candidate skills
- Store extracted information in PostgreSQL
- Search candidate information

## Database
PostgreSQL is used to store candidate information.

The candidates table contains:
- Name
- Email
- Mobile
- Education
- Skills

Psycopg is used to connect Python with PostgreSQL and insert extracted candidate information into the database.

## How to Run

1. Install Python.
2. Install the required dependencies:

   pip install -r requirements.txt

3. Install and configure PostgreSQL.
4. Create the database named resume_parser.
5. Configure the database connection in your application.
6. Run the Flask application:

   python app.py

7. Open http://127.0.0.1:5000 in your browser.

## Author
Umar Ihab
