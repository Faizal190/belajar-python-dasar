import tkinter as tk
from tkinter import messagebox

def hitung_umur():
    try:
        tahun_input = entry_tahun.get()
        tahun_angka = int(tahun_input)
        umur= 2025 - tahun_angka
        label_hasil.config(text=f"umur kamu {umur} tahun")

    except ValueError:
        messagebox.showerror("Error","masukkan tahun lahir kamu yang benar")

window = tk.Tk()
window.title("aplikasi cek umur")
window.geometry("500x300")

label_judul = tk.Label(window, text="masukkan tahun lahir: ")
label_judul.pack(pady=10)

entry_tahun = tk.Entry(window)
entry_tahun.pack(pady=5)

tombol_hitung = tk.Button(window, text="hitung Umur", command=hitung_umur)
tombol_hitung.pack(pady=20)

label_hasil = tk.Label(window, text="Umur kamu: ...", font=("Arial", 12, "bold"))
label_hasil.pack()

window.mainloop()