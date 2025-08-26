CREATE TABLE data_penerima (
    id INT AUTO_INCREMENT PRIMARY KEY,
    status_hidup_ayah TINYINT(1),
    status_hidup_ibu TINYINT(1),
    status_kerja_ayah TINYINT(1),
    status_kerja_ibu TINYINT(1),
    tempat_tinggal TINYINT(1),
    penghasilan_orang_tua DECIMAL(10,2),
    kartu_pkh TINYINT(1),
    kps TINYINT(1),
    kks TINYINT(1),
    dinding_rumah TINYINT(1),
    lantai_rumah TINYINT(1),
    kondisi_rumah TINYINT(1),
    jumlah_tanggungan INT,
    prestasi DECIMAL(10,2),
    keaktifan_belajar DECIMAL(10,2),
    pelanggaran_di_sekolah DECIMAL(10,2),
    penerima TINYINT(1)
);

CREATE TABLE models (
    id INT AUTO_INCREMENT PRIMARY KEY,
    model_blob LONGBLOB NOT NULL,
    scaler_blob LONGBLOB NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
