# NumPy diimpor untuk mendukung operasi numerik yang konsisten dan efisien.
import numpy as np

# Fungsi triangular_membership diimpor untuk menghitung derajat keanggotaan
# setiap nilai input terhadap himpunan fuzzy berbentuk segitiga.
from membership import triangular_membership

# RULES diimpor sebagai basis aturan fuzzy yang akan dipakai pada tahap inferensi.
from rules import RULES

# Dictionary ini menyimpan parameter awal membership function untuk setiap variabel input.
DEFAULT_MEMBERSHIP_PARAMS = {
    # Variabel temperature dibagi menjadi tiga label fuzzy.
    "temperature": {
        # Label low menggunakan shoulder kiri untuk mewakili suhu rendah.
        "low": [18, 18, 26],
        # Label medium menggunakan segitiga tengah untuk mewakili suhu sedang.
        "medium": [22, 29, 35],
        # Label high menggunakan shoulder kanan untuk mewakili suhu tinggi.
        "high": [30, 40, 40]
    },
    # Variabel humidity dibagi menjadi tiga label fuzzy.
    "humidity": {
        # Label low mewakili kelembaban udara rendah.
        "low": [30, 30, 50],
        # Label medium mewakili kelembaban udara sedang.
        "medium": [40, 60, 75],
        # Label high mewakili kelembaban udara tinggi.
        "high": [65, 90, 90]
    },
    # Variabel soil_moisture dibagi menjadi tiga label fuzzy.
    "soil_moisture": {
        # Label dry mewakili kondisi tanah kering.
        "dry": [10, 10, 35],
        # Label normal mewakili kondisi tanah dengan kelembaban sedang.
        "normal": [25, 45, 60],
        # Label wet mewakili kondisi tanah basah.
        "wet": [50, 80, 80]
    }
}

# Dictionary ini menyimpan representasi crisp dari kategori output fuzzy.
DEFAULT_OUTPUT_VALUES = {
    # Nilai 5.0 digunakan untuk mewakili durasi penyiraman pendek.
    "short": 5.0,
    # Nilai 13.0 digunakan untuk mewakili durasi penyiraman sedang.
    "medium": 13.0,
    # Nilai 22.0 digunakan untuk mewakili durasi penyiraman panjang.
    "long": 22.0
}


# Fungsi ini mengubah input numerik menjadi derajat keanggotaan fuzzy
# untuk seluruh label pada setiap variabel.
def fuzzify_inputs(temp, humidity, soil_moisture, membership_params):
    # Dictionary kosong disiapkan untuk menyimpan hasil fuzzifikasi.
    fuzzified = {
        # Bagian ini menyimpan hasil fuzzifikasi variabel temperature.
        "temperature": {},
        # Bagian ini menyimpan hasil fuzzifikasi variabel humidity.
        "humidity": {},
        # Bagian ini menyimpan hasil fuzzifikasi variabel soil_moisture.
        "soil_moisture": {}
    }

    # Seluruh label pada variabel temperature diproses satu per satu.
    for label, params in membership_params["temperature"].items():
        # Derajat keanggotaan temperature dihitung terhadap parameter segitiga label yang sesuai.
        fuzzified["temperature"][label] = triangular_membership(temp, *params)

    # Seluruh label pada variabel humidity diproses satu per satu.
    for label, params in membership_params["humidity"].items():
        # Derajat keanggotaan humidity dihitung terhadap parameter segitiga label yang sesuai.
        fuzzified["humidity"][label] = triangular_membership(humidity, *params)

    # Seluruh label pada variabel soil_moisture diproses satu per satu.
    for label, params in membership_params["soil_moisture"].items():
        # Derajat keanggotaan soil_moisture dihitung terhadap parameter segitiga label yang sesuai.
        fuzzified["soil_moisture"][label] = triangular_membership(soil_moisture, *params)

    # Hasil fuzzifikasi dikembalikan agar dapat digunakan dalam evaluasi rule.
    return fuzzified


