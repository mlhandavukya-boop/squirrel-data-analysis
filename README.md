Squirrel Data Analysis

This project analyzes the **2018 Central Park Squirrel Census dataset** using Python and pandas.
The goal is to extract insights about squirrel fur color distribution and export the results into a new dataset.

Project Overview

The dataset contains observations of squirrels in Central Park, including attributes such as:

* Primary fur color
* Location data
* Behavioral observations

This project focuses on analyzing the **distribution of fur colors**.
Objectives

* Load and explore a real-world dataset
* Process and clean data using pandas
* Count occurrences of squirrel fur colors
* Export results into a new CSV file

Technologies Used

* Python 3
* pandas

---

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/mlhandavukya-boop/squirrel-data-analysis.git
cd squirrel-data-analysis
```

### 2. Install dependencies

```bash
pip install pandas
```

### 3. Run the script

```bash
python main.py
```

---

##  Project Structure

```
squirrel-data-analysis/
│── main.py                                           # Data analysis script
│── 2018_Central_Park_Squirrel_Census__Squirrel_Data.csv  # Original dataset
│── count_color.csv                                   # Output file (generated)
│── .gitignore                                        # Ignored files
│── README.md                                         # Project documentation
```

---

##  Output

The script generates a CSV file (`count_color.csv`) containing:

* Fur color categories
* Number of squirrels per category

---

##  Example Logic

The project uses pandas to count occurrences:

```python
counts = data["Primary Fur Color"].value_counts()
counts.to_csv("count_color.csv")
```

---

##  Future Improvements

* Add data visualization (bar charts, pie charts)
* Perform deeper analysis (location-based patterns)
* Build an interactive dashboard
* Clean missing or inconsistent data

---

##  Author

**Laurenna Handavukya**

---

##  Show your support

If you found this project useful or interesting, consider giving it a ⭐ on GitHub!
