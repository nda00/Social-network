import tkinter as tk

def start_ui():
    # Pencere oluştur
    window = tk.Tk()

    # Pencere başlığı
    window.title("Social Network Analysis")

    # Pencere boyutu
    window.geometry("600x400")

    # Yazı ekle
    label = tk.Label(
        window,
        text="Sosyal Ağ Analizi Uygulaması",
        font=("Arial", 16)
    )
    label.pack(pady=20)

    # Pencereyi açık tut
    window.mainloop()