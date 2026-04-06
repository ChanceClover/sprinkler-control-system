# File ini berisi kumpulan aturan fuzzy (rule base)
# yang digunakan dalam proses inferensi untuk menentukan output sistem.

# RULES merupakan list yang berisi sekumpulan rule fuzzy.
RULES = [
    {
        # Bagian antecedent menyatakan kondisi input
        # berupa kombinasi label fuzzy dari setiap variabel.
        "antecedent": {
            # Kondisi suhu tinggi digunakan sebagai indikator lingkungan panas.
            "temperature": "high",
            # Kelembaban udara rendah menunjukkan kondisi kering di udara.
            "humidity": "low",
            # Kelembaban tanah rendah menunjukkan tanah kekurangan air.
            "soil_moisture": "dry"
        },
        # Bagian consequent menentukan output sistem
        # berupa label durasi penyiraman yang sesuai dengan kondisi input.
        "consequent": "long"
    },
    {
        # Kondisi suhu tinggi dengan kelembaban udara sedang dan tanah kering
        # masih membutuhkan durasi penyiraman yang tinggi.
        "antecedent": {
            "temperature": "high",
            "humidity": "medium",
            "soil_moisture": "dry"
        },
        "consequent": "long"
    },
    {
        # Suhu sedang dengan udara kering dan tanah kering
        # tetap memerlukan penyiraman intensif.
        "antecedent": {
            "temperature": "medium",
            "humidity": "low",
            "soil_moisture": "dry"
        },
        "consequent": "long"
    },
    {
        # Kondisi seimbang antara suhu, kelembaban udara, dan tanah
        # menghasilkan kebutuhan penyiraman sedang.
        "antecedent": {
            "temperature": "medium",
            "humidity": "medium",
            "soil_moisture": "normal"
        },
        "consequent": "medium"
    },
    {
        # Suhu rendah dengan kondisi udara dan tanah basah
        # menyebabkan kebutuhan air menjadi rendah.
        "antecedent": {
            "temperature": "low",
            "humidity": "high",
            "soil_moisture": "wet"
        },
        "consequent": "short"
    },
    {
        # Suhu rendah dengan kelembaban udara sedang dan tanah basah
        # tetap menghasilkan durasi penyiraman pendek.
        "antecedent": {
            "temperature": "low",
            "humidity": "medium",
            "soil_moisture": "wet"
        },
        "consequent": "short"
    },
    {
        # Suhu tinggi dengan udara lembab tetapi tanah tidak terlalu kering
        # menghasilkan durasi penyiraman sedang.
        "antecedent": {
            "temperature": "high",
            "humidity": "high",
            "soil_moisture": "normal"
        },
        "consequent": "medium"
    },
    {
        # Suhu rendah dengan kondisi udara dan tanah kering
        # masih memerlukan penyiraman dengan intensitas sedang.
        "antecedent": {
            "temperature": "low",
            "humidity": "low",
            "soil_moisture": "dry"
        },
        "consequent": "medium"
    },
    {
        # Suhu sedang dengan kelembaban udara tinggi dan tanah basah
        # menghasilkan kebutuhan penyiraman yang rendah.
        "antecedent": {
            "temperature": "medium",
            "humidity": "high",
            "soil_moisture": "wet"
        },
        "consequent": "short"
    },
    {
        # Suhu tinggi dengan udara kering dan tanah normal
        # tetap membutuhkan penyiraman yang cukup tinggi.
        "antecedent": {
            "temperature": "high",
            "humidity": "low",
            "soil_moisture": "normal"
        },
        "consequent": "long"
    },
    {
        # Suhu sedang dengan udara sedang dan tanah basah
        # menghasilkan durasi penyiraman pendek.
        "antecedent": {
            "temperature": "medium",
            "humidity": "medium",
            "soil_moisture": "wet"
        },
        "consequent": "short"
    },
    {
        # Suhu rendah dengan kelembaban udara sedang dan tanah normal
        # menghasilkan durasi penyiraman sedang.
        "antecedent": {
            "temperature": "low",
            "humidity": "medium",
            "soil_moisture": "normal"
        },
        "consequent": "medium"
    }
]