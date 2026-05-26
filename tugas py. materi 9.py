# Program filter email spam menggunakan set

# Daftar kata-kata yang sering muncul di email spam (disimpan dalam set)
kata_spam = {"promo", "diskon", "hadiah", "gratis", "menang", "klik", "penawaran"}

# Fungsi untuk memeriksa apakah email termasuk spam
def cek_spam(email):
    # Mengubah email menjadi huruf kecil semua, lalu memisahkan kata-kata
    kata_kata = set(email.lower().split())
    
    # Cek apakah ada kata dalam email yang termasuk kata_spam
    if kata_kata & kata_spam:  # irisan antara dua set
        return True
    else:
        return False

# Contoh penggunaan
email1 = "Selamat anda mendapatkan hadiah besar, klik link ini!"
email2 = "Rapat besok jam 10 pagi di ruang rapat utama"
email3 = "Promo spesial! Diskon 50% untuk semua produk"

# Pengujian
print("Email 1:", email1)
print("Apakah spam?", "Ya" if cek_spam(email1) else "Tidak")
print()

print("Email 2:", email2)
print("Apakah spam?", "Ya" if cek_spam(email2) else "Tidak")
print()

print("Email 3:", email3)
print("Apakah spam?", "Ya" if cek_spam(email3) else "Tidak")
