# Vehicle Market Dashboard

## Project Description

An interactive web application designed to explore used vehicle listings through data visualization. The application allows users to analyze vehicle mileage distribution and explore the relationship between mileage and price.

## Dataset

The project uses the vehicles_us.csv dataset, which contains information about vehicle sales listings.

Technologies Used

- Python: Main programming language.

- Pandas: Data loading and manipulation.

- Plotly Express: Interactive data visualization.

- Streamlit: Web application development.

- Git and GitHub: Version control and repository management.

## Features

- Interactive histogram displaying vehicle mileage distribution.

- Interactive scatter plot showing the relationship between mileage and price.

- User-friendly interface with interactive buttons.

- Zoom and data exploration capabilities.

- Project Structure:

vehicle-market-dashboard/
├── notebooks/
│   └── EDA.ipynb
├── app.py
├── vehicles_us.csv
├── requirements.txt
├── .gitignore
└── README.md

## Installation

Install the required dependencies:

pip install -r requirements.txt

How to Run

Run the following command from the project root directory:

streamlit run app.py

Open the application in your browser at http://localhost:8501.

Deployment

The application is deployed on Render and is publicly accessible.

[Launch Vehicle Market Dashboard](https://vehicle-market-dashboard-fc25.onrender.com)

Author

Juan Pablo Torres

Developed as part of the TripleTen Data Analyst Bootcamp.
