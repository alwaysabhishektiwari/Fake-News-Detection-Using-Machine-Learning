# Fake News Detection Using Machine Learning

This project is a Machine Learning based application that detects whether a news article is **Fake News** or **Real News**.  
The system uses Natural Language Processing (NLP) techniques and multiple classification algorithms to analyze the text of news articles.

## 📌 Project Overview
Fake news spreads rapidly on social media and online platforms.  
This project aims to automatically classify news articles as **Fake** or **Real** using machine learning models trained on real-world datasets.

## 🧠 Machine Learning Models Used
- Logistic Regression
- Decision Tree Classifier
- Gradient Boosting Classifier
- Random Forest Classifier

## ⚙️ Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit

## 📊 Dataset
The dataset contains two CSV files:

- **Fake.csv** → 23,481 fake news articles  
- **True.csv** → 21,417 real news articles  

These datasets were merged and used to train the machine learning models.

## 🔍 Feature Extraction
Text data is converted into numerical form using **TF-IDF Vectorization**, which helps the model understand the importance of words.

## 📈 Model Accuracy
| Model | Accuracy |
|------|---------|
| Logistic Regression | 98.8% |
| Decision Tree | 99.6% |
| Gradient Boosting | 99.5% |
| Random Forest | 99.0% |

## 🖥️ Project Interface
The project includes a **Streamlit web interface** where users can enter news text and get predictions.

### UI Screenshot
![UI](UI_img.png)

### Prediction Result
![Result](UI_img1.png)

## 🚀 How to Run the Project

1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/Fake-News-Detection-Using-Machine-Learning.git
