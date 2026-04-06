# Modul copy digunakan untuk menyalin struktur data bertingkat
# tanpa mempertahankan referensi ke objek aslinya.
import copy

# Modul random digunakan untuk proses acak seperti inisialisasi,
# seleksi parent, crossover, dan mutasi.
import random

# NumPy digunakan untuk operasi numerik seperti pengurutan indeks
# dan pengaturan seed numerik.
import numpy as np

# Fungsi clip_triangle diimpor untuk memastikan parameter segitiga
# tetap berada dalam domain variabel dan urut secara valid.
from membership import clip_triangle

# Parameter membership default diimpor sebagai titik awal solusi,
# sedangkan predict_dataset dipakai untuk mengevaluasi kualitas solusi.
from fuzzy_system import DEFAULT_MEMBERSHIP_PARAMS, predict_dataset

# Metrik mean_squared_error diimpor sebagai dasar evaluasi error prediksi.
from evaluation import mean_squared_error

# Seed pada modul random diatur agar proses stokastik lebih konsisten
# saat program dijalankan ulang.
random.seed(42)

# Seed pada NumPy juga diatur agar komponen acak berbasis NumPy
# memiliki hasil yang konsisten.
np.random.seed(42)

# Dictionary ini menyimpan batas domain setiap variabel input
# agar membership hasil optimasi tetap realistis.
VARIABLE_BOUNDS = {
    # Suhu dibatasi pada rentang 18 sampai 40 sesuai domain data.
    "temperature": (18, 40),
    # Kelembaban udara dibatasi pada rentang 30 sampai 90.
    "humidity": (30, 90),
    # Kelembaban tanah dibatasi pada rentang 10 sampai 80.
    "soil_moisture": (10, 80)
}

# Dictionary ini menentukan label fuzzy yang akan dioptimasi
# untuk setiap variabel input.
FUZZY_LABELS = {
    # Variabel temperature memiliki tiga label fuzzy.
    "temperature": ["low", "medium", "high"],
    # Variabel humidity memiliki tiga label fuzzy.
    "humidity": ["low", "medium", "high"],
    # Variabel soil_moisture memiliki tiga label fuzzy.
    "soil_moisture": ["dry", "normal", "wet"]
}


# Fungsi ini meratakan struktur membership yang berbentuk dictionary
# menjadi satu list 1 dimensi agar mudah diproses oleh GA.
def flatten_membership_params(membership_params):
    # List kosong disiapkan untuk menampung seluruh gen.
    chromosome = []

    # Iterasi dilakukan pada setiap variabel sesuai urutan label yang telah ditetapkan.
    for variable, labels in FUZZY_LABELS.items():
        # Iterasi dilakukan pada setiap label fuzzy dalam variabel tersebut.
        for label in labels:
            # Tiga titik segitiga dari label saat ini ditambahkan ke kromosom.
            chromosome.extend(membership_params[variable][label])

    # Kromosom 1 dimensi dikembalikan sebagai representasi individu.
    return chromosome


# Fungsi ini mengubah kromosom 1 dimensi kembali ke struktur dictionary
# agar dapat digunakan oleh sistem fuzzy.
def unflatten_membership_params(chromosome):
    # Struktur default disalin agar format hasil tetap konsisten.
    membership_params = copy.deepcopy(DEFAULT_MEMBERSHIP_PARAMS)

    # Indeks awal disiapkan untuk membaca gen secara berurutan.
    index = 0

    # Iterasi dilakukan pada setiap variabel sesuai urutan yang sama seperti flatten.
    for variable, labels in FUZZY_LABELS.items():
        # Batas bawah dan atas domain diambil untuk variabel saat ini.
        lower_bound, upper_bound = VARIABLE_BOUNDS[variable]

        # Iterasi dilakukan pada setiap label fuzzy dalam variabel tersebut.
        for label in labels:
            # Tiga gen berturut-turut diambil sebagai satu triangle membership.
            triangle = chromosome[index:index + 3]

            # Triangle diperbaiki agar tetap berada dalam domain dan urut secara valid.
            triangle = clip_triangle(triangle, lower_bound, upper_bound)

            # Triangle yang telah diperbaiki dimasukkan kembali ke struktur dictionary.
            membership_params[variable][label] = triangle

            # Indeks digeser tiga langkah untuk membaca triangle berikutnya.
            index += 3

    # Struktur membership lengkap dikembalikan agar siap digunakan untuk inferensi fuzzy.
    return membership_params


