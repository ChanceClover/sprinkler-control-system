# Modul os digunakan untuk membangun path folder dan file hasil visualisasi.
import os

# NumPy digunakan untuk membentuk rentang nilai sumbu x secara numerik.
import numpy as np

# Matplotlib digunakan untuk menggambar kurva membership function dan grafik error.
import matplotlib.pyplot as plt

# Fungsi triangular_membership diimpor untuk menghitung nilai y setiap kurva fuzzy.
from membership import triangular_membership

# Parameter membership default diimpor untuk menggambar kurva baseline.
from fuzzy_system import DEFAULT_MEMBERSHIP_PARAMS

# Fungsi ini menggambar satu set kurva triangular membership
# pada suatu rentang x untuk label tertentu.
def plot_triangular_curve(x_values, params, label):
    # Nilai y dihitung dengan mengevaluasi membership function
    # pada setiap titik x di rentang yang diberikan.
    y_values = [triangular_membership(x, *params) for x in x_values]

    # Kurva digambar menggunakan pasangan x dan y
    # lalu diberi label agar dapat dibedakan pada legenda.
    plt.plot(x_values, y_values, label=label)


# Fungsi ini membandingkan membership function sebelum dan sesudah optimasi
# untuk satu variabel input.
def plot_membership_comparison(variable_name,
                               before_params,
                               after_params,
                               x_range,
                               save_path=None):
    # Figure baru dibuat agar hasil plot variabel ini terpisah dari plot lain.
    plt.figure(figsize=(9, 5))

    # Seluruh label membership sebelum optimasi diproses satu per satu.
    for label, params in before_params.items():
        # Nilai y dihitung dari parameter sebelum optimasi.
        y_values = [triangular_membership(x, *params) for x in x_range]

        # Kurva sebelum optimasi digambar dengan garis putus-putus
        # agar mudah dibedakan dari kurva sesudah optimasi.
        plt.plot(x_range, y_values, linestyle="--", label=f"{label} before")

    # Seluruh label membership sesudah optimasi diproses satu per satu.
    for label, params in after_params.items():
        # Nilai y dihitung dari parameter hasil optimasi.
        y_values = [triangular_membership(x, *params) for x in x_range]

        # Kurva sesudah optimasi digambar dengan garis biasa
        # agar perubahan bentuk dapat dibandingkan langsung.
        plt.plot(x_range, y_values, label=f"{label} after")

    # Judul plot dipasang untuk menunjukkan variabel yang sedang dibandingkan.
    plt.title(f"Membership Function Comparison - {variable_name}")

    # Label sumbu x dipasang sesuai nama variabel yang divisualisasikan.
    plt.xlabel(variable_name)

    # Label sumbu y dipasang untuk menunjukkan derajat keanggotaan fuzzy.
    plt.ylabel("Membership Degree")

    # Legenda ditampilkan agar setiap kurva dapat diidentifikasi.
    plt.legend()

    # Grid diaktifkan agar titik perpotongan dan perubahan kurva lebih mudah dibaca.
    plt.grid(True)

    # Jika path penyimpanan diberikan, gambar akan disimpan ke file.
    if save_path:
        # Gambar disimpan dengan resolusi tinggi agar tetap jelas saat dibuka ulang.
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    # Plot ditampilkan ke layar agar dapat diamati secara langsung.
    plt.show()


