# CodeAlpha Task 2: Unemployment Analysis with Python

## Project Overview
This project analyzes unemployment trends in India using Python. It explores unemployment rates across different regions and compares unemployment patterns before and during the COVID-19 period.

## Internship
- Organization: CodeAlpha
- Domain: Data Science
- Task: Task 2 – Unemployment Analysis with Python

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Dataset
The project uses the Unemployment in India dataset containing information about:
- Region
- Date
- Estimated Unemployment Rate (%)
- Estimated Employed
- Estimated Labour Participation Rate (%)
- Area (Rural/Urban)

## Project Workflow
1. Loaded the unemployment dataset using Pandas.
2. Cleaned column names and missing values.
3. Removed duplicate records.
4. Performed exploratory data analysis.
5. Compared unemployment rates before and during COVID-19.
6. Analyzed regional unemployment patterns.
7. Compared rural and urban unemployment rates.
8. Created visualizations using Matplotlib and Seaborn.

## Visualizations
The project generates four visualizations:

1. Monthly Unemployment Trend
2. COVID-19 Impact on Unemployment
3. Top 10 Regions with Highest Average Unemployment
4. Rural vs Urban Unemployment Comparison

## Key Results
- Total records analyzed: 740
- Overall average unemployment rate: 11.79%
- Region with the highest average unemployment: Tripura
- Highest monthly average unemployment rate: 24.88%

## How to Run the Project

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

Run the Python program:

```bash
python unemployment_analysis.py
```

The generated graphs are saved in the `outputs` folder.

## Project Structure

```text
CodeAlpha_Unemployment_Analysis/
│
├── unemployment_analysis.py
├── Unemployment in India.csv
├── Unemployment_Rate_upto_11_2020.csv
├── README.md
│
└── outputs/
    ├── monthly_unemployment.png
    ├── covid_impact.png
    ├── top_10_regions.png
    └── rural_urban.png
```

## Conclusion
This project explores unemployment trends in India and examines changes during the COVID-19 period. It provides visual insights into regional and rural-urban unemployment patterns using Python data analysis libraries.

## Author
Data Science Intern – CodeAlpha
