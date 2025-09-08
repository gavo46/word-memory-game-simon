import random
import os
import time

def main():
    difficulty = welcome()
    new_word_list, num_seconds = load_words(difficulty)
    game_function(new_word_list, num_seconds)

def welcome():
    print("Hello! Want to test your eidetic memory with words?")
    while True:
        try:
            difficulty = int(input("Choose Your Difficulty (increasing): 1, 2, 3: "))
            if difficulty in [1, 2, 3]:
                countdown(5)
                return difficulty
            else:
                print("Please type either 1, 2, or 3.")
        except ValueError:
            print("Please type either 1, 2, or 3.")



def load_words(difficulty):
    with open("google-10000-english.txt") as f:
        words = f.read().splitlines()
    new_word_list = []
    if difficulty == 1:
        num_seconds = 5
        for word in words:
            if len(word) <= 5:
                new_word_list.append(word)
    elif difficulty == 2:
        num_seconds = 4
        for word in words:
            if len(word) <= 8:
                new_word_list.append(word)
    else:
        new_word_list = words
        num_seconds = 3
    return new_word_list, num_seconds

def game_function(new_word_list, num_seconds):
    player_list = []
    points = 0
    round_num = 1
    while True:
        new_word = random.choice(new_word_list)
        player_list.append(new_word)

        print(f"\nRound {round_num}! Memorize the sequence in {num_seconds} seconds: ")
        print(" ".join(player_list))

        time.sleep(num_seconds)
        os.system("cls" if os.name == "nt" else "clear")

        user_guess = input("Please replicate the sequence separated by one space between each term:\n").strip().split()

        if user_guess == player_list:
            print("Congratulations! Onto the next round...")
            points += len(new_word) * round_num
            round_num += 1
        else:
            print("Sorry! Better luck next time.")
            print(f"The correct sequence was: {' '.join(player_list)}")
            print(f"You made it to round {round_num}.")
            print(f"You accumulated {points} points.")
            break

def countdown(n):
    if n == 0:
        print("Go!\n")
        return
    print(f"The round will begin {n} seconds!")
    time.sleep(1)
    countdown(n-1)


if __name__ == '__main__':
    main()