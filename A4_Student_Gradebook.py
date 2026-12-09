#=========================
#ITSS 3311 - Assignment 4: Student Grade Book Lookup
#Student Name: Aiden Cheung
#Date: 9/21/2026
#File: grade_book_lookup.py
#=========================

gradebook = {
    "Greg": [88, 92, 79],
    "Luka": [77, 73, 79],
    "Cooper": [78, 84, 91]
}
name = input("Enter a student's name: ")
if name in gradebook:
    scores = gradebook[name]
    average = sum(scores) / len(scores)
    highest = max(scores)
    above_count = 0
    for s in scores:
        if s > average:
            above_count = above_count + 1
    sorted_scores = sorted(scores, reverse=True)
    print(name + ":", scores)
    print("Average:", format(average, ".2f"))
    print("Highest:", highest)
    print("Scores above average:", above_count)
    print("Sorted (highest to lowest):", sorted_scores)
else:
    print(name, "was not found.")
    choice = input("would you like to add this student? (Y/N):")
    if choice.upper() == "Y":
        raw_scores = input("Enter the scores seperated by commas:")
        scores = [int(score.strip()) for score in raw_scores.split(",")]
        gradebook[name] = scores
        print(name, "added!")
        average = sum(scores) / len(scores)
        highest = max(scores)
        above_count = 0
        for s in scores:
            if s> average:
                above_count = above_count + 1
        sorted_scores = sorted(scores, reverse=True)
        print(name + ":", scores)
        print("Average:", format(average, ".2f"))
        print("Highest:", highest)
        print("Scores above average:", above_count)
        print("Sorted (highest to lowest):", sorted_scores)