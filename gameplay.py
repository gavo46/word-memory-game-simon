import random

class Simon:
    def __init__(self, difficulty, words):
        self.word_list = self.set_words(difficulty, words)
        self.words = words
        self.played_seq = []
        self.pts = 0
        self.round = 1
        self.time = self.set_time(difficulty)

    def set_words(self, difficulty, words):
        new_word_list = []
        if difficulty == 1:
            for word in words:
                if len(word) <= 5:
                    new_word_list.append(word)
        elif difficulty == 2:
            for word in words:
                if len(word) <= 8:
                    new_word_list.append(word)
        else:
            new_word_list = words
        return new_word_list

    def set_time(self, difficulty):
        if difficulty == 1:
            return 5
        elif difficulty == 2:
            return 4
        else:
            return 3

    # REMEMBER: SEQUENCE, ROUND, TIME
    def one_round(self):
        word = random.choice(self.word_list)
        self.played_seq.append(word)
        return [self.played_seq, self.round, self.time]
    
    # REMEMBER: SEQUENCE, ROUND, TIME, CORRECT, POINTS
    def check(self, guess):
        guess_list = guess.strip().split()
        correct = False
        if guess_list == self.played_seq:
            correct = True
        if correct:
            last_word = self.played_seq[-1]
            self.pts += len(last_word) * self.round
            self.round += 1
        return [self.played_seq, self.round, self.time, correct, self.pts]

    def reset(self):
        self.played_seq = []
        self.pts = 0
        self.round = 1