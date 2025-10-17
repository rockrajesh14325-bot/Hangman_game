import random as rd
print("Hi! welcome to the Hangman game\n all the best! ")
Word = ['Apple', 'energy', 'play']
rd.shuffle(Word)
choice_word = rd.choice(Word).lower()
Word_2 = []
for i in range(len(choice_word)):
    Word_2 += '_'
print(Word_2)

game_over = False
lives = 6

while not game_over:
    A = input("enter the guessed letter:").lower()
    correct_guess = False

    for i in range(len(choice_word)):
        letter = choice_word[i]
        if letter == A:
            Word_2[i] = A
            correct_guess = True

    if not correct_guess:
        lives -= 1
        print("you lose a life")

    print("Current word:", Word_2)

    if lives==5:
        print(''' o''')
    if lives == 4:
        print(''' o\n|''')
    if lives == 3:
        print(''' o\n/|''')
    if lives == 2:
        print('''o\n/|\\''')
    if lives == 1:
        print('''o\n/|\\\n/''')
    if lives == 0:
        print('''o\n/|\\\n/ \\''')
        print("you lose 😢")
        game_over = True

    if '_' not in Word_2:
        print("you win 😍")
        game_over = True












