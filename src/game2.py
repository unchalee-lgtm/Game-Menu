import tkinter as tk
import random

# -----------------------------
# ตัวแปร
# -----------------------------
window = None

score = 0
time_left = 30

score_label = None
time_label = None
mole_button = None
game_area = None
def hit_mole():
    global score

    score += 1

    score_label.config(
        text=f"🏆 Score : {score}"
    )

    move_mole()


def move_mole():
    x = random.randint(30, 300)
    y = random.randint(30, 170)

    mole_button.place(in_=game_area, x=x, y=y)


def countdown():
    global time_left

    if time_left > 0:
        time_left -= 1

        time_label.config(
            text=f"⏰ Time : {time_left}"
        )

        window.after(1000, countdown)

    else:
        mole_button.config(state="disabled")
def new_game():
    global score, time_left

    score = 0
    time_left = 30

    score_label.config(text="🏆 Score : 0")
    time_label.config(text="⏰ Time : 30")

    mole_button.config(state="normal")

    move_mole()
    countdown()


# -----------------------------
# GUI
# -----------------------------
def main(menu_window):
    global window
    global score_label
    global time_label
    global mole_button
    global game_area

    window = tk.Tk()

    window.title("🔨 Whack-a-Mole")
    window.geometry("400x400")
    window.configure(bg="#D6F5FF")

    title = tk.Label(
        window,
        text="🔨 Whack-a-Mole",
        font=("Arial",20,"bold"),
        bg="#D6F5FF",
        fg="navy"
    )

    title.pack(pady=10)

    score_label = tk.Label(
        window,
        text="🏆 Score : 0",
        font=("Arial",14,"bold"),
        bg="#D6F5FF"
    )

    score_label.pack()

    time_label = tk.Label(
        window,
        text="⏰ Time : 30",
        font=("Arial",14,"bold"),
        bg="#D6F5FF"
    )

    time_label.pack(pady=5)

    game_area = tk.Frame(
        window,
        width=350,
        height=220,
        bg="white",
        relief="solid",
        bd=2
    )

    game_area.pack(pady=15)

    game_area.pack_propagate(False)

    mole_button = tk.Button(
        game_area,
        text="🐹",
        font=("Arial",18),
        width=2,
        command=hit_mole
    )

    move_mole()

    bottom = tk.Frame(window, bg="#D6F5FF")
    bottom.pack()

    new_btn = tk.Button(
        bottom,
        text="🔄 New Game",
        font=("Arial",11,"bold"),
        bg="lightgreen",
        command=new_game
    )

    new_btn.grid(row=0,column=0,padx=10)

    def back_to_menu():
        window.destroy()
        menu_window.deiconify()


    exit_btn = tk.Button(
        bottom,
        text="❌ Exit",
        font=("Arial",11,"bold"),
        bg="#FF9999",
        command=back_to_menu
    )

    exit_btn.grid(row=0,column=1,padx=10)


    new_game()

    window.mainloop()


if __name__ == "__main__":
    main()