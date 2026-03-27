&#x20;CSV Summary Tool



A command-line tool that reads any CSV file and generates a summary report.



&#x20;What it does

\- Shows number of rows and columns

\- For number columns: min, max, mean, median, standard deviation

\- For text columns: unique value count and most common value

\- Saves the report as a summary.json file



How to install



1\. Make sure you have Python 3.10+ installed

2\. Clone this repo and open a terminal in the folder

3\. Create a virtual environment:

&#x20;  python -m venv venv

4\. Activate it:

&#x20;  venv\\Scripts\\activate

5\. Install dependencies:

&#x20;  pip install -r requirements.txt



&#x20;How to run



python summary.py data.csv



&#x20;Example output



!\[Output screenshot](screenshot.png)

