# 🧠 ANN-Based Bank Customer Churn Prediction

An end-to-end **Artificial Neural Network (ANN)** project that predicts whether a bank customer is likely to leave the bank (churn) based on customer information. The project uses TensorFlow/Keras for model development and Streamlit to provide an interactive web application for real-time predictions.

## 🚀 Live Demo

**Try the deployed application here:**

🔗 [ANN Customer Churn Prediction – Live App](https://revanth-ann-classification.streamlit.app/)

## 📌 Project Overview

Customer churn is an important challenge for banks and financial institutions. Identifying customers who are likely to leave helps businesses understand customer behavior and improve customer retention strategies.

This project uses an Artificial Neural Network trained on customer data to predict the probability of a customer leaving the bank.

Users can enter customer details through an interactive Streamlit interface and receive an instant prediction.

## ✨ Features

- **ANN Model:** Uses TensorFlow and Keras to build and train a neural network for binary classification.
- **Customer Churn Prediction:** Predicts whether a customer is likely to leave the bank.
- **Data Preprocessing:** Handles categorical and numerical features.
- **Label Encoding:** Converts gender values into numerical representations.
- **One-Hot Encoding:** Transforms geographical information into numerical features.
- **Feature Scaling:** Uses StandardScaler to normalize input features.
- **Real-Time Predictions:** Generates predictions using the trained model.
- **Interactive Interface:** Provides an easy-to-use Streamlit application.
- **Cloud Deployment:** Deployed and accessible through Streamlit Community Cloud.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| TensorFlow / Keras | ANN model development |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Data preprocessing and feature scaling |
| Matplotlib | Data visualization |
| TensorBoard | Model training visualization |
| Streamlit | Web application and deployment |
| Pickle | Saving and loading preprocessing objects |

## 📂 Dataset

The project uses the **Churn_Modelling.csv** dataset.

The dataset contains bank customer information, including:

- Credit Score
- Geography
- Gender
- Age
- Tenure
- Account Balance
- Number of Products
- Credit Card Ownership
- Active Membership Status
- Estimated Salary

**Target Variable:**

- `Exited = 0` → Customer stays with the bank.
- `Exited = 1` → Customer leaves the bank.

## ⚙️ Project Workflow

1. **Data Collection:** Load the customer churn dataset.
2. **Data Preprocessing:** Prepare the dataset for neural network training.
3. **Feature Encoding:** Apply Label Encoding and One-Hot Encoding to categorical features.
4. **Feature Scaling:** Apply StandardScaler to numerical features.
5. **Model Development:** Build an Artificial Neural Network using TensorFlow/Keras.
6. **Model Training:** Train the ANN using the prepared customer data.
7. **Model Evaluation:** Evaluate the trained model's predictive performance.
8. **Model Serialization:** Save the trained model and preprocessing objects.
9. **Application Development:** Build an interactive prediction interface using Streamlit.
10. **Deployment:** Deploy the application using Streamlit Community Cloud.

## 🧠 Prediction Process

The application accepts customer information through interactive input fields.

The input data goes through the same preprocessing steps used during model training:

1. Gender is transformed using the saved Label Encoder.
2. Geography is transformed using the saved One-Hot Encoder.
3. Features are arranged in the original training order.
4. StandardScaler transforms the input features.
5. The processed data is passed to the trained ANN model.
6. The model generates a churn probability.

The application uses a threshold of **0.5** to interpret the prediction:

- Probability greater than 0.5 → Customer is likely to churn.
- Probability less than or equal to 0.5 → Customer is not likely to churn.

## 📁 Repository Structure

```text
ANN-Classification/
│
├── app.py
├── experiments.ipynb
├── prediction.ipynb
├── Churn_Modelling.csv
│
├── model.h5
├── scalar.pkl
├── label_encoder_gender.pkl
├── one_hot_encoder_geography.pkl
│
├── requirements.txt
└── README.md
```

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/revanthchowdaryarekatla/ANN-Classification.git
```

### 2. Navigate to the Project Directory

```bash
cd ANN-Classification
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 📦 Dependencies

The project uses the following Python libraries:

```text
tensorflow
pandas
numpy
scikit-learn
tensorboard
matplotlib
streamlit
```

## 🌐 Deployment

The application is deployed using **Streamlit Community Cloud**.

Access the live application:

🔗 https://revanth-ann-classification.streamlit.app/

## 🎯 Key Learnings

Through this project, I gained practical experience in:

- Understanding Artificial Neural Networks and deep learning fundamentals.
- Building binary classification models using TensorFlow/Keras.
- Performing data preprocessing and feature engineering.
- Applying Label Encoding and One-Hot Encoding.
- Understanding the importance of feature scaling.
- Saving and loading trained machine learning models.
- Integrating machine learning models with Streamlit.
- Deploying machine learning applications to the cloud.

## 👨‍💻 Author

**REVANTH CHOWDARY**

- GitHub: [revanthchowdaryarekatla](https://github.com/revanthchowdaryarekatla)

---

⭐ If you find this project interesting, feel free to explore the repository and try the live application!
