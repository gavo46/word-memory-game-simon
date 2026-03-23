from flask import Flask, render_template, request, redirect, session
from gameplay import Simon
import random

app = Flask(__name__)

app.secret_key = "WHEREARTTHYSPICE"

def load_words():
    with open("google-10000-english copy.txt") as f:
        return [line.strip() for line in f if line.strip()]

WORDS = load_words()

@app.route("/")
def home():
    return render_template('index.html')

@app.route("/start")
def start():
    difficulty = int(request.args.get("difficulty"))
    game = Simon(difficulty, WORDS)
    session["sequence"] = []
    session["round"] = 1
    session["difficulty"] = difficulty
    session["points"] = 0
    return redirect("/a_round")

@app.route("/a_round")
def a_round():
    game = Simon(session["difficulty"], WORDS)

    game.played_seq = session["sequence"]
    game.round = session["round"]
    game.pts = session["points"]

    sequence, round_num, time_limit = game.one_round()

    session["sequence"] = game.played_seq
    session["round"] = game.round
    session["points"] = game.pts

    return render_template("round.html", sequence=sequence, time=time_limit, round=round_num)
    
@app.route("/check_answer", methods=["POST"])
def check_answer():
    guess = request.form.get("guess")
    game = Simon(session["difficulty"], WORDS)

    game.played_seq = session["sequence"]
    game.round = session["round"]
    game.pts = session["points"]
    
    sequence, round_num, time_limit, correct, pts = game.check(guess)

    session["sequence"] = game.played_seq
    session["round"] = game.round
    session["points"] = game.pts

    if correct:
        return redirect("/a_round")
    else:
        return render_template("gameover.html", points=pts, num=(round_num-1))


if __name__ == "__main__":
    app.run(debug=True)