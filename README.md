# 🚢 Titanic Survival Prediction System

A comprehensive machine learning project that predicts passenger survival on the Titanic using a Random Forest Classifier.

## 📋 Project Overview

This project implements a complete machine learning pipeline including:
- Data preprocessing and feature engineering
- Model training and evaluation
- Web-based GUI for predictions
- Model persistence and deployment

**Algorithm:** Random Forest Classifier  
**Model Persistence:** Joblib  
**Web Framework:** Streamlit

## 🎯 Features Used

The model uses 5 carefully selected features:
1. **Pclass** - Passenger Class (1st, 2nd, 3rd)
2. **Sex** - Gender (male, female)
3. **Age** - Passenger age in years
4. **Fare** - Ticket fare in pounds (£)
5. **Embarked** - Port of embarkation (C=Cherbourg, Q=Queenstown, S=Southampton)

## 📁 Project Structure

```
Titanic_Project_yourName_matricNo/
│
├── app.py                              # Streamlit web application
├── requirements.txt                    # Python dependencies
├── Titanic_hosted_webGUI_link.txt     # Deployment information
├── README.md                           # This file
│
└── model/
    ├── model_building.ipynb            # ML pipeline notebook
    ├── titanic_survival_model.pkl      # Trained model
    ├── scaler.pkl                      # Feature scaler
    ├── label_encoder_sex.pkl           # Sex encoder
    └── label_encoder_embarked.pkl      # Embarked encoder
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone the Repository
```bash
git clone <your-github-repo-url>
cd Titanic_Project_yourName_matricNo
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Train the Model (Optional)
If you want to retrain the model:
```bash
# Open and run the Jupyter notebook
jupyter notebook model/model_building.ipynb
```

Run all cells in the notebook to:
- Load and preprocess the Titanic dataset
- Train the Random Forest model
- Save model files to the `model/` directory

## 💻 Running the Application Locally

### Start the Streamlit App
```bash
streamlit run app.py
```

The application will open automatically in your default browser at `http://localhost:8501`

### Using the Application
1. Enter passenger details in the form:
   - Select passenger class (1, 2, or 3)
   - Choose sex (male or female)
   - Set age using the slider
   - Enter ticket fare
   - Select port of embarkation

2. Click "Predict Survival" button

3. View the prediction result with confidence levels

## 🌐 Deployment

### Option 1: Streamlit Cloud (Recommended - Easiest)

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Click "New app"
5. Select your repository, branch, and `app.py`
6. Click "Deploy"

**Note:** Ensure the `model/` directory with all `.pkl` files is included in your repository.

### Option 2: Render.com

1. Create a `render.yaml` file:
```yaml
services:
  - type: web
    name: titanic-predictor
    env: python
    buildCommand: "pip install -r requirements.txt"
    startCommand: "streamlit run app.py --server.port=$PORT --server.address=0.0.0.0"
```

2. Push to GitHub and connect to Render
3. Deploy the web service

### Option 3: PythonAnywhere.com

1. Upload files via the Files tab
2. Open a Bash console
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `streamlit run app.py`
5. Configure web app to point to the Streamlit port

## 📊 Model Performance

The model is evaluated using:
- **Classification Report:** Precision, Recall, F1-Score
- **Confusion Matrix:** True/False Positives and Negatives
- **Accuracy Score:** Overall prediction accuracy

To view detailed metrics, run all cells in [model/model_building.ipynb](model/model_building.ipynb).

## 🔧 Technical Details

### Data Preprocessing
- Missing values handled using median (Age, Fare) and mode (Embarked)
- Categorical encoding using Label Encoder
- Feature scaling using StandardScaler
- 80-20 train-test split with stratification

### Model Configuration
- **Algorithm:** Random Forest Classifier
- **n_estimators:** 100 trees
- **max_depth:** 10
- **min_samples_split:** 5
- **min_samples_leaf:** 2
- **random_state:** 42 (for reproducibility)

## 📦 Dependencies

- streamlit==1.31.0
- pandas==2.1.4
- numpy==1.26.3
- scikit-learn==1.4.0
- seaborn==0.13.1
- matplotlib==3.8.2
- joblib==1.3.2

## 📝 Project Requirements Checklist

### Part A - Model Development ✅
- [x] Load Titanic dataset
- [x] Handle missing values
- [x] Select 5 features
- [x] Encode categorical variables
- [x] Apply feature scaling
- [x] Train Random Forest model
- [x] Print classification report
- [x] Save model using Joblib
- [x] Demonstrate model reloading and prediction

### Part B - Web GUI ✅
- [x] Load saved model
- [x] Accept user input for passenger details
- [x] Make predictions
- [x] Display results (Survived/Did Not Survive)
- [x] Use Streamlit framework

### Part C - GitHub Structure ✅
- [x] app.py file
- [x] requirements.txt
- [x] model/ directory with notebook and .pkl files
- [x] Proper project structure

### Part D - Deployment Information ✅
- [x] Titanic_hosted_webGUI_link.txt template created
- [x] Deployment instructions included

## 🎓 Academic Information

**Course:** [Your Course Name]  
**Institution:** [Your University]  
**Submission Deadline:** Friday, February 5, 2026, 11:59 PM

## 📧 Contact

For questions or issues:
- Name: [Your Name]
- Matric Number: [Your Matric Number]
- Email: [Your Email]

## 📄 License

This project is created for academic purposes as part of a university assignment.

---

**Note:** Remember to update the placeholders in `Titanic_hosted_webGUI_link.txt` with your actual information before submission!

## 🙏 Acknowledgments

- Titanic dataset from Seaborn library
- Scikit-learn for machine learning tools
- Streamlit for the web framework

---

Made with ❤️ for Machine Learning Course
