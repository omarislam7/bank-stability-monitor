# Bank Stability Monitor — Financial Risk Prediction

## Project Overview

This is my individual project for CS 439 at Rutgers University. I am using financial data from U.S. banks to see if I can predict whether their Return on Assets (ROA) will decrease in the next quarter.

I chose this topic because I wanted to understand how financial information could help identify changes in a bank's performance. I collected data from the FDIC covering 2010 to 2024 and tested Logistic Regression and Decision Trees with different financial indicators.


## How to Run the Project

I used Python and Jupyter Notebook for this project.

1. Download or clone this GitHub repository.

2. Install the required libraries:
   ```bash
   python -m pip install -r requirements.txt
   ```

3. The dataset is already included in the `data` folder as `fdic_financials_updated.csv`, so there is no need to download it again.

4. Open the `notebooks` folder in VS Code and run these notebooks in order:
   - `01_data_exploration.ipynb`
   - `02_feature_engineering.ipynb`

   Make sure to run the notebooks from the `notebooks` folder because they use relative paths to access the dataset.

5. Optional: If you want to download the data directly from the FDIC again, run this command from the main project folder:
   ```bash
   python src/download_financials.py
   ```
   This took me around 9 minutes.

The first notebook contains the data exploration and visualizations. The second notebook contains the feature engineering, model training, and evaluation.


## Dataset

I collected the data from the FDIC BankFind API using Python. The dataset covers U.S. banks from 2010 to 2024, with 359,497 records from 8,129 banks. Each row represents one bank in a specific quarter.

I used financial indicators such as Return on Assets (ROA), Return on Equity (ROE), total assets, deposits, and capital ratios. I also created a variable called ROA_Decline, which shows whether a bank's ROA decreased in the following quarter.

Before training the models, I checked for missing values and duplicate records. I kept only records where the next observation was exactly one quarter later, leaving 351,368 records for prediction. Missing feature values were filled using the median from the training data.


The dataset is included in the `data` folder. I also kept the Python download script in case someone wants to collect the data directly from the FDIC API.


## Methods

I used Logistic Regression and Decision Trees to predict whether a bank's ROA would decrease in the next quarter.

I started with basic financial indicators, then tested additional features related to capital and loan quality. I also added ROA_Change to see if the change in profitability from the previous quarter could help with predictions.

I divided the data into 3 by years:
- Training: 2010–2020
- Validation: 2021–2022
- Testing: 2023–2024

I used the validation data to compare different Decision Tree depths and selected depth 12. I then trained the final model using 2010–2022 data and evaluated it on 2023–2024.


## Results

I compared Logistic Regression and Decision Trees using different financial indicators. The Decision Tree performed better overall, especially after adding ROA_Change.

My final Decision Tree (depth 12) achieved the following results on the 2023–2024 test data:

- Accuracy: 57.04%
- Precision (ROA decline): 62%
- Recall (ROA decline): 47.02%
- F1 score (ROA decline): 0.54

The model performed better than the basic DummyClassifier, which had 47.20% accuracy. However, the results are still not very strong. The model missed more than half of the actual ROA declines, so it cannot be relied on to predict every decrease in profitability.