# Fungsi ini membuat satu individu awal dengan menambahkan variasi kecil
# di sekitar parameter baseline.
def create_individual():
    # Parameter baseline disalin agar modifikasi tidak mengubah konfigurasi default.
    base_params = copy.deepcopy(DEFAULT_MEMBERSHIP_PARAMS)

    # Parameter baseline diratakan menjadi kromosom 1 dimensi.
    chromosome = flatten_membership_params(base_params)

    # List kosong disiapkan untuk menampung gen yang telah diberi variasi.
    mutated = []

    # Setiap gen diproses satu per satu untuk diberi noise kecil.
    for gene_index, gene_value in enumerate(chromosome):
        # Noise acak kecil dihasilkan agar populasi awal memiliki keragaman.
        noise = random.uniform(-3.0, 3.0)

        # Nilai gen baru dibentuk dari gen awal ditambah noise.
        mutated.append(gene_value + noise)

    # Kromosom hasil variasi dikembalikan ke bentuk struktur membership yang valid.
    membership_params = unflatten_membership_params(mutated)

    # Struktur membership yang valid diratakan kembali menjadi kromosom final.
    return flatten_membership_params(membership_params)


# Fungsi ini membentuk populasi awal dengan sejumlah individu acak.
def initialize_population(population_size):
    # List populasi diisi dengan individu hasil create_individual sebanyak population_size.
    return [create_individual() for _ in range(population_size)]


# Fungsi ini mengevaluasi satu individu berdasarkan error prediksi terhadap data.
def evaluate_individual(individual, dataframe):
    # Kromosom individu diubah kembali menjadi parameter membership yang dapat dipakai sistem fuzzy.
    membership_params = unflatten_membership_params(individual)

    # Prediksi untuk seluruh data dihitung menggunakan parameter individu saat ini.
    predictions = predict_dataset(dataframe, membership_params=membership_params)

    # Nilai target aktual diambil dari kolom durasi penyiraman ideal.
    y_true = dataframe["ideal_watering_duration_min"].values

    # Mean Squared Error dihitung untuk mengukur rata-rata kuadrat selisih prediksi terhadap target.
    mse = mean_squared_error(y_true, predictions)

    # Fitness dibentuk sebagai invers dari error agar error kecil menghasilkan fitness besar.
    fitness = 1.0 / (mse + 1e-6)

    # Fitness dan MSE dikembalikan karena keduanya dipakai pada tahap seleksi dan pelaporan.
    return fitness, mse


# Fungsi ini memilih parent menggunakan tournament selection
# agar individu dengan fitness lebih baik memiliki peluang lebih tinggi untuk terpilih.
def tournament_selection(population, fitness_scores, tournament_size=3):
    # Beberapa indeks individu dipilih acak sebagai peserta turnamen kecil.
    selected_indices = random.sample(range(len(population)), tournament_size)

    # Indeks pertama dijadikan kandidat terbaik sementara.
    best_index = selected_indices[0]

    # Peserta turnamen lain dibandingkan satu per satu.
    for idx in selected_indices[1:]:
        # Jika fitness peserta saat ini lebih tinggi, kandidat terbaik diperbarui.
        if fitness_scores[idx] > fitness_scores[best_index]:
            best_index = idx

    # Individu terbaik dari turnamen dikembalikan sebagai salinan.
    return population[best_index][:]


# Fungsi ini melakukan single-point crossover
# untuk menukar sebagian gen antara dua parent.
def single_point_crossover(parent1, parent2, crossover_rate=0.8):
    # Bilangan acak dibandingkan dengan probabilitas crossover
    # untuk menentukan apakah rekombinasi dilakukan.
    if random.random() > crossover_rate:
        # Jika crossover tidak dilakukan, kedua parent dikembalikan tanpa perubahan.
        return parent1[:], parent2[:]

    # Titik potong dipilih secara acak di tengah kromosom.
    crossover_point = random.randint(1, len(parent1) - 2)

    # Child pertama dibentuk dari bagian awal parent1 dan bagian akhir parent2.
    child1 = parent1[:crossover_point] + parent2[crossover_point:]

    # Child kedua dibentuk dari bagian awal parent2 dan bagian akhir parent1.
    child2 = parent2[:crossover_point] + parent1[crossover_point:]

    # Dua child hasil crossover dikembalikan.
    return child1, child2


# Fungsi ini melakukan mutasi pada kromosom
# agar pencarian tidak cepat terjebak pada solusi lokal.
def mutate(individual, mutation_rate=0.1, mutation_scale=2.0):
    # Salinan individu dibuat agar perubahan tidak mengubah referensi asli.
    mutated = individual[:]

    # Setiap gen diperiksa satu per satu apakah akan dimutasi.
    for i in range(len(mutated)):
        # Bilangan acak dibandingkan dengan mutation_rate untuk menentukan mutasi.
        if random.random() < mutation_rate:
            # Jika mutasi terjadi, gen digeser sedikit dengan noise acak.
            mutated[i] += random.uniform(-mutation_scale, mutation_scale)

    # Kromosom hasil mutasi dikembalikan ke struktur membership agar diperbaiki.
    repaired = unflatten_membership_params(mutated)

    # Struktur membership yang telah diperbaiki diratakan kembali menjadi kromosom valid.
    return flatten_membership_params(repaired)


