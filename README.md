# Netflix Data Cleaning and Processing Pipeline 

This repository contains an   automated data cleaning and preprocessing solution developed in "Python" using the "pandas"  library. The main objective of this task is to transform a raw,unstandardized Netflix dataset into a high-quality,structured format ready for data analysis.
## RepositoryStructure

- 'netflix_titles.csv`: The original raw dataset conataining missing attributes and inconsistent schemas.
- `task1.py`: Automated Python pipeline handling the entire end-to-end data cleansing cycle.
- `cleaned_netflix_titles.csv`: The final processed and standardized output file generated after running the pipeline.cleaned dataset (generated after running the script).

## Data Cleaning Steps

The script `task1.py` performs the following operations:
1. **Load Data**: Reads the `netflix_titles.csv` file using pandas.
2. **Handle Missing Values**: Fills null values in the `director` and `cast` columns with the string `'unknown'`.
3. **Remove Duplicates**: Identifies and drops any duplicate rows in the dataset.
4. **Standardize Columns**: Converts all column headers to lowercase and replaces spaces with underscores (e.g., `Date Added` becomes `date_added`).
5. **Format Dates**: Converts the `date_added` column into a standard datetime format (`YYYY-MM-DD`).
6. **Save Output**: Exports the cleaned data to `cleaned_netflix_titles.csv`.

## Prerequisites

To run this project, you need:
- Python 3.x
- Pandas library

You can install pandas using pip:
bash
pip install pandas


## How to Run

1. Open your terminal or command prompt.
2. Navigate to the project directory.
3. Run the following command:
   bash
   python task1.py
   

## Output

The script will generate a file named `cleaned_netflix_titles.csv` in the same directory, which contains the cleaned and standardized data.
