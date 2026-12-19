from abc import ABC, abstractmethod


class Player(ABC):
    def __init__(self, name):
        self.name = name
        self.score = 0

    @abstractmethod
    def play_round(self, difficulty):
        pass

    def is_eliminated(self):
        return self.score < 0


class Attacker(Player):
    def play_round(self, difficulty):
        if difficulty <= 5:
            self.score += 10
        else:
            self.score -= 5


class Defender(Player):
    def play_round(self, difficulty):
        if difficulty <= 7:
            self.score += 5
        else:
            self.score -= 3


if __name__ == '__main__':
    players = [Attacker("Ali"), Attacker("Sara"), Defender("Omar"), Defender("Mona")]
    difficulties = [3, 6, 8, 4]

    for d in difficulties:
        for p in players:
            if not p.is_eliminated():
                p.play_round(d)

    alive = list(filter(lambda p: not p.is_eliminated(), players))
    ranking = sorted(alive, key=lambda p: p.score, reverse=True)

    print("--- Final Ranking ---")
    for i, p in enumerate(ranking, 1):
        print(f"{i}. {p.name} ({type(p).__name__}) = {p.score}")

    print(f"Alive: {len(alive)} │ Eliminated: {len(players) - len(alive)}")
