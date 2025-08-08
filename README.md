Sales Data Analysis using Python

Overview
This project analyzes sales data from a CSV file using **Python**, **Pandas**, and **Matplotlib**.  
It provides:
- Basic data insights
- Sales summary by product
- Monthly sales trends (if date column exists)
- Charts saved as PNG images

Tools Used
- Python 3.x
- Pandas
- Matplotlib
- Visual Studio Code

Project Structure

project-folder/
│
├── sales_analysis.py # Main analysis script
├── sales_data.csv # Your sales dataset (input)
├── sales_by_product.png # Output chart (bar chart)
├── monthly_sales_trend.png # Output chart (line chart)
└── README.md # Documentation

Installation & Setup
1. **Clone or download** this repository to your local machine.
2. Place your sales CSV file in the same directory as `sales_analysis.py`.
3. Open the folder in **Visual Studio Code**.
4. Open the terminal (`Ctrl + ``) and install dependencies:
   pip install pandas matplotlib
   
How to Run
python sales_analysis.py

Output
Terminal Output: Data preview, summary statistics, sales by product.
  Charts Saved:
    sales_by_product.png: Bar chart of total sales per product.
    monthly_sales_trend.png: Line chart of monthly sales trend (if date column exists).

Notes
Update file_path in sales_analysis.py if your CSV has a different name or location.
Make sure your CSV has the following columns (or adjust the script accordingly):
Product
Sales
Date (optional for time analysis)
