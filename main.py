# ============================================================
# Project 2: Password Generator — SOLUTION CODE
# ============================================================

import tkinter as tk
import random
import string


def generate_password():
    """
    Reads the chosen length, builds a character pool from all
    four character types, generates a random password, and displays it.
    """

    # --- Step 1: Get the desired password length ---
    length = length_var.get()

    # --- Step 2: Build the character pool ---
    character_pool = (string.ascii_uppercase +
                      string.ascii_lowercase +
                      string.digits +
                      string.punctuation)

    # --- Step 3: Generate the password ---
    password = "".join(random.choice(character_pool) for _ in range(length))

    # --- Step 4: Display the password ---
    result_var.set(password)


# ============================================================
# WINDOW SETUP
# ============================================================

window = tk.Tk()
window.title("Password Generator")
window.geometry("400x250")
window.resizable(False, False)

# ============================================================
# VARIABLES
# ============================================================

length_var = tk.IntVar(value=12)
result_var = tk.StringVar()

# ============================================================
# WIDGETS
# ============================================================

tk.Label(window, text="Password Generator", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(window, text="Password Length:", font=("Arial", 11)).pack()

tk.Scale(window, from_=4, to=32, orient=tk.HORIZONTAL,
         variable=length_var, length=250).pack()

tk.Button(window, text="Generate Password",
          command=generate_password,
          font=("Arial", 11), bg="#4CAF50", fg="white",
          padx=10, pady=5).pack(pady=15)

tk.Entry(window, textvariable=result_var,
         font=("Courier", 13), justify="center",
         state="readonly", width=30).pack(pady=5)

# ============================================================
# MAIN LOOP
# ============================================================
window.mainloop()
