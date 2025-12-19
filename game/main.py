import tkinter as tk
from tkinter import messagebox, simpledialog
import random

player_name = simpledialog.askstring("Имя", "Введите ваше имя:")
rounds = simpledialog.askinteger("Раунды", "Сколько раундов играем?")

player_score = 0
comp_score = 0
current_round = 0

def play(player_choice):
    global player_score, comp_score, current_round
    
    if current_round >= rounds:
        return
    
    current_round += 1
    
    choices = ["камень", "ножницы", "бумага"]
    comp_choice = random.choice(choices)
    
    if player_choice == comp_choice:
        result = "Ничья!"
    elif (player_choice == "камень" and comp_choice == "ножницы") or (player_choice == "ножницы" and comp_choice == "бумага") or (player_choice == "бумага" and comp_choice == "камень"):
        result = "Вы выиграли раунд!"
        player_score += 1
    else:
        result = "Компьютер выиграл раунд!"
        comp_score += 1
    info_label.config(text=f"Раунд: {current_round}/{rounds}")
    result_label.config(text=f"Вы: {player_choice}\nКомпьютер: {comp_choice}\n{result}")
    score_label.config(text=f"{player_name}: {player_score} | Компьютер: {comp_score}")
    
    if current_round == rounds:
        if player_score > comp_score:
            winner = f"Поздравляем, {player_name} выиграл игру!"
        elif player_score < comp_score:
            winner = "Компьютер выиграл игру!"
        else:
            winner = "Игра закончилась вничью!"
        
        messagebox.showinfo("Игра окончена",  f"{winner}\n\nФинальный счет:\n{player_name}: {player_score}\nКомпьютер: {comp_score}")
        
        with open("game_stats.txt", "a", encoding="utf-8") as f:
            f.write(f"Игрок: {player_name}, Счет: {player_score}:{comp_score}, Раундов: {rounds}\n")

root = tk.Tk()
root.title("Камень-ножницы-бумага")
root.geometry("500x500")

title_label = tk.Label(root, text=f"Игрок: {player_name}", font=("Arial", 14))
title_label.pack(pady=10)

info_label = tk.Label(root, text=f"Раунд: 0/{rounds}", font=("Arial", 12))
info_label.pack()

result_label = tk.Label(root, text="Сделайте выбор!", font=("Arial", 12))
result_label.pack(pady=20)

score_label = tk.Label(root, text=f"{player_name}: 0 | Компьютер: 0", font=("Arial", 12, "bold"))
score_label.pack()

buttons_frame = tk.Frame(root)
buttons_frame.pack(pady=20)

tk.Button(buttons_frame, text="✊ Камень", font=("Arial", 12), width=12, command=lambda: play("камень")).grid(row=0, column=0, padx=5, pady=5)

tk.Button(buttons_frame, text="✌️ Ножницы", font=("Arial", 12), width=12, command=lambda: play("ножницы")).grid(row=0, column=1, padx=5, pady=5)

tk.Button(buttons_frame, text="✋ Бумага", font=("Arial", 12), width=12, command=lambda: play("бумага")).grid(row=0, column=2, padx=5, pady=5)

tk.Button(root, text="Выйти", font=("Arial", 12), command=root.quit, bg="lightgray").pack(pady=20)

root.mainloop()