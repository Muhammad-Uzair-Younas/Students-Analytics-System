# Student Analytics System

## Overview

This project was developed as part of my internship at **TEYZIX CORE**. The objective was to build a data-driven student analytics system that processes academic records, generates performance insights, and produces reports for educational institutions.

The system helps institutes efficiently manage student records, track academic performance, identify weak students, analyze subject-wise results, and generate reports with visualizations.

## Features

### Data Management

* Load student data from CSV files
* Validate missing or incorrect entries
* Store and maintain a persistent dataset using Pandas

### Student Records System

* Add new student records
* Update student marks
* Delete student records
* View all student records

### Performance Calculation

* Calculate total marks
* Calculate average marks
* Calculate percentage
* Assign grades

### Analytics Module

* Top-performing students
* Weak students identification
* Subject-wise average analysis
* Class-wise performance comparison

### Reporting System

* Generate summary reports in CSV format
* Export reports for individual classes
* Grade distribution visualization using Matplotlib
* Class-wise performance comparison charts
* Automated email report generation (optional)

### Streamlit Web Application

* Interactive dashboard
* Student record management
* Analytics visualization
* Report generation through a user-friendly interface

## Technologies Used

* Python
* Pandas
* Matplotlib
* Streamlit
* CSV File Handling

## Project Structure

```text
StudentAnalytics/
│
├── app.py
├── studentsInfo.csv
├── student_report.csv
├── grade_distribution.png
├── class_performance.png
└── README.md

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd StudentAnalytics
```

Install required packages:

```bash
pip install pandas matplotlib streamlit
```

## Running the Project

Run the Streamlit application:

```bash
streamlit run app.py
```

The application will open automatically in your browser.

## Sample Dataset Fields

* Student ID
* Name
* Class
* ENG Marks
* OOP Marks
* DBMS Marks

## Outputs Generated

* Student Performance Report (`student_report.csv`)
* Class-wise Reports (`class_<class_name>_report.csv`)
* Grade Distribution Chart (`grade_distribution.png`)
* Class Performance Comparison Chart (`class_performance.png`)

## Learning Outcomes

Through this project, I gained practical experience in:

* Data analysis using Pandas
* Data visualization using Matplotlib
* CSV file handling
* Report generation
* Streamlit web application development
* Python programming and modular code design
* Educational data analytics

## Internship Information

This project was completed as part of my internship assignment at **TEYZIX CORE**.
