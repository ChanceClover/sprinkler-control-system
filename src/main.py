# Modul os digunakan untuk membangun path file dan folder secara dinamis
# agar program tidak bergantung pada lokasi eksekusi yang kaku.
import os

# Pandas digunakan untuk membaca dataset CSV dan memanipulasi data tabular
# selama proses evaluasi baseline dan hasil optimasi.
import pandas as pd

# DEFAULT_MEMBERSHIP_PARAMS diimpor sebagai konfigurasi awal membership function,
# sedangkan predict_dataset digunakan untuk menghasilkan prediksi pada seluruh data.
from fuzzy_system import DEFAULT_MEMBERSHIP_PARAMS, predict_dataset

# Fungsi evaluasi diimpor untuk menghitung error sebelum dan sesudah optimasi,
# serta menghitung persentase perbaikan kinerja.
from evaluation import mean_squared_error, mean_absolute_error, improvement_percentage

# Fungsi utama optimasi diimpor untuk menjalankan Genetic Algorithm
# pada parameter membership function.
from genetic_algorithm import run_genetic_algorithm

# Fungsi visualisasi diimpor untuk menampilkan dan menyimpan
# grafik membership function serta riwayat MSE.
from visualization import (
    plot_all_baseline_memberships,
    plot_all_comparisons,
    plot_ga_history
)

# Direktori file saat ini diambil agar lokasi file sumber dapat diketahui
# tanpa bergantung pada folder kerja aktif.
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

# Direktori root project diperoleh dengan naik satu level dari folder src
# sehingga file data dan output bisa diakses relatif dari struktur project.
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)

# Path dataset dibentuk dari root project dan folder data
# agar pembacaan file tetap konsisten.
DATA_PATH = os.path.join(PROJECT_ROOT, "data", "sprinkler_dataset_finale.csv")

# Folder output dibentuk sebagai lokasi penyimpanan file hasil
# yang dihasilkan selama proses eksekusi.
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "output")

# Folder khusus plot dibentuk untuk memisahkan file gambar
# dari file hasil teks.
PLOTS_DIR = os.path.join(OUTPUT_DIR, "plots")

# Path file hasil teks dibentuk agar ringkasan numerik dapat disimpan
# dan dibaca ulang tanpa menjalankan program kembali.
RESULTS_PATH = os.path.join(OUTPUT_DIR, "results.txt")


# Fungsi ini menulis string ringkasan hasil ke file teks.
def save_results_to_file(content, file_path):
    # Folder parent dipastikan ada agar proses penulisan file tidak gagal.
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    # File dibuka dalam mode tulis dengan encoding UTF-8
    # agar teks dapat disimpan dengan aman.
    with open(file_path, "w", encoding="utf-8") as file:
        # Seluruh isi ringkasan ditulis ke file hasil.
        file.write(content)


