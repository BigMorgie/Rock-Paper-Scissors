import random

choices=["rock","paper","scissors"]

print("Welcome to Rock, Paper, Scissors\n")

player1=input("Player 1 please choose from rock, paper, scissors \n").lower()


if player1 not in choices:
    print("invalid choice please choose rock paper or scissors")
    
computer= random.choice(choices)
if player1==computer:
    print(f"Player 1 choose {player1} and Computer choose {computer}")
    print("TIE GAME")
if player1== "rock":
    if computer == "scissors":
        print(f"Player 1 choose {player1} and Computer choose {computer}")
        print("Computer lost rock beats scissors")
    elif computer== "paper":
        print(f"player 1 choose {player1} and Computer choose {computer}")
        print("Player 1 lost paper beats rock")
if player1== "paper":
    if computer == "scissors":
        print(f"Player 1 choose {player1} and Computer choose {computer}")
        print("Player 1 lost scissors beats paper")
    elif computer== "rock":
        print(f"player 1 choose {player1} and Computer choose {computer}")
        print("Computer lost paper beats rock")

if player1== "scissors":
    if computer == "paper":
        print(f"player 1 choose {player1} and Computer choose {computer}")
        print("Computer lost scissors beats paper")
    elif computer== "rock":
        print(f"player 1 choose {player1} and Computer choose {computer}")
        print("Player 1 lost rock beats scissors")