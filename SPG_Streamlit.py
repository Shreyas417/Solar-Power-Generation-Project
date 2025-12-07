
import streamlit as st
import pandas as pd
import pickle

# Load the saved model
with open('xgb_model.pkl', 'rb') as f:
    model = pickle.load(f)

# Define the prediction function
def predict_defect(data):
    X = data[['Time', 'Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Iabc', 'If', 'Vabc', 'Vf']]
    prediction = model.predict(X)[0]
    return prediction

# Create the Streamlit app
def main():
    st.title('Solar Power Generation - Defect Prediction')
    
    # Add file upload functionality
    uploaded_file = st.file_uploader(r"D:\Second project@360\New Dataset\GPVS_Faults_Final\cleaned_data.csv", type=['csv'])
    if uploaded_file is not None:
        data = pd.read_csv(r"D:\Second project@360\New Dataset\GPVS_Faults_Final\cleaned_data.csv")
        
        # Check if the required columns are present
        required_columns = ['Time', 'Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Iabc', 'If', 'Vabc', 'Vf']
        if all(col in data.columns for col in required_columns):
            prediction = predict_defect(data)
            st.success(f'The predicted defect status is: {prediction}')
        else:
            st.error('Please upload a CSV file with the required columns.')
    
if __name__ == '__main__':
    main()
