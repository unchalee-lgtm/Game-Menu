import tkinter as tk
import random

# -----------------------------
# ตัวแปร
# -----------------------------
choices = ["Rock", "Paper", "Scissors"]

player_score = 0
computer_score = 0
draw_score = 0

window = None
computer_label = None
result_label = None
score_label = None


# -----------------------------
# ฟังก์ชันเล่นเกม
# -----------------------------
def play(user_choice):
    global player_score, computer_score, draw_score

    computer_choice = random.choice(choices)

    computer_label.config(text=f"🤖 Computer : {computer_choice}")

    if user_choice == computer_choice:
        result_label.config(
            text="🤝 Draw!",
            fg="orange"
        )
        draw_score += 1

    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):

        result_label.config(
            text="🎉 You Win!",
            fg="green"
        )
        player_score += 1

    else:
        result_label.config(
            text="😢 You Lose!",
            fg="red"
        )
        computer_score += 1

    score_label.config(
        text=f"🏆 Player : {player_score}    🤖 Computer : {computer_score}    🤝 Draw : {draw_score}"
    )


# -----------------------------
# เริ่มเกมใหม่
# -----------------------------
def new_game():
    global player_score, computer_score, draw_score

    player_score = 0
    computer_score = 0
    draw_score = 0

    computer_label.config(text="🤖 Computer : ?")
    result_label.config(
        text="Choose your move!",
        fg="blue"
    )

    score_label.config(
        text="🏆 Player : 0    🤖 Computer : 0    🤝 Draw : 0"
    )


# -----------------------------
# สร้างหน้าต่างเกม
# -----------------------------
def main():
    global window
    global computer_label
    global result_label
    global score_label

    window = tk.Tk()

    window.title("🎮 Rock Paper Scissors")
    window.geometry("450x500")
    window.configure(bg="#D6F5FF")

    title = tk.Label(
        window,
        text="🎮 Rock Paper Scissors",
        font=("Arial",20,"bold"),
        bg="#D6F5FF",
        fg="navy"
    )

    title.pack(pady=15)

    computer_label = tk.Label(
        window,
        text="🤖 Computer : ?",
        font=("Arial",16),
        bg="#D6F5FF"
    )

    computer_label.pack(pady=10)

    instruction = tk.Label(
        window,
        text="Choose your move",
        font=("Arial",14),
        bg="#D6F5FF"
    )

    instruction.pack()

    button_frame = tk.Frame(window, bg="#D6F5FF")
    button_frame.pack(pady=15)

    rock_btn = tk.Button(
        button_frame,
        text="✊ Rock",
        font=("Arial",12,"bold"),
        width=10,
        bg="#E8E8E8",
        command=lambda: play("Rock")
    )

    rock_btn.grid(row=0,column=0,padx=5)

    paper_btn = tk.Button(
        button_frame,
        text="✋ Paper",
        font=("Arial",12,"bold"),
        width=10,
        bg="#E8E8E8",
        command=lambda: play("Paper")
    )

    paper_btn.grid(row=0,column=1,padx=5)

    scissors_btn = tk.Button(
        button_frame,
        text="✌ Scissors",
        font=("Arial",12,"bold"),
        width=10,
        bg="#E8E8E8",
        command=lambda: play("Scissors")
    )

    scissors_btn.grid(row=0,column=2,padx=5)

    result_label = tk.Label(
        window,
        text="Choose your move!",
        font=("Arial",18,"bold"),
        bg="#D6F5FF",
        fg="blue"
    )

    result_label.pack(pady=20)

    score_label = tk.Label(
        window,
        text="🏆 Player : 0    🤖 Computer : 0    🤝 Draw : 0",
        font=("Arial",13,"bold"),
        bg="#D6F5FF",
        fg="purple"
    )

    score_label.pack(pady=15)

    bottom_frame = tk.Frame(window, bg="#D6F5FF")
    bottom_frame.pack(pady=20)

    new_btn = tk.Button(
        bottom_frame,
        text="🔄 New Game",
        font=("Arial",11,"bold"),
        width=12,
        bg="lightgreen",
        command=new_game
    )

    new_btn.grid(row=0,column=0,padx=10)


    def back_to_menu():
        window.destroy()


    exit_btn = tk.Button(
        bottom_frame,
        text="❌ Exit",
        font=("Arial",11,"bold"),
        width=12,
        bg="#FF9999",
        command=back_to_menu
    )

    exit_btn.grid(row=0,column=1,padx=10)


    window.mainloop()


if __name__ == "__main__":
    main()