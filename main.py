import streamlit as st
import pandas as pd
import db
import model
import prediction

st.title("Aplikasi Prediksi Penerima Beasiswa")

# Session state
if 'prediction_results' not in st.session_state:
    st.session_state['prediction_results'] = pd.DataFrame()

# Tab navigasi
tab1, tab2, tab3 = st.tabs([
    "Visualisasi data dan pelatihan model", "Prediksi dengan checbox",
    "Prediksi dengan dengan Excel"
])

# Tab 1: Melatih Model
with tab1:
    model.train_model_ui()

# Tab 2: Prediksi Manual
with tab2:
    prediction.manual_prediction_ui()

# Tab 3: Prediksi dengan Excel
with tab3:
    prediction.excel_prediction_ui()
