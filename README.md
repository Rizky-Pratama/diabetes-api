# Diabetes Prediction API

API prediksi risiko diabetes berbasis FastAPI. API ini menerima data kesehatan dasar, memprosesnya dengan model machine learning yang tersimpan di `model/diabetes_model.pkl`, lalu mengembalikan hasil prediksi, label risiko, dan probabilitas.

## Fitur

- Endpoint pengecekan status API.
- Endpoint prediksi risiko diabetes.
- Validasi input menggunakan Pydantic.
- Response terstruktur berisi `prediction`, `risk_label`, dan `probability`.

## Struktur Proyek

```text
diabetes-api/
|-- main.py
|-- requirements.txt
|-- README.md
`-- model/
    `-- diabetes_model.pkl
```

## Kebutuhan

- Python 3.10 atau lebih baru
- pip
- Model machine learning pada path `model/diabetes_model.pkl`

Dependensi utama:

- FastAPI
- Uvicorn
- Pandas
- Scikit-learn

## Instalasi

1. Masuk ke folder proyek:

```bash
cd diabetes-api
```

2. Buat virtual environment:

```bash
python -m venv .venv
```

3. Aktifkan virtual environment.

Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

Command Prompt:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

4. Install dependensi:

```bash
pip install -r requirements.txt
```

## Menjalankan API

Jalankan server dengan perintah:

```bash
python main.py
```

Secara default API berjalan di:

```text
http://127.0.0.1:8002
```

Alternatif menggunakan Uvicorn langsung:

```bash
uvicorn main:app --host 127.0.0.1 --port 8002 --reload
```

Dokumentasi interaktif tersedia di:

```text
http://127.0.0.1:8002/docs
```

## Endpoint

### GET `/`

Mengecek apakah API berjalan.

Contoh response:

```json
{
  "message": "Diabetes Prediction API is running"
}
```

### POST `/predict`

Melakukan prediksi risiko diabetes.

Contoh request:

```json
{
  "glucose": 120,
  "blood_pressure": 70,
  "insulin": 80,
  "bmi": 28.5,
  "age": 45
}
```

Field request:

| Field | Tipe | Keterangan |
| --- | --- | --- |
| `glucose` | float | Nilai kadar glukosa, minimal 0 |
| `blood_pressure` | float | Tekanan darah, minimal 0 |
| `insulin` | float | Nilai insulin, minimal 0 |
| `bmi` | float | Body Mass Index, minimal 0 |
| `age` | int | Usia pasien, minimal 1 |

Contoh response:

```json
{
  "prediction": 1,
  "risk_label": "Risiko Sedang",
  "probability": 0.5421
}
```

Field response:

| Field | Tipe | Keterangan |
| --- | --- | --- |
| `prediction` | int | `1` untuk berisiko diabetes, `0` untuk tidak berisiko |
| `risk_label` | string | Label risiko: `Risiko Rendah`, `Risiko Sedang`, atau `Risiko Tinggi` |
| `probability` | float | Probabilitas risiko diabetes, dibulatkan 4 angka desimal |

## Aturan Label Risiko

| Probabilitas | Label |
| --- | --- |
| `>= 0.7` | Risiko Tinggi |
| `>= 0.4` dan `< 0.7` | Risiko Sedang |
| `< 0.4` | Risiko Rendah |

## Contoh cURL

```bash
curl -X POST http://127.0.0.1:8002/predict \
  -H "Content-Type: application/json" \
  -d '{
    "glucose": 120,
    "blood_pressure": 70,
    "insulin": 80,
    "bmi": 28.5,
    "age": 45
  }'
```

## Catatan Model

API akan memuat model dari file:

```text
model/diabetes_model.pkl
```

Jika file model tidak tersedia atau gagal dimuat, endpoint `/predict` akan mengembalikan error `500` dengan detail:

```text
Model belum tersedia.
```

