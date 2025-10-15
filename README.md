
# 💳 Credit Card Fraud Detection using Machine Learning & Flask
          # 94% Logistic regression accuracy

This project is a **Machine Learning-based Fraud Detection System** that predicts whether a credit card transaction is **legitimate** or **fraudulent**.  
It uses a **Logistic Regression model** trained on the famous `creditcard.csv` dataset and is deployed through a **Flask web application**.

---

## 📘 Project Overview

Credit card fraud is a major problem in the banking and e-commerce industry.  
This project demonstrates how to build, train, and deploy a fraud detection model using Python and Flask.

**Key steps include:**
1. Data Cleaning and Preprocessing  
2. Balancing the Dataset using Sampling  
3. Feature Scaling using `StandardScaler`  
4. Model Training with `Logistic Regression`  
5. Model Evaluation (Accuracy, Precision, Recall)  
6. Saving and Deploying the Model via Flask

---

## 🧠 Tech Stack

- **Python**
- **Flask**
- **Scikit-learn**
- **NumPy**
- **Pandas**
- **Matplotlib / Seaborn** (for analysis)
- **HTML / CSS** (for the web interface)

---

## 📂 Project Structure


fraud_detection/
│
├── app.py                    # Flask app
├── model.pkl                 # Trained ML model
├── scaler.pkl                # StandardScaler object
├── creditcard.csv            # Dataset (optional)
├── templates/
│   └── index.html            # Web UI for prediction
└── README.md                 # Project documentation




## ⚙️ Installation & Setup

### 1. Clone the repository

git clone https://github.com/<your-username>/credit-card-fraud-detection.git
cd credit-card-fraud-detection


### 2. Create a virtual environment (optional but recommended)


python -m venv venv
source venv/bin/activate      # For Mac/Linux
venv\Scripts\activate         # For Windows


### 3. Install dependencies


pip install -r requirements.txt


*(If you don’t have a `requirements.txt`, create one with:)*


pip freeze > requirements.txt


### 4. Run the Flask app

python app.py


Then open your browser and visit:
👉 **[http://127.0.0.1:5000/](http://127.0.0.1:5000/)**

---

## 💡 How It Works

1. The user enters feature values (V1, V2, …, Amount, etc.) in the web form.
2. The app preprocesses the input using the same scaler used during training.
3. The model predicts whether the transaction is **Fraud (1)** or **Legitimate (0)**.
4. The result is displayed on the webpage.

---

## 📊 Model Training Summary

| Step               | Description                 |
| ------------------ | --------------------------- |
| Dataset            | `creditcard.csv`            |
| Algorithm          | Logistic Regression         |
| Balancing          | Random Under Sampling       |
| Scaling            | StandardScaler              |
| Train-Test Split   | 80% train / 20% test        |
| Evaluation Metrics | Accuracy, Precision, Recall |

---

## 🖼️ Web Interface

The Flask app provides a simple HTML form with input fields for transaction features.
Example interface:

💳 Credit Card Fraud Detection
----------------------------------
Enter V1:   [       ]
Enter V2:   [       ]
Enter Amount: [     ]
[ Predict ]


---

## 🚀 Future Improvements

* Integrate deep learning models for higher accuracy
* Add user authentication and dashboards
* Deploy on platforms like **Render**, **Railway**, or **AWS**
* Visualize prediction history

---

## 🤝 Contributing

Pull requests are welcome.
For major changes, please open an issue first to discuss what you would like to change.


## 📜 License

This project is open-source under the **MIT License**.



## 🧑‍💻 Author

**Dhiraj Sharma**
*Engineering Student | Data Science Enthusiast*
🔗 [LinkedIn]([https://www.linkedin.com/in/](https://www.linkedin.com/in/dhiraj-kumar-sharma-9054a5243/)) | [GitHub]([https://github.com/](https://github.com/jrDhiraj))


