"""
Titanic Survival Prediction Web Application
Using Streamlit for the GUI interface
"""

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

# Set page configuration
st.set_page_config(
    page_title="Titanic Survival Predictor",
    page_icon="🚢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        height: 3em;
        border-radius: 10px;
        font-size: 18px;
        font-weight: bold;
    }
    .prediction-box {
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        font-size: 24px;
        font-weight: bold;
        margin: 20px 0;
    }
    .survived {
        background-color: #d4edda;
        color: #155724;
        border: 2px solid #c3e6cb;
    }
    .not-survived {
        background-color: #f8d7da;
        color: #721c24;
        border: 2px solid #f5c6cb;
    }
    </style>
    """, unsafe_allow_html=True)

@st.cache_resource
def load_model():
    """Load the trained model and preprocessing objects"""
    try:
        # Define model directory path
        model_dir = 'model'
        
        # Load all required model components
        model = joblib.load(os.path.join(model_dir, 'titanic_survival_model.pkl'))
        scaler = joblib.load(os.path.join(model_dir, 'scaler.pkl'))
        le_sex = joblib.load(os.path.join(model_dir, 'label_encoder_sex.pkl'))
        le_embarked = joblib.load(os.path.join(model_dir, 'label_encoder_embarked.pkl'))
        
        return model, scaler, le_sex, le_embarked
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        st.info("Please ensure the model files are in the 'model' directory.")
        return None, None, None, None

def make_prediction(model, scaler, le_sex, le_embarked, input_data):
    """Make survival prediction based on passenger details"""
    try:
        # Create DataFrame from input
        df_input = pd.DataFrame([input_data])
        
        # Encode categorical variables
        df_input['sex'] = le_sex.transform([df_input['sex'].iloc[0]])[0]
        df_input['embarked'] = le_embarked.transform([df_input['embarked'].iloc[0]])[0]
        
        # Scale features
        input_scaled = scaler.transform(df_input)
        
        # Make prediction
        prediction = model.predict(input_scaled)[0]
        prediction_proba = model.predict_proba(input_scaled)[0]
        
        return prediction, prediction_proba
    except Exception as e:
        st.error(f"Error making prediction: {str(e)}")
        return None, None

def main():
    # Header
    st.title("🚢 Titanic Survival Prediction System")
    st.markdown("---")
    st.markdown("""
    This application predicts whether a passenger would have survived the Titanic disaster 
    based on their characteristics. Enter the passenger details below to get a prediction.
    """)
    
    # Load model
    model, scaler, le_sex, le_embarked = load_model()
    
    if model is None:
        st.stop()
    
    # Sidebar with information
    with st.sidebar:
        st.header("📊 About This Project")
        st.markdown("""
        **Algorithm:** Random Forest Classifier
        
        **Features Used:**
        - Passenger Class (Pclass)
        - Sex
        - Age
        - Fare
        - Port of Embarkation
        
        **Model Persistence:** Joblib
        
        ---
        
        **Instructions:**
        1. Enter passenger details in the form
        2. Click "Predict Survival"
        3. View the prediction result
        """)
        
        st.markdown("---")
        st.info("💡 **Tip:** Higher class passengers and females had higher survival rates.")
    
    # Main form for input
    st.header("👤 Enter Passenger Details")
    
    col1, col2 = st.columns(2)
    
    with col1:
        pclass = st.selectbox(
            "Passenger Class",
            options=[1, 2, 3],
            format_func=lambda x: f"Class {x} - {'Upper' if x==1 else 'Middle' if x==2 else 'Lower'}",
            help="First class (1) is the highest, third class (3) is the lowest"
        )
        
        sex = st.selectbox(
            "Sex",
            options=['male', 'female'],
            help="Passenger's gender"
        )
        
        age = st.slider(
            "Age",
            min_value=0,
            max_value=100,
            value=30,
            help="Passenger's age in years"
        )
    
    with col2:
        fare = st.number_input(
            "Fare (£)",
            min_value=0.0,
            max_value=600.0,
            value=50.0,
            step=1.0,
            help="Ticket fare paid by the passenger"
        )
        
        embarked = st.selectbox(
            "Port of Embarkation",
            options=['C', 'Q', 'S'],
            format_func=lambda x: f"{x} - {'Cherbourg' if x=='C' else 'Queenstown' if x=='Q' else 'Southampton'}",
            help="Port where the passenger boarded the ship"
        )
        
        st.write("")  # Spacing
        st.write("")  # Spacing
    
    # Prediction button
    st.markdown("---")
    
    if st.button("🔮 Predict Survival", use_container_width=True):
        # Prepare input data
        input_data = {
            'pclass': pclass,
            'sex': sex,
            'age': age,
            'fare': fare,
            'embarked': embarked
        }
        
        # Make prediction
        with st.spinner("Analyzing passenger data..."):
            prediction, prediction_proba = make_prediction(
                model, scaler, le_sex, le_embarked, input_data
            )
        
        if prediction is not None:
            # Display result
            st.markdown("---")
            st.header("🎯 Prediction Result")
            
            # Create two columns for results
            result_col1, result_col2 = st.columns([1, 1])
            
            with result_col1:
                if prediction == 1:
                    st.markdown("""
                        <div class="prediction-box survived">
                            ✅ SURVIVED
                        </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                        <div class="prediction-box not-survived">
                            ❌ DID NOT SURVIVE
                        </div>
                    """, unsafe_allow_html=True)
            
            with result_col2:
                st.subheader("Confidence Levels")
                st.metric(
                    "Probability of Survival",
                    f"{prediction_proba[1]*100:.1f}%",
                    delta=f"{(prediction_proba[1] - 0.5)*100:+.1f}% from baseline"
                )
                st.metric(
                    "Probability of Not Surviving",
                    f"{prediction_proba[0]*100:.1f}%"
                )
            
            # Additional insights
            st.markdown("---")
            st.subheader("📋 Passenger Summary")
            
            summary_col1, summary_col2, summary_col3 = st.columns(3)
            
            with summary_col1:
                st.write("**Class:**", f"Class {pclass}")
                st.write("**Sex:**", sex.capitalize())
            
            with summary_col2:
                st.write("**Age:**", f"{age} years")
                st.write("**Fare:**", f"£{fare:.2f}")
            
            with summary_col3:
                port_names = {'C': 'Cherbourg', 'Q': 'Queenstown', 'S': 'Southampton'}
                st.write("**Embarked:**", port_names[embarked])
                st.write("**Prediction:**", "Survived" if prediction == 1 else "Did Not Survive")
    
    # Footer
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center; color: gray;'>
            <p>Titanic Survival Prediction System | Powered by Machine Learning</p>
            <p>Model: Random Forest Classifier | Persistence: Joblib</p>
        </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
