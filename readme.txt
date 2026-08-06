TEFAS Investment Funds Clustering
Project Overview

This project uses K-Means Clustering to group Turkish investment funds from the TEFAS dataset based on their financial characteristics. The model identifies groups of funds with similar performance without using predefined target labels.

Dataset

The project combines three CSV files:

tefas - 1.csv
tefas - 2.csv
tefas - 3.csv

The datasets are merged using the first two common columns.

Data Preprocessing

The preprocessing pipeline includes:

Merging the three datasets.
Translating Turkish column names into English.
Cleaning and formatting numeric values.
Replacing European decimal separators with standard decimal notation.
Replacing "-" values with 0.
Converting all feature columns to numeric (float).
Standardizing the features using StandardScaler.

The dataset contains no missing values.

Machine Learning Model
Algorithm: K-Means Clustering
Number of Clusters: 4
Random State: 101
Cluster Distribution
Cluster	Number of Funds
Cluster 0	3
Cluster 1	10
Cluster 2	26
Cluster 3	42
Cluster Labels
Cluster	Description
Cluster 0	Upnormal Funds
Cluster 1	High Performance Funds
Cluster 2	Stable Performance Funds
Cluster 3	Low Performance Funds
Saved Files

The project exports the following files:

merged-tefas.csv
merged-translated-tefas.csv
final-tefas.csv
kmeans-clustering-model-tefas-funds-clustering.pkl
standard-scaler-of-tefas-funds-clustering.pkl
columns-names-of-tefas-funds-clutering.pkl
Technologies Used
Python
Pandas
NumPy
Scikit-learn
Joblib
Project Structure
├── tefas - 1.csv
├── tefas - 2.csv
├── tefas - 3.csv
├── merged-tefas.csv
├── merged-translated-tefas.csv
├── final-tefas.csv
├── tefas-translated-columns-names.pkl
├── kmeans-clustering-model-tefas-funds-clustering.pkl
├── standard-scaler-of-tefas-funds-clustering.pkl
├── columns-names-of-tefas-funds-clutering.pkl
├── tefas_funds_clustering.py
└── README.md
Author

Github -khaledezzat307
linkedin -khaled ezzat
linkedin-link:
https://www.linkedin.com/feed/


Aspiring Data Scientist focused on Machine Learning, Data Analysis, and Predictive Modeling.