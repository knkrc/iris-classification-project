# 🌸 Iris Flower Classification

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Scikit-Learn](https://img.shields.io/badge/Library-Scikit--Learn-orange)
![License](https://img.shields.io/badge/License-MIT-green)

A Machine Learning project that classifies Iris flowers into three species (**Setosa, Versicolor, and Virginica**) based on their sepal and petal measurements. This project utilizes the **K-Nearest Neighbors (KNN)** algorithm.

## 📖 Overview

The Iris dataset is a classic dataset in the field of machine learning. It contains 150 samples of iris flowers, each with 4 features:
1. Sepal Length
2. Sepal Width
3. Petal Length
4. Petal Width

The goal of this project is to build a model that can accurately predict the species of a new flower based on these measurements.

## 📂 Project Structure

The project is organized as follows:

```text
iris-classification/
├── data/
│   └── Iris.csv           # Original dataset (cleaned)
├── notebooks/
│   └── exploration.ipynb  # Exploratory Data Analysis (EDA) & Visualizations
├── src/
│   ├── data_loader.py     # Script to load and preprocess data
│   ├── model.py           # Script to train the KNN model
│   └── evaluate.py        # Script to evaluate model performance
├── main.py                # Main entry point to run the project
├── requirements.txt       # List of dependencies
└── README.md              # Project documentation