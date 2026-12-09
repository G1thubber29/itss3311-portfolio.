# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 3: Guess the Secret Number
# Student Name: Aiden Cheung
# Date: 9/14/2026
# File: guess_secret_number.py
#
# Description:
# Player keeps guessing a secret number until correct.
# Reports too high/too low after each guess, and the
# total number of attempts once they succeed.
# Uses: variables, input(), int(), while loop, if/elif/else
# =========================================================

secret = 77
attempts = 0
guess = int(input("Guess any number between 1 and 100:"))
while guess != secret:
    if guess < secret:
        print ("Too low, try a bigger number!")
    else:
        print("Too high, try a smaller number!")
    guess = int(input("What is your next guess?"))
    attempts = attempts + 1
print("You got it! It took you", attempts, "attempts.")