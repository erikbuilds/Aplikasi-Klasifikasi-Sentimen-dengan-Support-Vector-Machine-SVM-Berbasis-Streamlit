import streamlit as st
import pandas as pd
import numpy as np
import db
import io


def manual_prediction_ui():
    model, scaler = db.load_model_from_db()
    if model is not None and scaler is not None:
        with st.form("prediction_form"):
            col1, col2 = st.columns(2)
            with col1:
                status_hidup_ayah = st.selectbox(
                    "Status Hidup Ayah", [0, 1],
                    index=0,
                    format_func=lambda x: "Masih Hidup"
                    if x == 0 else "Meninggal")
                status_kerja_ayah = st.selectbox(
                    "Status Kerja Ayah", [0, 1],
                    index=0,
                    format_func=lambda x: "Bekerja"
                    if x == 0 else "Tidak Bekerja")
                tempat_tinggal = st.selectbox(
                    "Tempat Tinggal", [0, 1, 3],
                    index=0,
                    format_func=lambda x: "Milik Sendiri"
                    if x == 0 else "Ikut Saudara" if x == 1 else "Kontrak")
                kartu_pkh = st.selectbox("Kartu PKH", [0, 1],
                                         index=0,
                                         format_func=lambda x: "tidak punya"
                                         if x == 0 else "punya")
                kps = st.selectbox("KPS", [0, 1],
                                   index=0,
                                   format_func=lambda x: "tidak punya"
                                   if x == 0 else "punya")
                dinding_rumah = st.selectbox("Dinding Rumah", [0, 1],
                                             index=0,
                                             format_func=lambda x: "Tembok"
                                             if x == 0 else "Kayu")
                kondisi_rumah = st.selectbox("Kondisi Rumah", [0, 1],
                                             index=0,
                                             format_func=lambda x: "Baik"
                                             if x == 0 else "Rusak Ringan"
                                             if x == 1 else "Rusak Berat")
                prestasi = st.selectbox(
                    "Prestasi", [0, 1, 2, 3, 4],
                    index=0,
                    format_func=lambda x: "Tidak Pernah Juara"
                    if x == 0 else "Juara Tingkat Kabupaten"
                    if x == 1 else "Juara Tingkat Provinsi"
                    if x == 2 else "Juara Tingkat Nasional")

            with col2:
                status_hidup_ibu = st.selectbox(
                    "Status Hidup Ibu", [0, 1],
                    format_func=lambda x: "Masih Hidup"
                    if x == 0 else "Meninggal")
                status_kerja_ibu = st.selectbox("Status Kerja Ibu", [0, 1],
                                                format_func=lambda x: "Bekerja"
                                                if x == 0 else "Tidak Bekerja")
                penghasilan_orang_tua = st.selectbox(
                    "Penghasilan Orang Tua", [0, 1, 2, 3],
                    index=0,
                    format_func=lambda x: '> 4 Juta'
                    if x == 0 else '2 Juta - 4 Juta'
                    if x == 1 else '1 Juta - 2 Juta'
                    if x == 2 else '500 Ribu - 1 Juta'
                    if x == 3 else '< 500 Ribu')
                kks = st.selectbox("KKS", [0, 1],
                                   format_func=lambda x: "tidak punya"
                                   if x == 0 else "punya")
                lantai_rumah = st.selectbox("Lantai Rumah", [0, 1],
                                            format_func=lambda x: "karamik"
                                            if x == 0 else "Tanah")
                jumlah_tanggungan = st.selectbox(
                    "Jumlah Tanggungan", [0, 1, 2],
                    index=0,
                    format_func=lambda x: "1 - 2 Orang"
                    if x == 0 else "3 - 4 Orang" if x == 1 else "> 5 Orang")
                keaktifan_belajar = st.selectbox(
                    "Keaktifan Belajar", [0, 1, 2, 3, 4],
                    index=0,
                    format_func=lambda x: 'Alpa > 14 Kali'
                    if x == 0 else 'Alpa 8 - 13 Kali'
                    if x == 1 else 'Alpa 3 - 7 Kali'
                    if x == 2 else 'Alpa < 2 Kali'
                    if x == 3 else 'Tidak Pernah')
                pelanggaran_sekolah = st.selectbox(
                    "Pelanggaran di Sekolah", [0, 1],
                    format_func=lambda x: "tidak Pernah"
                    if x == 0 else "Pernah")

            # Tombol submit
            submitted = st.form_submit_button("Prediksi")

        # Melakukan prediksi
        if submitted:
            # Ambil input dari form
            input_features = [
                status_hidup_ayah,
                status_hidup_ibu,
                status_kerja_ayah,
                status_kerja_ibu,
                tempat_tinggal,
                penghasilan_orang_tua,
                kartu_pkh,
                kps,
                kks,
                dinding_rumah,
                lantai_rumah,
                kondisi_rumah,
                jumlah_tanggungan,
                prestasi,
                keaktifan_belajar,
                pelanggaran_sekolah,
            ]

            # Transformasi input
            input_array = np.array(input_features).reshape(1, -1)
            scaled_input = scaler.transform(input_array)

            # Prediksi
            prediction = model.predict(scaled_input)

            # Menyimpan hasil prediksi ke session_state dalam bentuk DataFrame
            result = {
                'Status Hidup Ayah': status_hidup_ayah,
                'Status Hidup Ibu': status_hidup_ibu,
                'Status Kerja Ayah': status_kerja_ayah,
                'Status Kerja Ibu': status_kerja_ibu,
                'Tempat Tinggal': tempat_tinggal,
                'Penghasilan Orang Tua': penghasilan_orang_tua,
                'Kartu PKH': kartu_pkh,
                'KPS': kps,
                'KKS': kks,
                'Dinding Rumah': dinding_rumah,
                'Lantai Rumah': lantai_rumah,
                'Kondisi Rumah': kondisi_rumah,
                'Jumlah Tanggungan': jumlah_tanggungan,
                'Prestasi': prestasi,
                'Keaktifan Belajar': keaktifan_belajar,
                'Pelanggaran Sekolah': pelanggaran_sekolah,
                'Prediksi':
                'Penerima' if prediction[0] == 1 else 'Bukan Penerima'
            }

            # Mengonversi hasil prediksi menjadi DataFrame dan menambahkannya ke session_state
            prediction_df = pd.DataFrame([result])
            st.session_state['prediction_results'] = pd.concat(
                [st.session_state['prediction_results'], prediction_df],
                ignore_index=True)

            # Tampilkan hasil prediksi
            if prediction[0] == 1:
                st.success("Hasil Prediksi: Penerima")
            else:
                st.error("Hasil Prediksi: Bukan Penerima")
    else:
        st.warning("Unggah dataset dan latih model terlebih dahulu.")
    if not st.session_state['prediction_results'].empty:
        st.write("Hasil prediksi yang telah dilakukan:")

        excel_file = io.BytesIO()
        st.session_state['prediction_results'].to_excel(excel_file,
                                                        index=False)
        excel_file.seek(0)

        st.dataframe(st.session_state['prediction_results'])

        st.download_button(
            label="Unduh data hasil prediksi",
            data=excel_file,
            file_name="predicted_data.xlsx",
            mime=
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    else:
        st.write("Belum ada prediksi yang dilakukan.")


def excel_prediction_ui():
    model, scaler = db.load_model_from_db()
    if model is None or scaler is None:
        st.warning(
            "Silakan latih model terlebih dahulu di tab Pelatihan Model.")
    else:

        st.write(
            "Pastikan data yang diunggah memiliki 16 kolom atribut sebagai berikut:"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.write("1. Status Hidup Ayah")
            st.write("2. Status Hidup Ibu")
            st.write("3. Status Kerja Ayah")
            st.write("4. Status Kerja Ibu")
            st.write("5. Tempat Tinggal")
            st.write("6. Penghasilan Orang Tua")
            st.write("7. Kartu PKH")
            st.write("8. KPS")

        with col2:
            st.write("9. KKS")
            st.write("10. Dinding Rumah")
            st.write("11. Lantai Rumah")
            st.write("12. Kondisi Rumah")
            st.write("13. Jumlah Tanggungan")
            st.write("14. Prestasi")
            st.write("15. Keaktifan Belajar")
            st.write("16. Pelanggaran di Sekolah")

        uploaded_excel = st.file_uploader("Upload File Excel", type=["xlsx"])

        if uploaded_excel is not None:
            df_excel = pd.read_excel(uploaded_excel)
            st.write("### Data yang Diunggah 📂")
            st.dataframe(df_excel.head(), use_container_width=True)

            # Ambil nama fitur asli saat training
            trained_columns = scaler.feature_names_in_  # Nama kolom saat training

            # Ubah nama kolom agar sesuai dengan data training (misalnya lowercase & tanpa spasi)
            df_excel.columns = df_excel.columns.str.lower().str.replace(
                " ", "_")

            # Cek apakah ada kolom yang hilang atau tambahan
            missing_cols = [
                col for col in trained_columns if col not in df_excel.columns
            ]
            extra_cols = [
                col for col in df_excel.columns if col not in trained_columns
            ]

            if missing_cols:
                st.error(
                    f"⚠ Kolom berikut tidak ditemukan dalam file Excel: {missing_cols}"
                )
                st.stop()

            # Buat salinan data untuk diproses
            df_excel_processed = df_excel.copy()

            # Pastikan semua fitur yang hilang diisi dengan nilai default (misal: 0)
            for col in missing_cols:
                df_excel_processed[col] = 0

            # Urutkan kolom sesuai dengan urutan saat training
            df_excel_processed = df_excel_processed[trained_columns]

            # Transformasi menggunakan scaler
            df_excel_scaled = scaler.transform(df_excel_processed)

            # Prediksi dengan model
            predictions = model.predict(df_excel_scaled)

            # Tambahkan hasil prediksi ke dataframe
            df_excel['Prediksi'] = [
                "✅ Penerima" if pred == 1 else "❌ Bukan Penerima"
                for pred in predictions
            ]

            # Tampilkan hasil
            st.write("### Hasil Prediksi 📊")

            def highlight_prediction(val):
                """Memberikan warna pada kolom Prediksi"""
                color = "#4CAF50" if val == "✅ Penerima" else "#FF5733"
                return f"background-color: {color}; color: white; font-weight: bold; text-align: center;"

            styled_df = df_excel.style.applymap(highlight_prediction,
                                                subset=['Prediksi'])
            st.dataframe(styled_df, use_container_width=True)

            # Download hasil prediksi
            output = io.BytesIO()
            df_excel.to_excel(output, index=False, engine='openpyxl')
            output.seek(0)  # Reset posisi pointer ke awal

            # Tombol download hasil prediksi
            st.download_button(
                label="⬇ Download Hasil Prediksi",
                data=output,
                file_name="predicted_data.xlsx",
                mime=
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
