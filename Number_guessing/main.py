class Guess:
    def __init__(self, num):
        self.num = num

    def start(self, guessed_no):
        if self.num == guessed_no:
            print("hell yeaaaahhhh Correct guess!🥳")
            return True
        elif guessed_no > self.num:
            print("Too high.🙃 Guess a little lower.")
            return False
        else:
            print("Too low.😒 Guess a little higher.")
            return False


n1 = Guess(18)

while True:
    user_guess = int(input("Guess the number between 1 to 50: "))
    if n1.start(user_guess):
        break