# Fungsi utama ini menjalankan seluruh proses optimasi Genetic Algorithm.
def run_genetic_algorithm(dataframe,
                          population_size=30,
                          generations=40,
                          crossover_rate=0.8,
                          mutation_rate=0.1,
                          mutation_scale=1.5,
                          elitism_count=2):
    # Populasi awal dibentuk sebagai sekumpulan kandidat solusi.
    population = initialize_population(population_size)

    # List ini menyimpan riwayat MSE terbaik per generasi.
    best_history = []

    # Variabel ini akan menyimpan individu terbaik global selama proses evolusi.
    best_individual = None

    # Fitness terbaik diinisialisasi ke nilai kecil agar solusi valid pertama dapat menggantikannya.
    best_fitness = -1.0

    # MSE terbaik diinisialisasi ke tak hingga agar error lebih kecil mudah terdeteksi.
    best_mse = float("inf")

    # Proses evolusi dijalankan sebanyak jumlah generasi yang ditentukan.
    for generation in range(generations):
        # List ini menyimpan fitness seluruh individu pada generasi saat ini.
        fitness_scores = []

        # List ini menyimpan MSE seluruh individu pada generasi saat ini.
        mse_scores = []

        # Seluruh individu pada populasi dievaluasi satu per satu.
        for individual in population:
            # Fitness dan MSE individu saat ini dihitung berdasarkan kualitas prediksi.
            fitness, mse = evaluate_individual(individual, dataframe)

            # Fitness individu disimpan untuk proses seleksi.
            fitness_scores.append(fitness)

            # MSE individu disimpan untuk proses pengurutan dan elitism.
            mse_scores.append(mse)

            # Jika fitness individu lebih baik dari fitness terbaik global, solusi global diperbarui.
            if fitness > best_fitness:
                # Fitness terbaik global diperbarui.
                best_fitness = fitness

                # MSE terbaik global diperbarui agar sesuai dengan fitness terbaik.
                best_mse = mse

                # Individu terbaik global disalin agar aman dari perubahan generasi berikutnya.
                best_individual = individual[:]

        # MSE terbaik global saat ini disimpan ke riwayat perkembangan.
        best_history.append(best_mse)

        # Indeks populasi diurutkan berdasarkan MSE dari yang terkecil ke terbesar.
        sorted_indices = np.argsort(mse_scores)

        # Individu elit disalin langsung ke populasi baru agar solusi terbaik tidak hilang.
        new_population = [population[idx][:] for idx in sorted_indices[:elitism_count]]

        # Populasi baru diisi hingga mencapai ukuran yang diinginkan.
        while len(new_population) < population_size:
            # Parent pertama dipilih melalui tournament selection.
            parent1 = tournament_selection(population, fitness_scores)

            # Parent kedua dipilih melalui tournament selection.
            parent2 = tournament_selection(population, fitness_scores)

            # Dua child dibentuk melalui crossover antara parent1 dan parent2.
            child1, child2 = single_point_crossover(parent1, parent2, crossover_rate)

            # Child pertama dimutasi untuk memperluas eksplorasi ruang solusi.
            child1 = mutate(child1, mutation_rate, mutation_scale)

            # Child kedua dimutasi untuk alasan yang sama.
            child2 = mutate(child2, mutation_rate, mutation_scale)

            # Child pertama ditambahkan ke populasi baru.
            new_population.append(child1)

            # Child kedua hanya ditambahkan jika kapasitas populasi masih tersedia.
            if len(new_population) < population_size:
                new_population.append(child2)

        # Populasi lama diganti dengan populasi baru hasil evolusi.
        population = new_population

        # Progres generasi dicetak agar perkembangan nilai error dapat dipantau.
        print(f"Generasi {generation + 1}/{generations} | Best MSE: {best_mse:.4f}")

    # Individu terbaik global diubah kembali ke struktur membership function.
    best_membership_params = unflatten_membership_params(best_individual)

    # Hasil akhir dikembalikan dalam bentuk dictionary agar mudah dipakai oleh tahap berikutnya.
    return {
        # Kromosom terbaik global disimpan untuk referensi.
        "best_individual": best_individual,
        # Struktur membership terbaik disimpan untuk proses prediksi dan visualisasi.
        "best_membership_params": best_membership_params,
        # Fitness terbaik global disimpan sebagai ringkasan kualitas solusi.
        "best_fitness": best_fitness,
        # MSE terbaik global disimpan sebagai ukuran error akhir.
        "best_mse": best_mse,
        # Riwayat MSE terbaik per generasi disimpan untuk analisis konvergensi.
        "history_best_mse": best_history
    }