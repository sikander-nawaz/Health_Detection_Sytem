import tkinter as tk
from tkinter import messagebox
import random

# ---------------- AI LOGIC ---------------- #
def predict_health(temp, hr, spo2):
    if temp > 38 or hr > 120 or spo2 < 90:
        return "Critical", "#d32f2f"      # deep red
    elif temp > 37 or hr > 100 or spo2 < 95:
        return "Warning", "#ff9800"       # orange
    else:
        return "Normal", "#2e7d32"        # medical green

# ---------------- BUTTON FUNCTION ---------------- #
def check_health():
    try:
        temp = float(entry_temp.get())
        hr = int(entry_hr.get())
        spo2 = int(entry_spo2.get())
        result, color = predict_health(temp, hr, spo2)
        result_label.config(text=f"Health Status: {result}", fg=color)
    except:
        messagebox.showerror("Error", "Please enter valid numbers!")

# ---------------- SIMULATION ---------------- #
def simulate_data():
    entry_temp.delete(0, tk.END)
    entry_hr.delete(0, tk.END)
    entry_spo2.delete(0, tk.END)
    entry_temp.insert(0, round(random.uniform(36, 39), 1))
    entry_hr.insert(0, random.randint(60, 130))
    entry_spo2.insert(0, random.randint(85, 100))

# ---------------- GUI - Medical Theme ---------------- #
root = tk.Tk()
root.title("AI Health Detection System")

# Fullscreen mode (press Esc to exit)
root.attributes('-fullscreen', True)

def exit_fullscreen(event=None):
    root.attributes('-fullscreen', False)
root.bind("<Escape>", exit_fullscreen)

# Medical color scheme: light blue background, white cards
bg_color = "#e6f0fa"       # very light blue
card_color = "#ffffff"     # white
accent_color = "#1976d2"   # medical blue
text_color = "#1a2a3a"     # dark navy for readability

root.configure(bg=bg_color)

# Main container with padding
main_frame = tk.Frame(root, bg=bg_color)
main_frame.pack(expand=True, fill='both', padx=40, pady=40)

# Title with medical cross symbol (optional) ✚
title = tk.Label(main_frame, text="✚  AI Health Detection System  ✚",
                 font=("Segoe UI", 28, "bold"),
                 fg=accent_color, bg=bg_color)
title.pack(pady=(0, 30))

# Input frame (white card)
input_frame = tk.Frame(main_frame, bg=card_color, relief="flat", bd=0)
input_frame.pack(pady=20, padx=40, fill='x')
input_frame.configure(highlightbackground=accent_color, highlightthickness=1)

# ----- Temperature -----
tk.Label(input_frame, text="Temperature (°C)", font=("Segoe UI", 14),
         fg=text_color, bg=card_color).pack(pady=(20,5))
entry_temp = tk.Entry(input_frame, bg="#f5f5f5", fg=text_color,
                      font=("Segoe UI", 14), width=25, relief="solid", bd=1)
entry_temp.pack(pady=5)

# ----- Heart Rate -----
tk.Label(input_frame, text="Heart Rate (bpm)", font=("Segoe UI", 14),
         fg=text_color, bg=card_color).pack(pady=(15,5))
entry_hr = tk.Entry(input_frame, bg="#f5f5f5", fg=text_color,
                    font=("Segoe UI", 14), width=25, relief="solid", bd=1)
entry_hr.pack(pady=5)

# ----- SpO2 -----
tk.Label(input_frame, text="SpO2 (%)", font=("Segoe UI", 14),
         fg=text_color, bg=card_color).pack(pady=(15,5))
entry_spo2 = tk.Entry(input_frame, bg="#f5f5f5", fg=text_color,
                      font=("Segoe UI", 14), width=25, relief="solid", bd=1)
entry_spo2.pack(pady=5)

# Buttons frame
btn_frame = tk.Frame(main_frame, bg=bg_color)
btn_frame.pack(pady=30)

button_style = {
    "bg": accent_color,
    "fg": "white",
    "activebackground": "#0b5e9e",
    "activeforeground": "white",
    "font": ("Segoe UI", 12, "bold"),
    "width": 18,
    "height": 1,
    "relief": "flat",
    "cursor": "hand2"
}

check_btn = tk.Button(btn_frame, text="Check Health", command=check_health, **button_style)
check_btn.pack(side="left", padx=20)

sim_btn = tk.Button(btn_frame, text="Simulate Sensor", command=simulate_data, **button_style)
sim_btn.pack(side="left", padx=20)

# Result label (white card)
result_frame = tk.Frame(main_frame, bg=card_color, relief="flat")
result_frame.pack(pady=30, fill='x', ipady=20)
result_frame.configure(highlightbackground=accent_color, highlightthickness=1)

result_label = tk.Label(result_frame, text="Health Status: ",
                        font=("Segoe UI", 20, "bold"),
                        fg=text_color, bg=card_color)
result_label.pack()

# Footer
footer = tk.Label(main_frame, text="AI-powered clinical decision support",
                  font=("Segoe UI", 10), fg="#6c7a89", bg=bg_color)
footer.pack(pady=(20,0))

root.mainloop()