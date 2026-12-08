# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 2: Profile Card Builder
# Student Name: Aiden Cheung
# Date: 9/8/2026
# File: profile_card.py
#
# Description:
# Collects a user's name, age, hobby, and city, calculates
# their birth year, and prints a labeled profile card.
# Uses: variables, input(), int(), subtraction, print()
# =========================================================

name = input("What is your name?")
age = int(input("How old are you?"))
hobby = input("What is your favorite hobby?")
city = input("What city are you from?")
current_year = 2026
birth_year = current_year - age
print ("---- Profile Card ----")
print ("Name:", name)
print ("Age:", age)
print("Birth Year:", birth_year)
print("Hobby:", hobby)
print("City:", city)
print ("-----------------------")