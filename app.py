
import pickle
import streamlit as st
import pandas as pd

model = pickle.load(open('model1.pkl','rb'))

st.title('Car Price Predictor')
st.write('This app predicts the price of a car based on its features.')

boreratio = st.slider("Bore Ratio", 2.0, 5.0)
wheelbase = st.slider("Wheelbase", 80.0, 120.0)
carlength = st.slider("Car Length", 140.0, 220.0)
carwidth = st.slider("Car Width", 60.0, 80.0)
horsepower = st.slider("Horsepower", 50, 300)
curbweight = st.slider("Curb Weight", 1000, 4000)
enginesize = st.slider("Engine Size", 60, 400)

if st.button('Predict Price'):
    
    input_df = pd.DataFrame([{
        'boreratio': boreratio,
        'wheelbase': wheelbase,
        'carlength': carlength,
        'carwidth': carwidth,
        'horsepower': horsepower,
        'curbweight': curbweight,
        'enginesize': enginesize
    }])
    
    prediction = model.predict(input_df)[0]
    
    st.success(f"Estimated Price: ₹ {prediction:,.0f}")
