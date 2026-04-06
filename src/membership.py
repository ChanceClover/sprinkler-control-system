# NumPy diimpor untuk membantu operasi numerik seperti clipping nilai
# agar parameter tetap berada dalam rentang yang valid.
import numpy as np

# Fungsi ini menghitung derajat keanggotaan suatu nilai terhadap
# himpunan fuzzy berbentuk segitiga dengan parameter (a, b, c).
def triangular_membership(x, a, b, c):
    # Kondisi khusus ketika ketiga titik segitiga sama,
    # sehingga fungsi menjadi titik tunggal tanpa lebar.
    if a == b == c:
        # Jika nilai input sama dengan titik tersebut, keanggotaan penuh,
        # jika tidak maka tidak termasuk dalam himpunan.
        return 1.0 if x == a else 0.0

    # Jika nilai input berada di luar rentang segitiga,
    # maka tidak memiliki keanggotaan.
    if x <= a or x >= c:
        return 0.0

    # Jika nilai input tepat berada di titik puncak segitiga,
    # maka derajat keanggotaan maksimum.
    if x == b:
        return 1.0

    # Jika nilai input berada di sisi kiri puncak,
    # keanggotaan meningkat secara linear dari 0 ke 1.
    if a < x < b:
        # Selisih antara puncak dan batas kiri digunakan sebagai pembagi.
        denominator = (b - a)
        # Jika denominator nol, dikembalikan nol untuk menghindari error pembagian.
        return 0.0 if denominator == 0 else (x - a) / denominator

    # Jika nilai input berada di sisi kanan puncak,
    # keanggotaan menurun secara linear dari 1 ke 0.
    if b < x < c:
        # Selisih antara batas kanan dan puncak digunakan sebagai pembagi.
        denominator = (c - b)
        # Jika denominator nol, dikembalikan nol untuk menjaga stabilitas perhitungan.
        return 0.0 if denominator == 0 else (c - x) / denominator

    # Nilai default dikembalikan sebagai fallback untuk kondisi tak terduga.
    return 0.0


# Fungsi ini mengurutkan parameter segitiga agar selalu dalam urutan naik
# sehingga bentuk membership function tetap valid secara geometris.
def sort_triangle(params):
    # Parameter diurutkan dari nilai terkecil ke terbesar.
    sorted_params = sorted(params)
    # Setiap nilai dikonversi ke float untuk konsistensi tipe data numerik.
    return [float(sorted_params[0]), float(sorted_params[1]), float(sorted_params[2])]


# Fungsi ini membatasi nilai parameter segitiga agar tetap berada
# dalam rentang domain variabel yang diizinkan.
def clip_triangle(params, lower_bound, upper_bound):
    # Nilai parameter dipotong agar tidak melewati batas bawah dan atas.
    clipped = np.clip(params, lower_bound, upper_bound)
    # Hasil clipping diubah ke list lalu diurutkan agar tetap valid sebagai segitiga.
    return sort_triangle(clipped.tolist())