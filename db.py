from sqlalchemy import create_engine, text
import pandas as pd
import pickle
import streamlit as st

# Konfigurasi koneksi ke MySQL (sesuaikan dengan database Anda)
DATABASE_URL = "mysql+pymysql://root:@localhost/svm"
engine = create_engine(DATABASE_URL)


# Fungsi mengambil data dari database
def get_data(table_name):
    try:
        query = f"SELECT * FROM {table_name}"
        df = pd.read_sql(query, con=engine)
        return df
    except Exception as e:
        st.error(f"❌ Gagal mengambil data dari database: {e}")
        return None


# Fungsi menyimpan data ke database dengan menghapus data lama
def save_data_to_db(data, table_name):
    try:
        with engine.connect() as conn:
            conn.execute(
                text(f"DELETE FROM {table_name}"))  # Hapus semua data lama
            conn.commit()

        data.columns = [col.lower().replace(" ", "_") for col in data.columns]
        data.to_sql(table_name, con=engine, if_exists="append", index=False)

        return True
    except Exception as e:
        st.error(f"❌ Gagal menyimpan data: {e}")
        return False


# Fungsi menyimpan model ke database dengan menghapus model lama
def save_model_to_db(clf, scaler):
    try:
        model_blob = pickle.dumps(clf)
        scaler_blob = pickle.dumps(scaler)

        with engine.connect() as conn:
            conn.execute(text(
                "DELETE FROM models"))  # Hapus model lama sebelum menyimpan
            conn.execute(
                text(
                    "INSERT INTO models (model_blob, scaler_blob) VALUES (:model, :scaler)"
                ), {
                    "model": model_blob,
                    "scaler": scaler_blob
                })
            conn.commit()

        return True
    except Exception as e:
        st.error(f"❌ Error menyimpan model: {e}")
        return False


# Fungsi mengambil model dari database
def load_model_from_db():
    try:
        with engine.connect() as conn:
            result = conn.execute(
                text(
                    "SELECT model_blob, scaler_blob FROM models ORDER BY id DESC LIMIT 1"
                )).fetchone()

        if result:
            clf = pickle.loads(result[0])
            scaler = pickle.loads(result[1])
            return clf, scaler
        else:
            return None, None
    except Exception as e:
        st.error(f"❌ Error loading model: {e}")
        return None, None
