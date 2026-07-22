import tkinter as tk
from src import game
from src import game2

# -----------------------------
# ฟังก์ชันเปิดเกม
# -----------------------------
def open_rps():
    window.withdraw()
    game.main(window)


def open_mole():
    window.withdraw()
    game2.main(window)


# -----------------------------
# หน้าต่างเมนู
# -----------------------------
window = tk.Tk()

window.title("🎮 Game Menu")
window.geometry("400x300")
window.configure(bg="#E6E6FA")

title = tk.Label(
    window,
    text="🎮 GAME MENU",
    font=("Arial",20,"bold"),
    bg="#E6E6FA",
    fg="navy"
)

title.pack(pady=25)

# ปุ่มเกมเป่ายิงฉุบ
btn1 = tk.Button(
    window,
    text="✊ Rock Paper Scissors",
    font=("Arial",13,"bold"),
    width=22,
    bg="lightgreen",
    command=open_rps
)

btn1.pack(pady=10)

# ปุ่มเกมตีตัวตุ่น
btn2 = tk.Button(
    window,
    text="🔨 Whack-a-Mole",
    font=("Arial",13,"bold"),
    width=22,
    bg="khaki",
    command=open_mole
)

btn2.pack(pady=10)

# ปุ่มออก
exit_btn = tk.Button(
    window,
    text="❌ Exit",
    font=("Arial",13,"bold"),
    width=22,
    bg="#FF9999",
    command=window.destroy
)

exit_btn.pack(pady=10)

window.mainloop()