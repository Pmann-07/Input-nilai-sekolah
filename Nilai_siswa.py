import mysql.connector

try : #Expection handling jika tak error
    # 1. Menghubungkan XAMPP dengan python
    db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="data_nilai_siswa"
)
    cursor = db.cursor()

    print ("++++ INPUT NILAI SISWA SMA NEGERI 1 ++++")

    # 2. Input data untuk siswa
    NIS = input("Masukkan NIS :")
    nama = input("Masukkan nama siswa :")
    JK = input("Jenis kelamin (L/P) :").upper()

    # 3. Input nilai siswa (menggunakan expection handling jika error)
    t1 = float(input("Nilai Tugas 1 : "))
    t2 = float(input("Nilai Tugas 2 : "))
    t3 = float(input("Nilai Tugas 3 : "))
    uts = float(input("Nilai UTS    : "))
    uas = float(input("Nilai UAS    : "))

    # 4. Logika hitung nilai akhir pada python
    Rata_tugas = (t1 + t2 + t3) / 3
    Nilai_akhir = (Rata_tugas * 0.30) + (uts * 0.30) + (uas * 0.40)

    # 5. Simpan ke tabel Mysql (Rawan error jika nis kembar)
    perintah_sql = """INSERT INTO nilai_sma
    (NIS, nama_siswa, jenis_kelamin, tugas_1, tugas_2, tugas_3, uts, uas, Nilai_akhir) 
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"""

    nilai_sma = (NIS, nama, JK, t1, t2, t3, uts, uas, Nilai_akhir)

    cursor.execute(perintah_sql, nilai_sma)
    db.commit()

    print("\nDATA MASUK BOSKU!")
    print(f"Nama: {nama} | Nilai Akhir: {Nilai_akhir:.2f}\n")

    # 6. Tampilkan semua data dari database
    print("=== DAFTAR NILAI DI DATABASE ===")
    cursor.execute("SELECT * FROM nilai_sma")
    for siswa in cursor.fetchall():
        print(f"NIS: {siswa[0]} | Nama: {siswa[1]} | Nilai Akhir: {siswa[8]}")

# Bagian expection handling jika salah data
except ValueError:
    print("\nPake angka mas, jangan huruf")

except mysql.connector.IntegrityError:
    print(f"\n⚠️ Error Database: NIS '{NIS}' sudah terdaftar!.")

except mysql.connector.Error as err:
    print(f"\nGagal terhubung atau error MySQL: {err}")
    print("Mohon nyalakan mysql dan apache terlebih dahulu!")

finally :
    # Tutup koneksi database agar aman
    if 'db' in locals() and db. is_connected() :
        cursor.close()
        
    