# Student Exam Score Prediction

A machine learning web app that predicts a student's exam score from study habits and exam conditions.

**Live demo:** https://studentsmarkspredictionusinglinearregression-npdv2cxdjtuff4sve.streamlit.app/

## Features Used
- Numerical: study hours, class attendance, sleep hours
- Categorical: sleep quality, study method, exam difficulty, facility rating

**Target:** exam score (0 to 100)

## Dataset
`Exam_Score_Prediction.csv`, with 20,000 student records and 13 columns.

## Workflow
1. Explored the data and checked for missing and duplicate values.
2. Selected 7 input features.
3. Converted categorical features to numbers using one-hot encoding.
4. Split the data into 80% training and 20% testing.
5. Trained and evaluated a Linear Regression model.
6. Retrained on the full dataset for the web app.
7. Saved the files with joblib and deployed with Streamlit.

## Results (test set)
| Metric | Value |
|---|---|
| Mean Absolute Error | 7.86 |
| R² Score | 0.733 |

## Tech Stack
Python, pandas, scikit-learn, joblib, Streamlit, Google Colab, GitHub

## Project Files
| File | Purpose |
|---|---|
| `Student_Exam_Score_Prediction.ipynb` | Data exploration, training and evaluation |
| `app.py` | Streamlit web app |
| `model.pkl` | Trained Linear Regression model |
| `preprocessor.pkl` | One-hot encoder |
| `features.pkl` | Input feature order |
| `requirements.txt` | Dependencies |

## Run Locally
```bash
git clone https://github.com/vbhavana8899-dev/Students_marks_prediction_using_linear_regression.git
cd Students_marks_prediction_using_linear_regression
pip install -r requirements.txt
streamlit run app.py
```

## Resources
- [scikit-learn: Linear models](https://scikit-learn.org/stable/modules/linear_model.html)
- [Streamlit documentation](https://docs.streamlit.io)
- [Streamlit Community Cloud](https://share.streamlit.io)

## Author
Bhavana Vemuru
