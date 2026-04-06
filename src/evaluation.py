# NumPy digunakan untuk mengubah data ke array numerik dan melakukan perhitungan statistik secara efisien.
import numpy as np

# Fungsi ini menghitung Mean Squared Error untuk mengukur rata-rata kuadrat selisih
# antara nilai aktual dan nilai prediksi.
def mean_squared_error(y_true, y_pred):
    # Nilai aktual diubah menjadi array float agar operasi pengurangan dapat dilakukan secara konsisten.
    y_true = np.array(y_true, dtype=float)
    # Nilai prediksi diubah menjadi array float agar dapat dibandingkan elemen per elemen dengan nilai aktual.
    y_pred = np.array(y_pred, dtype=float)
    # Selisih antara aktual dan prediksi dikuadratkan lalu dirata-ratakan
    # agar error yang besar mendapat penalti lebih tinggi.
    return np.mean((y_true - y_pred) ** 2)


# Fungsi ini menghitung Mean Absolute Error untuk mengukur rata-rata selisih absolut
# antara nilai aktual dan nilai prediksi.
def mean_absolute_error(y_true, y_pred):
    # Nilai aktual diubah menjadi array float agar perhitungan numerik stabil dan seragam.
    y_true = np.array(y_true, dtype=float)
    # Nilai prediksi diubah menjadi array float agar operasi selisih absolut dapat dilakukan langsung.
    y_pred = np.array(y_pred, dtype=float)
    # Selisih absolut dihitung lalu dirata-ratakan
    # agar besar error mudah diinterpretasikan dalam satuan asli data.
    return np.mean(np.abs(y_true - y_pred))


# Fungsi ini menghitung persentase penurunan error setelah proses optimasi.
def improvement_percentage(before_error, after_error):
    # Jika error awal bernilai nol, persentase perbaikan tidak dapat dihitung secara normal
    # karena akan menyebabkan pembagian dengan nol.
    if before_error == 0:
        # Nilai nol dikembalikan sebagai fallback aman ketika tidak ada error awal yang bisa diperbaiki.
        return 0.0
    # Persentase dihitung dari selisih error awal dan error akhir,
    # kemudian dinormalisasi terhadap error awal.
    return ((before_error - after_error) / before_error) * 100.0