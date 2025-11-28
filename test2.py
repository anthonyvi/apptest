import tkinter as tk
from tkinter import *
from tkinter import filedialog, simpledialog, messagebox
import webbrowser
import os


# -------------------------------
# --- FONCTION RETOUR MENU
# -------------------------------
def back_to_menu(win):
    win.destroy()  # ferme la fenêtre secondaire
    root.deiconify()  # ré-affiche le menu principal


# -------------------------------
# --- FENETRE : DOCUMENTS
# -------------------------------
def open_docs():
    root.withdraw()  # cacher le menu
    win = Toplevel(root)
    win.title("Gestion de fichiers")
    win.geometry("400x350")

    def create_folder():
        path = filedialog.askdirectory()
        if path:
            name = simpledialog.askstring("Nouveau dossier", "Nom du dossier :")
            if name:
                os.makedirs(os.path.join(path, name), exist_ok=True)
                messagebox.showinfo("OK", "Dossier créé.")

    def create_file():
        path = filedialog.askdirectory()
        if path:
            name = simpledialog.askstring("Nouveau fichier", "Nom du fichier :")
            if name:
                open(os.path.join(path, name), "w").close()
                messagebox.showinfo("OK", "Fichier créé.")

    def delete_item():
        path = filedialog.askopenfilename()
        if path:
            os.remove(path)
            messagebox.showinfo("Supprimé", "Fichier supprimé.")

    Button(win, text="Créer un dossier", command=create_folder).pack(pady=10)
    Button(win, text="Créer un fichier", command=create_file).pack(pady=10)
    Button(win, text="Supprimer un fichier", command=delete_item).pack(pady=10)

    Button(win, text="Retour Menu", command=lambda: back_to_menu(win),
           fg="white", bg="black").pack(pady=20)

# -------------------------------
# --- FENETRE : TELEPHONE
# -------------------------------
def open_phone():
    root.withdraw()
    win = Toplevel(root)
    win.title("Téléphone")
    win.geometry("300x450")

    number = StringVar()

    Entry(win, textvariable=number, font=("Arial", 20), justify="center").pack(pady=10)

    frame = Frame(win)
    frame.pack()

    def add_digit(d):
        number.set(number.get() + d)

    for digits in ["123", "456", "789", "*0#"]:
        row = Frame(frame)
        row.pack()
        for char in digits:
            Button(row, text=char, font=("Arial", 20), width=3,
                   command=lambda c=char: add_digit(c)).pack(side=LEFT)

    Button(win, text="Retour Menu", command=lambda: back_to_menu(win),
           fg="white", bg="black").pack(pady=20)


# -------------------------------
# --- FENETRE : INTERNET
# -------------------------------
def open_internet():
    root.withdraw()
    win = Toplevel(root)
    win.title("Recherche Internet")
    win.geometry("350x180")

    query = StringVar()

    Entry(win, textvariable=query, font=("Arial", 16)).pack(pady=10)

    def search():
        webbrowser.open(f"https://www.google.com/search?q={query.get()}")

    Button(win, text="Rechercher", command=search).pack(pady=10)

    Button(win, text="Retour Menu", command=lambda: back_to_menu(win),
           fg="white", bg="black").pack(pady=20)


# -------------------------------
# --- FENETRE : SMS
# -------------------------------
def open_sms():
    root.withdraw()
    win = Toplevel(root)
    win.title("SMS")
    win.geometry("400x300")

    text = Text(win, font=("Arial", 13))
    text.pack(fill=BOTH, expand=True)

    def send_sms():
        messagebox.showinfo("Envoyé", "SMS envoyé ! (simulation)")

    Button(win, text="Envoyer SMS", command=send_sms).pack(pady=5)
    Button(win, text="Retour Menu", command=lambda: back_to_menu(win),
           fg="white", bg="black").pack(pady=10)


# -------------------------------
# --- YOUTUBE
# -------------------------------
def open_youtube():
    webbrowser.open("https://www.youtube.com")


# -------------------------------
# --- MENU PRINCIPAL
# -------------------------------
root = tk.Tk()
root.title("Menu Principal")
root.configure(bg="black")

icons = {
    "doc": PhotoImage(file="icons/doc.png"),
    "internet": PhotoImage(file="icons/internet.png"),
    "mail": PhotoImage(file="icons/mail.png"),
    "sms": PhotoImage(file="icons/sms.png"),
    "phone": PhotoImage(file="icons/phone.png"),
    "settings": PhotoImage(file="icons/settings.png"),
    "youtube": PhotoImage(file="icons/youtube.png"),
    "home": PhotoImage(file="icons/home.png"),
    "market": PhotoImage(file="icons/market.png"),
}

menu_actions = {
    "doc": open_docs,
    "phone": open_phone,
    "internet": open_internet,
    "sms": open_sms,
    "youtube": open_youtube
}

frame = tk.Frame(root, bg="black")
frame.pack(expand=True)

order = [
    "doc", "internet", "mail",
    "sms", "phone", "settings",
    "youtube", "home", "market"
]

row = 0
col = 0

for name in order:
    icon = icons[name]

    def make_callback(n=name):
        return lambda: menu_actions[n]() if n in menu_actions else None

    btn = tk.Button(frame, image=icon, bg="black", bd=0,
                    activebackground="black", command=make_callback())
    btn.grid(row=row, column=col, padx=20, pady=20)

    col += 1
    if col == 3:
        col = 0
        row += 1

root.mainloop()