# Fungsi ini mengevaluasi seluruh rule fuzzy berdasarkan hasil fuzzifikasi.
def apply_rules(fuzzified_inputs, output_values):
    # List kosong disiapkan untuk menyimpan hasil aktivasi setiap rule.
    rule_results = []

    # Seluruh rule pada basis aturan diproses satu per satu.
    for rule in RULES:
        # Label temperature yang dibutuhkan rule diambil dari antecedent.
        temp_label = rule["antecedent"]["temperature"]
        # Label humidity yang dibutuhkan rule diambil dari antecedent.
        hum_label = rule["antecedent"]["humidity"]
        # Label soil_moisture yang dibutuhkan rule diambil dari antecedent.
        soil_label = rule["antecedent"]["soil_moisture"]
        # Label konsekuen output diambil dari rule.
        consequent_label = rule["consequent"]

        # Kekuatan rule dihitung dengan operator minimum
        # untuk merepresentasikan operasi logika AND pada fuzzy Mamdani.
        rule_strength = min(
            fuzzified_inputs["temperature"][temp_label],
            fuzzified_inputs["humidity"][hum_label],
            fuzzified_inputs["soil_moisture"][soil_label]
        )

        # Label konsekuen diubah menjadi nilai crisp berdasarkan dictionary output.
        consequent_value = output_values[consequent_label]
        # Pasangan kekuatan rule dan nilai output crisp disimpan untuk proses defuzzifikasi.
        rule_results.append((rule_strength, consequent_value))

    # Seluruh hasil rule dikembalikan sebagai input ke tahap defuzzifikasi.
    return rule_results


# Fungsi ini mengubah sekumpulan hasil rule menjadi satu output crisp.
def defuzzify(rule_results, default_value=13.0):
    # Total kekuatan seluruh rule dihitung sebagai dasar normalisasi weighted average.
    total_strength = sum(strength for strength, _ in rule_results)

    # Jika tidak ada rule yang aktif, nilai default dikembalikan
    # agar sistem tetap menghasilkan output yang stabil.
    if total_strength == 0:
        return default_value

    # Penjumlahan berbobot dihitung dari kekuatan rule dikalikan nilai output crisp.
    weighted_sum = sum(strength * value for strength, value in rule_results)
    # Output akhir dihitung sebagai weighted average dari seluruh rule yang aktif.
    return weighted_sum / total_strength


# Fungsi ini menjalankan seluruh alur inferensi fuzzy untuk satu sampel input.
def fuzzy_inference(temp, humidity, soil_moisture,
                    membership_params=None,
                    output_values=None):
    # Jika parameter membership tidak diberikan, parameter default akan digunakan.
    if membership_params is None:
        membership_params = DEFAULT_MEMBERSHIP_PARAMS

    # Jika nilai output crisp tidak diberikan, konfigurasi default akan digunakan.
    if output_values is None:
        output_values = DEFAULT_OUTPUT_VALUES

    # Tahap fuzzifikasi mengubah input numerik menjadi derajat keanggotaan fuzzy.
    fuzzified_inputs = fuzzify_inputs(temp, humidity, soil_moisture, membership_params)
    # Tahap evaluasi rule menghasilkan daftar rule yang aktif beserta kekuatannya.
    rule_results = apply_rules(fuzzified_inputs, output_values)
    # Tahap defuzzifikasi menghasilkan satu nilai crisp dari keseluruhan rule aktif.
    crisp_output = defuzzify(rule_results, default_value=output_values["medium"])

    # Nilai crisp akhir dikembalikan sebagai hasil prediksi.
    return crisp_output


# Fungsi ini memproses seluruh baris data dan mengembalikan daftar prediksi.
def predict_dataset(dataframe, membership_params=None, output_values=None):
    # List kosong disiapkan untuk menyimpan seluruh hasil prediksi.
    predictions = []

    # Setiap baris data diproses satu per satu agar semua sampel memperoleh prediksi.
    for _, row in dataframe.iterrows():
        # Prediksi dihitung menggunakan nilai temperature, humidity, dan soil_moisture dari baris saat ini.
        prediction = fuzzy_inference(
            row["temperature_c"],
            row["humidity_pct"],
            row["soil_moisture_pct"],
            membership_params=membership_params,
            output_values=output_values
        )
        # Hasil prediksi ditambahkan ke list dengan urutan yang sama seperti data input.
        predictions.append(prediction)

    # Seluruh prediksi dikembalikan untuk evaluasi lebih lanjut.
    return predictions