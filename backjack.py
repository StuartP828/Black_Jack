#Blackjack game that runs in terminal coded in python
import random

cards = {
    2: 2,
    3: 3,
    4: 4,
    5: 5,
    6: 6,
    7: 7,
    8: 8,
    9: 9,
    10: 10,
    "jack": 10,
    "queen": 10,
    "king": 10,
    "ace": 11
}

total_count = sum([cards[card] for card in cards])

print("Welcome, press enter to play")
input()

def deal_card():
    card_name, card_value = random.choice(list(cards.cards))
    

if total_count > 21:
    ace = 1

if total_count > 21:
    print("Bust! You lose!")

if total_count == 21:
    print("Blackjack! You win!")