# Fungsi ini menggambar seluruh membership function baseline
# untuk setiap variabel input.
def plot_all_baseline_memberships(output_dir=None):
    # Dictionary ini menyimpan rentang domain setiap variabel
    # agar kurva digambar pada skala yang sesuai.
    ranges = {
        "temperature": np.linspace(18, 40, 200),
        "humidity": np.linspace(30, 90, 200),
        "soil_moisture": np.linspace(10, 80, 200)
    }

    # Setiap variabel diproses satu per satu untuk dibuatkan plot terpisah.
    for variable_name, x_range in ranges.items():
        # Figure baru dibuat untuk variabel saat ini.
        plt.figure(figsize=(8, 5))

        # Seluruh label membership baseline untuk variabel saat ini digambar.
        for label, params in DEFAULT_MEMBERSHIP_PARAMS[variable_name].items():
            # Kurva untuk label saat ini digambar dengan fungsi pembantu.
            plot_triangular_curve(x_range, params, label)

        # Judul plot dipasang untuk menunjukkan bahwa kurva ini adalah baseline.
        plt.title(f"{variable_name.capitalize()} Membership - Before Optimization")

        # Label sumbu x dipasang sesuai nama variabel.
        plt.xlabel(variable_name)

        # Label sumbu y dipasang untuk menunjukkan derajat keanggotaan.
        plt.ylabel("Membership Degree")

        # Legenda ditampilkan agar setiap kurva label dapat dibedakan.
        plt.legend()

        # Grid diaktifkan agar bentuk kurva dan overlap mudah diamati.
        plt.grid(True)

        # Jika folder output diberikan, plot akan disimpan ke file.
        if output_dir:
            # Folder output dibuat jika belum tersedia.
            os.makedirs(output_dir, exist_ok=True)

            # Path file dibentuk menggunakan nama variabel agar hasil tersusun rapi.
            save_path = os.path.join(output_dir, f"{variable_name}_before.png")

            # Gambar disimpan dengan resolusi tinggi.
            plt.savefig(save_path, dpi=300, bbox_inches="tight")

        # Plot ditampilkan ke layar agar bisa diamati langsung.
        plt.show()


# Fungsi ini menggambar perbandingan membership function
# sebelum dan sesudah optimasi untuk seluruh variabel.
def plot_all_comparisons(best_membership_params, output_dir=None):
    # Jika output_dir tersedia, folder dipastikan ada sebelum penyimpanan file dilakukan.
    os.makedirs(output_dir, exist_ok=True) if output_dir else None

    # Dictionary ini mendefinisikan domain x untuk setiap variabel input.
    ranges = {
        "temperature": np.linspace(18, 40, 200),
        "humidity": np.linspace(30, 90, 200),
        "soil_moisture": np.linspace(10, 80, 200)
    }

    # Setiap variabel diproses satu per satu.
    for variable_name, x_range in ranges.items():
        # Path penyimpanan diinisialisasi sebagai None sebelum dicek.
        save_path = None

        # Jika output_dir diberikan, path file hasil akan dibentuk.
        if output_dir:
            # Nama file dibuat berdasarkan nama variabel agar mudah dikenali.
            save_path = os.path.join(output_dir, f"{variable_name}_comparison.png")

        # Fungsi pembanding dipanggil untuk menggambar
        # kurva before dan after pada variabel saat ini.
        plot_membership_comparison(
            variable_name=variable_name,
            before_params=DEFAULT_MEMBERSHIP_PARAMS[variable_name],
            after_params=best_membership_params[variable_name],
            x_range=x_range,
            save_path=save_path
        )


# Fungsi ini menggambar riwayat nilai MSE terbaik pada setiap generasi
# untuk memantau perkembangan optimasi.
def plot_ga_history(history_best_mse, save_path=None):
    # Figure baru dibuat agar grafik perkembangan error terpisah dari plot lainnya.
    plt.figure(figsize=(8, 5))

    # Sumbu x dibentuk dari urutan generasi,
    # sedangkan sumbu y diisi dengan MSE terbaik pada tiap generasi.
    plt.plot(range(1, len(history_best_mse) + 1), history_best_mse)

    # Judul dipasang untuk menjelaskan isi grafik.
    plt.title("Best MSE per Generation")

    # Sumbu x diberi label generasi karena menunjukkan urutan iterasi evolusi.
    plt.xlabel("Generation")

    # Sumbu y diberi label Best MSE karena menunjukkan error terbaik yang dicapai.
    plt.ylabel("Best MSE")

    # Grid diaktifkan agar tren penurunan error lebih mudah diamati.
    plt.grid(True)

    # Jika path penyimpanan diberikan, grafik akan disimpan ke file.
    if save_path:
        # Grafik disimpan dengan resolusi tinggi agar tetap jelas saat dibuka ulang.
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    # Grafik ditampilkan ke layar agar perkembangan optimasi dapat langsung dilihat.
    plt.show()