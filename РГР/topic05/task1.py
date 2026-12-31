"""Тема 5. Завдання 1. Камінь, ножиці, папір проти комп'ютера."""

import random


CHOICES = ("stone", "scissor", "paper")
BEATS = {"stone": "scissor", "scissor": "paper", "paper": "stone"}


def play(player, computer=None):
    player = player.strip().lower()
    if player not in CHOICES:
        raise ValueError("Choose stone, scissor or paper")
    if computer is None:
        computer = random.choice(CHOICES)
    if computer not in CHOICES:
        raise ValueError("Invalid computer choice")

    if player == computer:
        winner = "draw"
    elif BEATS[player] == computer:
        winner = "player"
    else:
        winner = "computer"
    return computer, winner


def main():
    player = input("Your choice [stone, scissor, paper]: ")
    try:
        computer, winner = play(player)
    except ValueError as error:
        print("Error:", error)
        return
    print("Computer:", computer)
    print("Winner:", winner)


if __name__ == "__main__":
    main()
