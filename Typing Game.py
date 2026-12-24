# # Beat-the-Clock Quiz & Streak Duel

# A fast terminal game where you type answers against a countdown timer, earn bonus points for streaks, and can play solo or pass-and-play with a teammate.

# Why It Fits
# Actually interactive: Every turn depends on what you type and how fast you respond—no fake replay log.
# Competition warm-up: Forces you to handle timers, bad/weird inputs, score math, and state resets cleanly.
# Ways to Make It Yours (Still No Code)
# Lifelines: Add a risk/reward move (like skipping a question for a streak penalty).
# Difficulty ramp: Questions get trickier or worth more as your streak climbs.
# Post-round recap: Show where you slowed down or choked under pressure.
import time
import requests
import random
base_url = "https://api.frontendexpert.io/api/fe/wordle-words"
def get_wordbank():
    url = base_url
    response = requests.get(url)
    
    if response.status_code == 200:
        word_data = response.json()

        return word_data
    else:
        print(f"FAILED TO RETREIVE DATA {response.status_code}")
picked_word = random.choice(get_wordbank())



def main():
    print("WELCOME, PLAYER, TO BEAT THE CLOCK")
    name = input("Before we start lemme know your name: ")
    print(f"HI {name}, lets start")
    print(f"Your word is, {picked_word}")








if __name__ == "__main__":
    main()