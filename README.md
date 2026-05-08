# Data Science Capstone Project

A comprehensive data science project featuring exploratory data analysis (EDA), automated data visualization, unsupervised machine learning with K-Means clustering, and predictive modeling using Decision Tree classifiers.

## Directory Structure

```text
.
├── data/
│   ├── 50_Startups.csv
│   ├── country.csv
│   ├── lawsuit.csv
│   └── lawsuit_results.csv
├── notebooks/
│   ├── Data_Filtering_Sorting_Project.ipynb
│   ├── Data_Visualization.ipynb
│   ├── Decision_Tree_Assignment.ipynb
│   └── KMeans_Assignment.ipynb
├── scripts/
│   ├── data_filtering_sorting.py
│   ├── data_visualization.py
│   ├── Decision_tree.py
│   └── kmeans_clustering.py
├── results/
│   ├── 1_data_visualization/
│   ├── 2_decision_tree/
│   └── 3_k_means/
├── LICENSE
├── README.md
└── requirements.txt
```

## Project Modules

### 1. Data Filtering and Sorting
Focuses on processing the `country.csv` dataset. It performs advanced filtering operations such as identifying countries with populations over 10 million and sorting nations by literacy rates and GDP per capita.

### 2. Data Visualization
Analyzes the `50_Startups.csv` dataset to understand the correlation between R&D, Administration, and Marketing expenditures versus total profit. It generates automated plots to visualize these financial trends.

### 3. K-Means Clustering
Implements an unsupervised learning model on legal case data (`lawsuit.csv`). It uses the Elbow Method to determine the optimal number of clusters and segments cases based on duration and legal fees.

### 4. Decision Tree Classification
A predictive model trained on `lawsuit_results.csv` to classify legal outcomes. The module includes data preprocessing, feature encoding (One-Hot Encoding), model training, and performance evaluation.

## Features

- **Automated Results**: Python scripts automatically save plots to the `results/` directory.
- **Interactive Analysis**: Jupyter Notebooks provide step-by-step documentation and exploratory visualization.
- **Clean Architecture**: Modular organization with dedicated folders for data, scripts, and results.

## Technologies Used

- Python 3.x
- Pandas & NumPy: Data manipulation and numerical operations.
- Matplotlib: Core visualization library.
- Scikit-learn: Machine learning algorithms.

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yasinkocyigit/data_science_capstone_project.git
cd data_science_capstone_project
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Each Python script in the `scripts/` folder is standalone. To run the analysis:

```bash
# Data Visualization
python scripts/data_visualization.py

# Clustering Analysis
python scripts/kmeans_clustering.py

# Classification Model
python scripts/Decision_tree.py
```

Or explore the `notebooks/` directory for detailed interactive analysis.
