import datetime
import time
import threading
import tkinter as tk
from tkinter import messagebox, filedialog
import pygame

class AlarmClockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Internship Alarm Clock")
        self.root.geometry("400x300")
        
        pygame.mixer.init()
        
        self.alarm_time = ""
        self.audio_path = ""
        self.snooze_time_minutes = 5  # Default snooze duration
        self.is_alarm_running = False

        tk.Label(root, text="Set Alarm Time (HH:MM):", font=("Arial", 12)).pack(pady=10)
        self.time_entry = tk.Entry(root, font=("Arial", 12), width=10, justify='center')
        self.time_entry.insert(0, datetime.datetime.now().strftime("%H:%M"))
        self.time_entry.pack(pady=5)

        self.tone_label = tk.Label(root, text="No tone selected (will use default beep)", fg="gray")
        self.tone_label.pack(pady=5)
        tk.Button(root, text="Choose Custom Tone", command=self.select_tone).pack(pady=5)

        # Control Buttons
        tk.Button(root, text="Set Alarm", bg="green", fg="white", command=self.start_alarm_thread).pack(pady=10)
        

        self.snooze_btn = tk.Button(root, text="Snooze (5 Mins)", bg="orange", command=self.snooze_alarm)
        self.stop_btn = tk.Button(root, text="Stop Alarm", bg="red", fg="white", command=self.stop_alarm)

    def select_tone(self):
        file_path = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3 *.wav")])
        if file_path:
            self.audio_path = file_path
            self.tone_label.config(text=file_path.split("/")[-1], fg="black")

    def start_alarm_thread(self):
        self.alarm_time = self.time_entry.get().strip()
        try:
            time.strptime(self.alarm_time, "%H:%M")
            self.is_alarm_running = True
            messagebox.showinfo("Success", f"Alarm set for {self.alarm_time}")
            
            t = threading.Thread(target=self.check_alarm, daemon=True)
            t.start()
        except ValueError:
            messagebox.showerror("Error", "Invalid time format! Use HH:MM (24-hour style)")

    def check_alarm(self):
        while self.is_alarm_running:
            current_time = datetime.datetime.now().strftime("%H:%M")
            if current_time == self.alarm_time:
                self.trigger_alarm()
                break
            time.sleep(1)

    def trigger_alarm(self):
        if self.audio_path:
            pygame.mixer.music.load(self.audio_path)
            pygame.mixer.music.play(-1) 
        else:
            print("\a") 
        
        self.root.after(0, self.show_alarm_controls)

    def show_alarm_controls(self):
        self.snooze_btn.pack(pady=5)
        self.stop_btn.pack(pady=5)

    def stop_alarm(self):
        pygame.mixer.music.stop()
        self.is_alarm_running = False
        self.snooze_btn.pack_forget()
        self.stop_btn.pack_forget()
        messagebox.showinfo("Alarm", "Alarm stopped.")

    def snooze_alarm(self):
        pygame.mixer.music.stop()
        self.snooze_btn.pack_forget()
        self.stop_btn.pack_forget()
        
        # Calculate new time
        now = datetime.datetime.now()
        new_time = now + datetime.timedelta(minutes=self.snooze_time_minutes)
        self.alarm_time = new_time.strftime("%H:%M")
        self.time_entry.delete(0, tk.END)
        self.time_entry.insert(0, self.alarm_time)
        
        self.is_alarm_running = True
        t = threading.Thread(target=self.check_alarm, daemon=True)
        t.start()
        messagebox.showinfo("Snoozed", f"Alarm snoozed until {self.alarm_time}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AlarmClockApp(root)
    root.mainloop()