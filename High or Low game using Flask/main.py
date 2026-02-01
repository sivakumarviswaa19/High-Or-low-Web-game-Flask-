from flask import Flask
import random
app = Flask(__name__)
rand=random.randint(0,9)
@app.route('/')
def guess_game():
    return '<h1>Guess the Number between 0 and 9</h1>' \
            '<img src="https://i.giphy.com/3o7aCSPqXE5C6T8tBC.webp">'

@app.route('/<int:guess>')
def guess(guess):
    if guess<rand:
        return '<h1>Too low ! Guess again!</h1>' \
                '<img src="https://media.giphy.com/media/jD4DwBtqPXRXa/giphy.gif">'
    elif guess>rand:
        return '<h1>Too high ! Guess again!</h1>' \
                '<img src="https://media.giphy.com/media/3o6ZtaO9BZHcOjmErm/giphy.gif">'
    else:
        return '<h1>Your guess is Corect!!</h1>' \
                '<img src="https://media.giphy.com/media/4T7e4DmcrP9du/giphy.gif">'
if __name__ == '__main__':
    app.run(debug=True)