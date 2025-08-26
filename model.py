import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt
import db

data_penerima = "data_penerima"
models = "models"


def train_model_ui():
    # 📌 **Upload file CSV untuk menambahkan data ke database**
    st.subheader("Unggah Dataset CSV")
    uploaded_file = st.file_uploader("Unggah file dataset CSV", type="csv")

    if uploaded_file:
        try:
            # 📌 Membaca dataset
            data = pd.read_csv(uploaded_file)

            # 📌 Cek apakah dataset kosong
            if data is None or data.empty:
                st.error("Dataset kosong atau tidak dapat dibaca.")
            else:
                # 📌 Format nama kolom
                data.columns = data.columns.str.strip().str.lower(
                ).str.replace(" ", "_")

                # 📌 Periksa apakah kolom 'penerima' ada
                if "penerima" not in data.columns:
                    st.error(
                        f"Dataset tidak memiliki kolom 'penerima'. Kolom yang tersedia: {list(data.columns)}"
                    )
                else:
                    st.write(f'Jumlah baris dan kolom: {data.shape}')

                    # 📌 Hapus kolom 'id' jika ada
                    if "id" in data.columns:
                        data = data.drop(columns=['id'])

                    # 📌 Simpan data ke database
                    success = db.save_data_to_db(data, data_penerima)
                    if success:
                        st.success("Data berhasil disimpan ke database!")
                    else:
                        st.error("Gagal menyimpan data ke database.")

        except Exception as e:
            st.error(f"Terjadi kesalahan saat memproses file: {e}")

    # 📌 **Ambil data dari database untuk klasifikasi**
    st.subheader("Ambil Data dari Database")
    data = db.get_data(data_penerima)

    if data is not None and not data.empty:
        # 📌 **Cek apakah kolom 'penerima' ada**
        data.columns = data.columns.str.strip().str.lower().str.replace(
            " ", "_")

        if "penerima" not in data.columns:
            st.error(
                f"Dataset tidak memiliki kolom 'penerima'. Kolom yang tersedia: {list(data.columns)}"
            )
        else:
            st.write(f'Jumlah baris dan kolom: {data.shape}')

            # 📌 **Hapus kolom 'id' jika ada**
            if "id" in data.columns:
                data = data.drop(columns=['id'])

            label_counts = data['penerima'].value_counts()
            st.write("Jumlah masing-masing kriteria dalam label:")
            for label, count in label_counts.items():
                if label == 1.0:
                    st.write(f"- Kriteria 1.0 atau penerima: {count} data")
                elif label == 0.0:
                    st.write(
                        f"- Kriteria 0.0 atau bukan penerima: {count} data")
                else:
                    st.write(f"- Kriteria {label}: {count} data")

            st.subheader("Diagram jumlah masing-masing kriteria dalam label:")
            fig, ax = plt.subplots()
            label_counts.plot(kind='bar', ax=ax)
            ax.set_xlabel("Kriteria Penerima")
            ax.set_ylabel("Jumlah Data")
            st.pyplot(fig)

            # 📌 **Label Encoding untuk kolom non-numerik**
            label_encoder = LabelEncoder()
            non_numeric_columns = data.select_dtypes(
                include=["object"]).columns

            for col in non_numeric_columns:
                data[col] = label_encoder.fit_transform(data[col])
                st.session_state['label_encoders'][
                    col] = label_encoder  # Simpan encoder
                st.write(f"Kolom {col} telah dilakukan Label Encoding.")

            # 📌 **Pisahkan fitur (X) dan label (y)**
            X = data.drop(columns=['penerima'])
            y = data['penerima']

            # ✅ **Tampilkan Data Sebelum Split**
            st.write("📂 Data latih")
            st.dataframe(X.head(5))  # Tampilkan 5 data pertama fitur
            st.write("📂 Data uji")
            st.dataframe(
                y.head(5),
                use_container_width=True)  # Tampilkan 5 data pertama label

            # 📌 **Standarisasi fitur**
            scaler = StandardScaler()
            X_scaled = scaler.fit_transform(X)

            # 📌 **Pisahkan data latih & uji**
            X_train, X_test, y_train, y_test = train_test_split(
                X_scaled, y, test_size=0.2, random_state=42)

            # 📌 **Latih model SVM**
            clf = SVC(kernel='linear')
            clf.fit(X_train, y_train)

            # 📌 **Evaluasi model**
            y_pred = clf.predict(X_test)
            CLF_acc = accuracy_score(y_test, y_pred)
            st.success(f"Akurasi pada data uji: {CLF_acc:.2f}")

            # 📌 **Confusion Matrix**
            cm = confusion_matrix(y_test, y_pred)

            st.subheader("Confusion Matrix")
            fig, ax = plt.subplots(figsize=(4, 4))
            sns.heatmap(cm,
                        annot=True,
                        fmt="d",
                        cmap="Blues",
                        xticklabels=["Bukan Penerima", "Penerima"],
                        yticklabels=["Bukan Penerima", "Penerima"])
            ax.set_xlabel('Prediksi')
            ax.set_ylabel('Aktual')

            st.pyplot(fig)

            success = db.save_model_to_db(clf, scaler)
            if success:
                st.success("Model berhasil disimpan ke database!")
            else:
                st.error("Gagal menyimpan model ke database.")

    else:
        st.error("Data tidak ditemukan. Silakan unggah data terlebih dahulu.")
