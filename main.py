import tkinter as tk
from tkinter import simpledialog # Library for the rename pop-up
import time


class StopwatchApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Stopwatch")

        self.running = False # burasi sanirim baslangicta calismamasi icin
        self.start_time = 0
        self.elapsed_time = 0 # Stores the total accumulated time when paused, continues from where it paused
        self.last_lap_total_time = 0  # Track the time of the previous lap

        # --- UI Setup ---
        self.label = tk.Label(root, text="Welcome!", font=("Times New Roman", 48))
        self.label.pack(pady=10)

        # 1. Name Input Field (For Note #2)
        tk.Label(root, text="Lap Name:").pack()
        self.name_entry = tk.Entry(root)
        self.name_entry.pack(pady=5)
        self.name_entry.insert(0, "Splits")  # Default name

        # Buttons Container
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Start/Resume", command=self.start).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Pause", command=self.pause).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Lap", command=self.lap, bg="lightblue").pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Reset", command=self.stop).pack(side=tk.LEFT, padx=5)

        tk.Label(root, text="Laps (Double-click to rename):", font=("Helvetica", 10, "bold")).pack()
        self.laps_listbox = tk.Listbox(root, width=50, height=10, font=("Courier", 12))
        self.laps_listbox.pack(pady=10, padx=20)

        # Bind the Double-Click event to the rename function
        self.laps_listbox.bind('<Double-Button-1>', self.rename_lap)

    def update_clock(self):
        if self.running:
            # Calculate total time
            now = time.time() - self.start_time + self.elapsed_time
            self.label.config(text=self.format_time(now))
            # Schedule next update in 50ms (Level 3: Recursion-like behavior)
            self.root.after(50, self.update_clock)

    def start(self):
        if not self.running:
            self.start_time = time.time()
            self.running = True
            self.update_clock()

    def pause(self):
        if self.running:
            self.elapsed_time += time.time() - self.start_time
            self.running = False

    def lap(self):
        if self.running:
            # Get current total seconds
            total_now = time.time() - self.start_time + self.elapsed_time

            # Calculate the split (time since last lap)
            split_time = total_now - self.last_lap_total_time
            self.last_lap_total_time = total_now  # Update for the next lap

            lap_name = self.name_entry.get()

            # Format: Name | Interval: 00:05 | Total: 00:15
            entry_text = f"{lap_name.ljust(10)} | Int: {self.format_time(split_time)} | Total: {self.format_time(total_now)}"

            self.laps_listbox.insert(tk.END, entry_text)
            self.laps_listbox.yview(tk.END)  # Auto-scroll to bottom

    def rename_lap(self, event):
        # Find which item was clicked
        selection = self.laps_listbox.curselection()
        if selection:
            index = selection[0]
            old_text = self.laps_listbox.get(index)

            # Ask user for new name
            new_name = simpledialog.askstring("Rename", "Enter new name for this lap:", parent=self.root)

            if new_name:
                # We keep the time parts and just swap the name
                time_parts = old_text.split('|', 1)[1]
                self.laps_listbox.delete(index)
                self.laps_listbox.insert(index, f"{new_name.ljust(10)} |{time_parts}")

    def stop(self):
        self.running = False
        self.elapsed_time = 0
        self.label.config(text="00:00:00.00")
        self.laps_listbox.delete(0, tk.END)  # Clear the list on reset

    def format_time(self, seconds):
        mins, secs = divmod(seconds, 60)
        hours, mins = divmod(mins, 60)
        return f"{int(hours):02}:{int(mins):02}:{secs:05.2f}"


# Standard Boilerplate for Tkinter
if __name__ == "__main__":
    root = tk.Tk()
    app = StopwatchApp(root)
    root.mainloop()