import streamlit as st
import joblib
import numpy as np

# Page configuration for a premium dark-themed look
st.set_page_config(
    page_title="Argentina House Price Predictor",
    page_icon="🏠",
    layout="centered"
)

# Custom Styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1E3A8A;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #4B5563;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #1E3A8A !important;
        color: white !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        padding: 0.5rem 1rem !important;
        border-radius: 8px !important;
        border: none !important;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #3B82F6 !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">🏠 Argentina House Price Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Enter the property details below to estimate its market price.</div>', unsafe_allow_html=True)

# Load the trained Random Forest model (rf_ultra) saved as house_price_model.pkl
@st.cache_resource
def load_model():
    return joblib.load('house_price_model.pkl')

try:
    model = load_model()
    
    # Grid layout for inputs
    col1, col2 = st.columns(2)
    
    with col1:
        rooms = st.number_input("Total Rooms", min_value=1, max_value=20, value=3, step=1)
        bathrooms = st.number_input("Bathrooms", min_value=1, max_value=10, value=1, step=1)
        
    with col2:
        bedrooms = st.number_input("Bedrooms", min_value=0, max_value=15, value=2, step=1)
        surface_total = st.number_input("Total Surface Area (sqm)", min_value=5.0, max_value=2000.0, value=90.0, step=5.0)
    
    st.write("---")
    
    # Prediction trigger
    if st.button("Calculate Estimated Price"):
        # Format the input features exactly as the model expects
        input_data = np.array([[rooms, bedrooms, bathrooms, surface_total]])
        prediction = model.predict(input_data)
        
        # Display the result beautifully
        st.balloons()
        st.markdown(f"""
            <div style="background-color: #D1FAE5; border-left: 5px solid #10B981; padding: 1.5rem; border-radius: 8px; margin-top: 1rem;">
                <h3 style="color: #065F46; margin: 0; font-size: 1.5rem;">Estimated Property Value:</h3>
                <p style="color: #047857; font-size: 2.2rem; font-weight: 800; margin: 0.5rem 0 0 0;">${prediction[0]:,.2f} USD</p>
            </div>
        """, unsafe_allow_html=True)

except FileNotFoundError:
    st.error("Model file 'house_price_model.pkl' not found. Make sure you successfully run the notebook cell to save the model!")

