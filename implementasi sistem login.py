import hashlib
import json
import os

FILE_USER = "users.json"

# Membuat file JSON jika belum ada
if not os.path.exists(FILE_USER):
    with open(FILE_USER, "w") as file:
        json.dump({}, file)

# Fungsi hash MD5
def hash_md5(password):
    return hashlib.md5(password.encode()).hexdigest()

# Fungsi hash SHA-256
def hash_sha256(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Registrasi akun
def registrasi():
    username = input("Masukkan Username: ")
    password = input("Masukkan Password: ")

    md5_hash = hash_md5(password)
    sha256_hash = hash_sha256(password)

    with open(FILE_USER, "r") as file:
        users = json.load(file)

    if username in users:
        print("Username sudah digunakan!")
        return

    users[username] = {
        "md5": md5_hash,
        "sha256": sha256_hash
    }

    with open(FILE_USER, "w") as file:
        json.dump(users, file, indent=4)

    print("\n=== DATA REGISTRASI ===")
    print("Password Asli :", password)
    print("MD5 Hash      :", md5_hash)
    print("SHA-256 Hash  :", sha256_hash)
    print("Registrasi berhasil!\n")

# Login akun
def login():
    username = input("Masukkan Username: ")
    password = input("Masukkan Password: ")

    with open(FILE_USER, "r") as file:
        users = json.load(file)

    if username not in users:
        print("Username tidak ditemukan!")
        return

    md5_input = hash_md5(password)
    sha256_input = hash_sha256(password)

    print("\n=== VERIFIKASI LOGIN ===")
    print("Password Asli :", password)
    print("MD5 Hash      :", md5_input)
    print("SHA-256 Hash  :", sha256_input)

    if (users[username]["md5"] == md5_input and
            users[username]["sha256"] == sha256_input):
        print("Login Berhasil!")
    else:
        print("Password Salah!")

# Menu utama
while True:
    print("\n===== SISTEM LOGIN HASHING =====")
    print("1. Registrasi")
    print("2. Login")
    print("3. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        registrasi()
    elif pilihan == "2":
        login()
    elif pilihan == "3":
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid!")