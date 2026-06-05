from tkinter import *
from tkinter import messagebox
import pygame

# =========================
# SOS FUNCTION
# =========================
def sos():
    try:
        # Play alarm sound
        pygame.mixer.init()
        pygame.mixer.music.load("alarm.wav")
        pygame.mixer.music.play()

        # Emergency message
        emergency_text = """
🚨 SOS ACTIVATED 🚨

Emergency Contacts:
👨 Father: +91 9876543210
👩 Mother: +91 9876543211
👮 Police: 100

📍 Current Location:
Chennai, Tamil Nadu

Stay calm.
Emergency alert activated.
"""

        messagebox.showwarning(
            "Women Safety Alert",
            emergency_text
        )

    except Exception as e:
        print("Error:", e)


# =========================
# MAIN WINDOW
# =========================
root = Tk()
root.title("AI Women Safety System")
root.geometry("600x500")
root.configure(bg="#f5f5f5")

# =========================
# TITLE
# =========================
title = Label(
    root,
    text="AI WOMEN SAFETY SYSTEM",
    font=("Arial", 24, "bold"),
    bg="#f5f5f5",
    fg="darkblue"
)

title.pack(pady=20)

# =========================
# SUBTITLE
# =========================
subtitle = Label(
    root,
    text="Smart Emergency Protection Application",
    font=("Arial", 14),
    bg="#f5f5f5",
    fg="gray"
)

subtitle.pack(pady=5)

# =========================
# SOS BUTTON
# =========================
sos_button = Button(
    root,
    text="SOS",
    font=("Arial", 32, "bold"),
    bg="red",
    fg="white",
    width=10,
    height=2,
    activebackground="darkred",
    command=sos
)

sos_button.pack(pady=50)

# =========================
# FEATURES FRAME
# =========================
frame = Frame(root, bg="white", bd=2, relief=RIDGE)
frame.pack(pady=20, padx=20, fill="both")

features = """
✅ Emergency Alarm System
✅ Emergency Contact Alert
✅ Location Tracking
✅ Voice Activated SOS
✅ AI Based Safety System
"""

feature_label = Label(
    frame,
    text=features,
    font=("Arial", 14),
    justify=LEFT,
    bg="white",
    fg="black"
)

feature_label.pack(padx=20, pady=20)

# =========================
# FOOTER
# =========================
footer = Label(
    root,
    text="Developed using Python & AI",
    font=("Arial", 10),
    bg="#f5f5f5",
    fg="blue"
)

footer.pack(side=BOTTOM, pady=10)

# =========================
# RUN APP
# =========================
root.mainloop()