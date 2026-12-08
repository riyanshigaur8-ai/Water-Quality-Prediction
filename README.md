
# Water Quality Prediction Using Machine Learning

## Project Overview

Water quality plays an important role in public health and environmental safety. This project uses Machine Learning techniques to predict whether a water sample is potentially potable or non-potable based on its physicochemical properties.

The project includes data analysis, preprocessing, model training, hyperparameter tuning, model evaluation, and an interactive Streamlit web application.

## Objectives

- Analyze water quality data.
- Handle missing values and prepare the dataset.
- Train and compare multiple Machine Learning models.
- Improve model performance through hyperparameter tuning.
- Save the selected model for future predictions.
- Build an interactive web application for predictions.

## Dataset

The project uses the `water_potability.csv` dataset.

It contains 3,276 records and 10 columns:
- pH
- Hardness
- Solids
- Chloramines
- Sulfate
- Conductivity
- Organic Carbon
- Trihalomethanes
- Turbidity
- Potability (target variable)

Target labels:
- 0: Non-potable
- 1: Potable

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Joblib
- Jupyter Notebook
- Streamlit

## Machine Learning Workflow

1. Data loading and exploratory data analysis.
2. Missing-value analysis.
3. Data visualization and correlation analysis.
4. Feature and target separation.
5. Stratified train-test split.
6. Model training and comparison.
7. Hyperparameter tuning using GridSearchCV and Stratified K-Fold cross-validation.
8. Final model selection and evaluation.
9. Model serialization using Joblib.
10. Deployment through a Streamlit application.

## Models Evaluated

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

The final model was selected based on cross-validation performance using Macro F1-score.

## Project Structure

```text
Water-Quality-Prediction/
├── dataset/
│   └── water_potability.csv
├── models/
│   ├── water_quality_model.pkl
│   └── model_metadata.json
├── notebooks/
│   └── Water_Quality_Prediction.ipynb
├── results/
│   ├── initial_model_comparison.csv
│   ├── hyperparameter_tuning_results.csv
│   └── final_model_comparison.csv
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/riyanshigaur8-ai/Water-Quality-Prediction.git
cd Water-Quality-Prediction
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Streamlit application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## Application Features

- Input nine water-quality parameters.
- Predict the estimated potability class.
- Display prediction probabilities.
- Interactive web interface built using Streamlit.


## Results

Three Machine Learning models were evaluated:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

Random Forest was selected as the final model based on its cross-validation Macro F1-score.

### Final Model Performance

| Metric | Score |
|---|---:|
| Accuracy | 65.70% |
| Precision | 57.49% |
| Recall | 46.48% |
| F1 Score | 51.40% |
| Macro F1 Score | 62.45% |
| ROC-AUC | 66.27% |

Cross-validation Macro F1-score: 64.78%.

The detailed model comparison and evaluation results are available in the `results/` directory.

## Limitations

- Predictions depend on the quality and coverage of the training dataset.
- Model predictions are estimates and may not generalize to every water source.
- The model does not replace laboratory water-quality testing.
- A prediction of potable does not certify that water is safe for drinking.

## Disclaimer

This project is developed for educational and research purposes. Actual drinking-water safety must be determined through appropriate laboratory testing and applicable water-quality standards.

