# main.py
import tkinter as tk
from tkinter import scrolledtext, simpledialog
from nlp import load_csv, save_to_csv, find_response
from memory import add_message, get_history
from roles import set_role, get_role

# === CONFIG ===
data = load_csv()
current_user = None  # sera défini après login

# === FONCTIONS ===
def login():
    """Demande le nom d'utilisateur au lancement"""
    global current_user
    username = simpledialog.askstring("Login", "Entrez votre nom d'utilisateur :")
    if not username:
        username = "Invité"
    current_user = username.strip()
    set_role(current_user, "utilisateur")
    display_bot(f"Bienvenue {current_user} (rôle: {get_role(current_user)}) 👋")

def send_message():
    global data, current_user
    user_input = entry.get().strip()
    if not user_input:
        return

    # afficher message utilisateur
    chat_window.config(state="normal")
    chat_window.insert(tk.END, f"{current_user}: {user_input}\n", "user")
    chat_window.config(state="disabled")
    chat_window.yview(tk.END)
    add_message(current_user, current_user, user_input)
    entry.delete(0, tk.END)

    # commandes spéciales
    if user_input.lower() == "exit":
        root.destroy()
        return

    if user_input.lower() == "apprendre":
        learn_pattern()
        return

    if user_input.lower() == "historique":
        show_history()
        return

    # réponse bot
    reply = find_response(user_input, data)
    if reply:
        display_bot(reply)
        add_message(current_user, "Bot", reply)
    else:
        msg = "Je ne comprends pas encore. Tape 'apprendre' pour m'enseigner."
        display_bot(msg)
        add_message(current_user, "Bot", msg)

def display_bot(message):
    chat_window.config(state="normal")
    chat_window.insert(tk.END, f"Bot: {message}\n", "bot")
    chat_window.config(state="disabled")
    chat_window.yview(tk.END)

def learn_pattern():
    """Ouvre une petite fenêtre pour apprendre une nouvelle réponse"""
    def save_new():
        p = pattern_entry.get().strip()
        r = response_entry.get().strip()
        if p and r:
            save_to_csv(p, r)
            if p not in data:
                data[p] = []
            data[p].append(r)
            display_bot("J'ai appris quelque chose de nouveau ✅")
            learn_win.destroy()

    learn_win = tk.Toplevel(root)
    learn_win.title("Apprentissage")
    tk.Label(learn_win, text="Nouvelle question (pattern) :").pack()
    pattern_entry = tk.Entry(learn_win, width=40)
    pattern_entry.pack()
    tk.Label(learn_win, text="Nouvelle réponse :").pack()
    response_entry = tk.Entry(learn_win, width=40)
    response_entry.pack()
    tk.Button(learn_win, text="Enregistrer", command=save_new).pack()

def show_history():
    history = get_history(current_user, 10)
    display_bot("=== Historique des 10 derniers messages ===")
    for h in history:
        chat_window.config(state="normal")
        chat_window.insert(tk.END, f"{h['sender']}: {h['message']}\n")
        chat_window.config(state="disabled")

# === INTERFACE TKINTER ===
root = tk.Tk()
root.title("Projet 2 - Chatbot IA Multi-utilisateurs")

# zone de chat
chat_window = scrolledtext.ScrolledText(root, wrap=tk.WORD, state="disabled", width=60, height=20)
chat_window.pack(padx=10, pady=10)

# styles
chat_window.tag_config("user", foreground="blue")
chat_window.tag_config("bot", foreground="green")

# zone de saisie
entry_frame = tk.Frame(root)
entry_frame.pack(pady=5)
entry = tk.Entry(entry_frame, width=50)
entry.pack(side=tk.LEFT, padx=5)
send_btn = tk.Button(entry_frame, text="Envoyer", command=send_message)
send_btn.pack(side=tk.LEFT)

# touche entrée = envoyer
root.bind("<Return>", lambda event: send_message())

# lancer login avant tout
root.after(100, login)

root.mainloop()
