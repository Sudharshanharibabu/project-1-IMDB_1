IMDB 2024 Data Scraping and Visualization
This project involves scraping movie data from IMDB using Selenium, processing it with Pandas, and visualizing the results through a Streamlit web application. The application also connects to a MySQL database to store and retrieve the scraped data, allowing for efficient data handling and a user-friendly interface for filtering and analysis.

Features
Web Scraping: Automatically scrapes movie data (e.g., title, rating, voting, duration, genre) from IMDB's website.

Data Processing: Utilizes Python's Pandas library for data cleaning, transformation, and analysis.

Database Integration: Connects to a MySQL database to store the scraped data, ensuring data persistence and easy access.

Interactive Dashboard: A Streamlit-based web application provides a clean and interactive interface for users to explore the data.

Data Visualization: Generates various plots and charts to visualize movie trends, ratings, and other metrics.

Filtering Options: Allows users to filter movies based on different criteria, such as rating ranges.

Technologies Used
Python: The core programming language for the project.

Selenium: A web automation framework used for scraping dynamic web content from IMDB.

Pandas: A powerful library for data manipulation and analysis.

Streamlit: A framework for building interactive web applications for data science and machine learning.

Matplotlib & Seaborn: Libraries for creating static and interactive data visualizations.

MySQL: A relational database management system used for data storage.

SQLAlchemy & mysql-connector-python: Libraries for connecting Python to the MySQL database.

Jupyter Notebook: Used for the initial data scraping and exploration (codifile.ipynb).

Getting Started
Prerequisites
Before you begin, ensure you have the following installed:

Python 3.x

MySQL Server

A web browser (e.g., Google Chrome)

The appropriate WebDriver for your browser (e.g., chromedriver).

Installation
Clone the repository:

git clone https://github.com/your-username/your-project-name.git
cd your-project-name

Install the required Python packages:

pip install -r requirements.txt

(Note: You will need to create a requirements.txt file containing the project's dependencies, such as streamlit, pandas, selenium, matplotlib, seaborn, mysql-connector-python, and sqlalchemy.)

Database Setup
Configure your MySQL database:
Create a database named mat (as seen in the IMDB1.py file) and ensure you have a user with the correct permissions.

Update database credentials:
In the IMDB1.py file, update the db.connect() and create_engine() calls with your specific MySQL credentials:

dbconnection = db.connect(
    host='localhost',
    database='mat',
    user='your_username',
    password='your_password'
)
db_url = "mysql+mysqlconnector://your_username:your_password@localhost/mat"

Usage
Run the web scraper:
Execute the code in the codifile.ipynb notebook to scrape the data from IMDB and populate your database.

Start the Streamlit application:

streamlit run IMDB1.py

Open your web browser and navigate to the local address provided by Streamlit (usually http://localhost:8501). You can now interact with the dashboard to view and analyze the IMDB movie data.

Project Structure
codifile.ipynb: Jupyter notebook containing the web scraping logic.

IMDB1.py: The Streamlit web application for data visualization and filtering.

requirements.txt (to be created): A list of Python dependencies.

Contributing
Feel free to fork this repository, create a new branch, and submit a pull request with any improvements or new features.