# Fungsi utama ini menjalankan alur lengkap mulai dari pembacaan data,
# evaluasi baseline, optimasi, visualisasi, hingga penyimpanan hasil.
def main():
    # Folder plot dipastikan tersedia sebelum proses penyimpanan gambar dilakukan.
    os.makedirs(PLOTS_DIR, exist_ok=True)

    # Dataset dibaca dari file CSV ke dalam DataFrame
    # sebagai sumber data evaluasi sistem.
    data = pd.read_csv(DATA_PATH)

    # Prediksi baseline dihitung menggunakan membership function default
    # sebelum parameter dioptimasi.
    baseline_predictions = predict_dataset(data)

    # Prediksi baseline disimpan ke DataFrame
    # agar dapat dibandingkan langsung dengan nilai target.
    data["baseline_prediction"] = baseline_predictions

    # MSE baseline dihitung untuk mengukur rata-rata kuadrat selisih
    # antara prediksi awal dan nilai target.
    baseline_mse = mean_squared_error(
        data["ideal_watering_duration_min"],
        data["baseline_prediction"]
    )

    # MAE baseline dihitung untuk melihat rata-rata selisih absolut
    # dalam satuan asli output.
    baseline_mae = mean_absolute_error(
        data["ideal_watering_duration_min"],
        data["baseline_prediction"]
    )

    # Header hasil baseline dicetak agar bagian output terminal terstruktur.
    print("=== HASIL FUZZY BASELINE ===")

    # Nilai MSE baseline dicetak sebagai ukuran error utama.
    print(f"MSE sebelum optimasi : {baseline_mse:.4f}")

    # Nilai MAE baseline dicetak sebagai ukuran error tambahan
    # yang lebih mudah diinterpretasikan.
    print(f"MAE sebelum optimasi : {baseline_mae:.4f}")

    # Header contoh prediksi baseline dicetak untuk memisahkan bagian inspeksi sampel.
    print("\n=== CONTOH PREDIKSI BASELINE ===")

    # Beberapa kolom penting dari 10 baris pertama ditampilkan
    # agar kualitas prediksi awal dapat diamati langsung.
    print(data[[
        "temperature_c",
        "humidity_pct",
        "soil_moisture_pct",
        "ideal_watering_duration_min",
        "baseline_prediction"
    ]].head(10))

    # Membership function baseline divisualisasikan dan disimpan
    # untuk menunjukkan bentuk awal sebelum optimasi.
    plot_all_baseline_memberships(output_dir=PLOTS_DIR)

    # Genetic Algorithm dijalankan untuk mencari kombinasi parameter
    # membership function yang menghasilkan error lebih kecil.
    ga_result = run_genetic_algorithm(
        dataframe=data,
        population_size=30,
        generations=40,
        crossover_rate=0.8,
        mutation_rate=0.1,
        mutation_scale=1.5,
        elitism_count=2
    )

    # Parameter membership terbaik diambil dari hasil optimasi
    # untuk digunakan dalam prediksi ulang.
    best_membership_params = ga_result["best_membership_params"]

    # Prediksi ulang dihitung menggunakan parameter hasil optimasi
    # agar dapat dibandingkan dengan baseline.
    optimized_predictions = predict_dataset(data, membership_params=best_membership_params)

    # Prediksi hasil optimasi disimpan ke DataFrame
    # agar bisa dievaluasi dan ditampilkan.
    data["optimized_prediction"] = optimized_predictions

    # MSE sesudah optimasi dihitung untuk mengukur penurunan error kuadrat rata-rata.
    optimized_mse = mean_squared_error(
        data["ideal_watering_duration_min"],
        data["optimized_prediction"]
    )

    # MAE sesudah optimasi dihitung untuk melihat rata-rata error absolut
    # setelah parameter diperbaiki.
    optimized_mae = mean_absolute_error(
        data["ideal_watering_duration_min"],
        data["optimized_prediction"]
    )

    # Persentase perbaikan dihitung dari perubahan error baseline ke error hasil optimasi.
    improvement = improvement_percentage(baseline_mse, optimized_mse)

    # Header hasil akhir dicetak agar output terminal tetap terstruktur.
    print("\n=== HASIL SETELAH OPTIMASI GA ===")

    # Nilai MSE sesudah optimasi dicetak untuk menunjukkan error akhir.
    print(f"MSE sesudah optimasi : {optimized_mse:.4f}")

    # Nilai MAE sesudah optimasi dicetak untuk menunjukkan error absolut akhir.
    print(f"MAE sesudah optimasi : {optimized_mae:.4f}")

    # Fitness terbaik dari Genetic Algorithm dicetak
    # sebagai indikator kualitas solusi terbaik.
    print(f"Best Fitness         : {ga_result['best_fitness']:.6f}")

    # Persentase perbaikan dicetak untuk menunjukkan perubahan performa.
    print(f"Improvement          : {improvement:.2f}%")

    # Header contoh prediksi akhir dicetak untuk memisahkan hasil inspeksi sesudah optimasi.
    print("\n=== CONTOH PREDIKSI SETELAH OPTIMASI ===")

    # Beberapa kolom penting dari 10 baris pertama ditampilkan
    # agar perubahan prediksi dapat diamati langsung.
    print(data[[
        "temperature_c",
        "humidity_pct",
        "soil_moisture_pct",
        "ideal_watering_duration_min",
        "optimized_prediction"
    ]].head(10))

    # Grafik perbandingan membership function sebelum dan sesudah optimasi
    # ditampilkan dan disimpan.
    plot_all_comparisons(best_membership_params, output_dir=PLOTS_DIR)

    # Path grafik riwayat MSE dibentuk agar hasil konvergensi dapat disimpan terpisah.
    ga_history_plot_path = os.path.join(PLOTS_DIR, "ga_history_best_mse.png")

    # Grafik perkembangan MSE terbaik per generasi digambar
    # untuk menunjukkan tren pencarian solusi.
    plot_ga_history(ga_result["history_best_mse"], save_path=ga_history_plot_path)

    # List kosong disiapkan untuk menyusun ringkasan hasil dalam bentuk teks.
    results_summary = []

    # Judul ringkasan hasil ditambahkan sebagai header file output.
    results_summary.append("=== RINGKASAN HASIL SPRINKLER CONTROL SYSTEM ===\n")

    # Nilai MSE baseline ditambahkan ke ringkasan.
    results_summary.append(f"MSE sebelum optimasi : {baseline_mse:.4f}\n")

    # Nilai MAE baseline ditambahkan ke ringkasan.
    results_summary.append(f"MAE sebelum optimasi : {baseline_mae:.4f}\n")

    # Nilai MSE hasil optimasi ditambahkan ke ringkasan.
    results_summary.append(f"MSE sesudah optimasi : {optimized_mse:.4f}\n")

    # Nilai MAE hasil optimasi ditambahkan ke ringkasan.
    results_summary.append(f"MAE sesudah optimasi : {optimized_mae:.4f}\n")

    # Nilai fitness terbaik ditambahkan ke ringkasan.
    results_summary.append(f"Best Fitness         : {ga_result['best_fitness']:.6f}\n")

    # Persentase perbaikan ditambahkan ke ringkasan.
    results_summary.append(f"Improvement          : {improvement:.2f}%\n\n")

    # Header parameter membership terbaik ditambahkan.
    results_summary.append("=== PARAMETER MEMBERSHIP TERBAIK ===\n")

    # Struktur parameter terbaik dikonversi ke string dan ditambahkan ke ringkasan.
    results_summary.append(str(best_membership_params))

    # Header contoh hasil prediksi ditambahkan.
    results_summary.append("\n\n=== SAMPLE HASIL PREDIKSI ===\n")

    # Sampel beberapa kolom dari 10 data pertama dikonversi ke string
    # lalu ditambahkan ke ringkasan.
    results_summary.append(
        data[[
            "temperature_c",
            "humidity_pct",
            "soil_moisture_pct",
            "ideal_watering_duration_min",
            "baseline_prediction",
            "optimized_prediction"
        ]].head(10).to_string(index=False)
    )

    # Ringkasan yang telah disusun digabung menjadi satu string
    # lalu disimpan ke file hasil.
    save_results_to_file("".join(results_summary), RESULTS_PATH)

    # Lokasi file ringkasan dicetak agar mudah ditemukan.
    print(f"\nHasil ringkasan tersimpan di: {RESULTS_PATH}")

    # Lokasi folder plot dicetak agar file gambar dapat ditemukan dengan cepat.
    print(f"Plot tersimpan di folder: {PLOTS_DIR}")


# Kondisi ini memastikan fungsi main hanya dijalankan
# ketika file dieksekusi langsung.
if __name__ == "__main__":
    # Fungsi utama dipanggil untuk menjalankan seluruh alur program.
    main()