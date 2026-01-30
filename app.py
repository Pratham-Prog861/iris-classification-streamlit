import streamlit as st
import numpy as np
import pickle

with open('scaler.pkl', 'rb') as f:
    scaler = pickle.load(f)

with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

st.title('Iris Classification')

sepal_length = st.number_input('Sepal Length (cm)', min_value=0.0, max_value=10.0, value=5.0)
sepal_width = st.number_input('Sepal Width (cm)', min_value=0.0, max_value=10.0, value=3.0)
petal_length = st.number_input('Petal Length (cm)', min_value=0.0, max_value=10.0, value=1.0)
petal_width = st.number_input('Petal Width (cm)', min_value=0.0, max_value=10.0, value=0.5)

if st.button("Predict"):
    data = np.array([sepal_length, sepal_width, petal_length, petal_width]).reshape(1, -1)
    scaled_data = scaler.transform(data)
    prediction = model.predict(scaled_data)
    predicted_class = prediction.argmax()
    
    # Map class numbers to iris species names
    iris_species = ['Setosa', 'Versicolor', 'Virginica']
    st.write(f'Predicted class: {iris_species[predicted_class]}')