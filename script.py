import tkinter as tk
from tkinter import messagebox
import time

# -------------------------------
# Digital Clock
# -------------------------------
def update_clock():
    current_time = time.strftime("%H:%M:%S")
    clock_label.config(text=current_time)
    root.after(1000, update_clock)

# -------------------------------
# Stopwatch
# -------------------------------
stopwatch_running = False
stopwatch_time = 0

def update_stopwatch():
    if stopwatch_running:
        global stopwatch_time
        stopwatch_time += 1
        mins, secs = divmod(stopwatch_time, 60)
        time_str = f"{mins:02}:{secs:02}"
        stopwatch_label.config(text=time_str)
        root.after(1000, update_stopwatch)

def start_stopwatch():
    global stopwatch_running
    stopwatch_running = True
    update_stopwatch()

def stop_stopwatch():
    global stopwatch_running
    stopwatch_running = False

def reset_stopwatch():
    global stopwatch_time
    stopwatch_time = 0
    stopwatch_label.config(text="00:00")

# -------------------------------
# Countdown Timer
# -------------------------------
countdown_time = 0
countdown_running = False

def update_countdown():
    global countdown_time, countdown_running
    if countdown_running and countdown_time > 0:
        countdown_time -= 1
        mins, secs = divmod(countdown_time, 60)
        countdown_label.config(text=f"{mins:02}:{secs:02}")
        root.after(1000, update_countdown)
    elif countdown_running and countdown_time == 0:
        countdown_running = False
        messagebox.showinfo("Time's up!", "Countdown finished!")

def start_countdown():
    global countdown_time, countdown_running
    try:
        mins = int(min_entry.get())
        secs = int(sec_entry.get())
        countdown_time = mins * 60 + secs
        countdown_running = True
        update_countdown()
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers!")

def stop_countdown():
    global countdown_running
    countdown_running = False

# -------------------------------
# GUI Setup
# -------------------------------
root = tk.Tk()
root.title("Clock + Stopwatch + Countdown")
root.geometry("350x400")
root.resizable(False, False)

# Digital Clock
clock_label = tk.Label(root, text="", font=("Arial", 30), fg="white", bg="black")
clock_label.pack(pady=10)
update_clock()

# Stopwatch Section
tk.Label(root, text="Stopwatch", font=("Arial", 14, "bold")).pack()
stopwatch_label = tk.Label(root, text="00:00", font=("Arial", 20))
stopwatch_label.pack()
tk.Button(root, text="Start", command=start_stopwatch).pack(side="left", padx=10, pady=5)
tk.Button(root, text="Stop", command=stop_stopwatch).pack(side="left", padx=10, pady=5)
tk.Button(root, text="Reset", command=reset_stopwatch).pack(side="left", padx=10, pady=5)

# Countdown Section
tk.Label(root, text="Countdown Timer", font=("Arial", 14, "bold")).pack(pady=10)
countdown_label = tk.Label(root, text="00:00", font=("Arial", 20))
countdown_label.pack()
frame = tk.Frame(root)
frame.pack(pady=5)
min_entry = tk.Entry(frame, width=5)
min_entry.grid(row=0, column=0)
tk.Label(frame, text="min").grid(row=0, column=1)
sec_entry = tk.Entry(frame, width=5)
sec_entry.grid(row=0, column=2)
tk.Label(frame, text="sec").grid(row=0, column=3)

tk.Button(root, text="Start", command=start_countdown).pack(side="left", padx=10, pady=5)
tk.Button(root, text="Stop", command=stop_countdown).pack(side="left", padx=10, pady=5)

root.mainloop()