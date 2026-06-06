#Shreya Dixit
# Final Project
# December 10, 2024
# Citations
# ANSCI escape codes:Followed by the command, somtimes delimited by opening square bracket ([), known as a Control Sequence Introducer (CSI), optionally followed by arguments and the command itself.
#https://stackoverflow.com/questions/15580303/python-output-complex-line-with-floats-colored-by-value
#https://www.w3schools.com/python/module_random.asp: random.choice() :Returns a random element from the given sequence
#https://www.w3schools.com/python/ref_keyword_none.asp: The None keyword is used to define a null value, or no value at all.
#https://stackoverflow.com/questions/3257919/what-is-the-difference-between-is-none-and-none
# https://stackoverflow.com/questions/419163/what-does-if-name-main-do,

import random #we need to import random module because we will be randomly choosing words from the wordle list

COLORS = {      # defining a dictionary of colors
    'green': '\033[92m',   # Green for correct letters (https://stackoverflow.com/questions/15580303/python-output-complex-line-with-floats-colored-by-value)
    'yellow': '\033[93m',  # Yellow for correct letters in the wrong position (https://stackoverflow.com/questions/15580303/python-output-complex-line-with-floats-colored-by-value)
    'gray': '\033[90m',    # Gray for incorrect letters (https://stackoverflow.com/questions/15580303/python-output-complex-line-with-floats-colored-by-value)
    'reset': '\033[0m'     # Reset color (https://stackoverflow.com/questions/15580303/python-output-complex-line-with-floats-colored-by-value)
}

class TextInterface: # this is the class which will handle the interaction between the user and the game

    def message(self): # First line which gets displayed before the game starts
        print("Welcome to the world's bestest game!") #greets the user when the game begins

    def colored_letterguess(self, guess, feedback):
        colored_guess = "" # colored guess is empty string to store the colored guesses
        for i in range(len(guess)): #for every letter in the guess word
            if feedback[i] == "🟩": #if I get the green feedback
                colored_guess = colored_guess + f"{COLORS['green']}{guess[i]}{COLORS['reset']}" # took help from a friend in this, so here I basically appended the green color followed by the letter guessed correctly and then it resets the color
            elif feedback[i] == "🟨": #If I get the yellow feedback
                colored_guess = colored_guess + f"{COLORS['yellow']}{guess[i]}{COLORS['reset']}" # appended yellow color, guess letter and resetting the color
            else: # or if it is neither green nor yellow then:
                colored_guess = colored_guess + f"{COLORS['gray']}{guess[i]}{COLORS['reset']}" # appending gray color, incorrect guess and resetting the color
        return colored_guess # because it will be used later in the game
    
    def current_stateofgame(self, guesses, max_guesses): 
        print("\nCurrent Game State:")
        for guess, feedback in guesses: #for every guess made by the user, the feedback (feedback var is defined in another class) in the guesses is shown as
            show_letters = self.colored_letterguess(guess, feedback) # calling colored_letterguess method
            print(show_letters)
        for i in range(max_guesses - len(guesses)): #for the remaining attempts left it shows stars
            print("*****")  
    
    def summary(self, guesses):
        print("\nHere is the summary of the brain mania wordle")
        for guess, feedback in guesses: #for every word guesses, the feedback is
            for square in feedback: # for every feedback symbol
                print(square, end="") #prints the symbol in the same line
            print() # Adds a new line after each guess

    def guess_the_word(self):
        return input("Enter your guess: ").strip().upper() #Asks for the guess and convert the letters in uppercase and removes any whitespaces

    def win_message(self, attempts):
        print(f"Congratulations! You guessed the word in {attempts} attempts!") #If the user wins

    def lose_message(self, real_word):
        print(f"Game over! The word was {real_word}.") # If the user loses

    def play_again(self):
        return input("Do you want to play again? (Y/N): ").strip().upper() # asks the user if they want to play again
    
    def display_summary(self, attempts, max_guesses, win):
        if win:
            print(f"Wordle {attempts}/{max_guesses} attempts")
        else:
            print(f"Wordle {max_guesses}/{max_guesses} attempts")  # Shows 6/6 if failed after max guesses


class WordleGame:
    def __init__(self, word_list, interface):
        self.word_list = word_list  #wordle list
        self.interface = interface #stores interface object of the TextInterface class
        self.real_word = random.choice(self.word_list).upper() # https://www.w3schools.com/python/module_random.asp
        self.guesses = [] # guesses are stored in a list 
        self.max_guesses = 6 # maximum guesses that can be made

    def check_guess(self, guess):
        feedback = [] # feedback is a empty list
        real_word_list = list(self.real_word) # each letter of the real word will be stored in a list
        guess_list = list(guess) #each letter of the guess will be stored in a list

        for i in range(len(guess)): #for every letter in the guess word
            if guess[i] == self.real_word[i]: #If the guess letter matches the target letter
                feedback.append("🟩")
                real_word_list[i] = None  # Remove matched letter from real_word_list and prevents this letter from being matched again in later checks 
             #https://www.w3schools.com/python/ref_keyword_none.asp
                guess_list[i] = None  # Mark guessed letter as processed
            else:
                feedback.append(None) #Adds none to the feedback list 


        for i in range(len(guess)):
            if feedback[i] is None: 
                if guess_list[i] is not None and guess_list[i] in real_word_list: #ensures that the letter in the guess list is not yet processed and if the letter exist in ths real word
                    feedback[i] = "🟨"
                    real_word_list[real_word_list.index(guess_list[i])] = None  # finds the first occurrence of the guessed letter in real_word_list (the target word) and sets it to None.
                else:
                    feedback[i] = "⬜"  # Incorrect letter
        return feedback

    def play(self):
        self.interface.message()
        while len(self.guesses) < self.max_guesses: # while the number of guesses are less than 6
            self.interface.current_stateofgame(self.guesses, self.max_guesses)
            guess = self.interface.guess_the_word()

            if len(guess) != 5: #return invalid if it is not a 5 letter word
                print("Invalid guess. Please enter a 5-letter word.")
                continue

            feedback = self.check_guess(guess)
            self.guesses.append((guess, feedback))

            if guess == self.real_word: #If the player guessed correctly
                self.interface.current_stateofgame(self.guesses, self.max_guesses)
                self.interface.win_message(len(self.guesses))
                self.interface.display_summary(len(self.guesses), self.max_guesses, win=True)
                self.interface.summary(self.guesses)
                return  

        self.interface.current_stateofgame(self.guesses, self.max_guesses) #If the user does not guess the word correctly
        self.interface.lose_message(self.real_word)
        self.interface.display_summary(len(self.guesses), self.max_guesses, win=False) 
        self.interface.summary(self.guesses)

        if self.interface.play_again():#calling the function from the TextInterface class
            self.reset_game() #calling the function from the TextInterface class
            self.play()#calling the function from the Wordle class
        else:
            print("Thanks for playing!")
    def reset_game(self):
        self.real_word = random.choice(self.word_list).upper() # https://www.w3schools.com/python/module_random.asp
        self.guesses = []


def word_list_load(filename):
    with open(filename, 'r') as file:
        return file.read().split()  


if __name__ == "__main__": # https://stackoverflow.com/questions/419163/what-does-if-name-main-do, without this line my play_again () was not working
    word_list = word_list_load("wordle-words.txt")
    interface = TextInterface()
    game = WordleGame(word_list, interface)
    game.play()
