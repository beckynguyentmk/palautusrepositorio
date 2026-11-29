from player import Player

class TennisGame:
    MIN_DEUCE_SCORE=3
    MIN_ADV_SCORE=4
    SCOREBOARD={
        0: "Love",
        1: "Fifteen",
        2: "Thirty",
        3: "Forty"
    }

    def __init__(self, player1_name, player2_name):
        self.player1= Player(player1_name)
        self.player2 = Player(player2_name)

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1.add_point()
        elif player_name=="player2":
            self.player2.add_point()

    def score_difference(self):
        return self.player1.m_score-self.player2.m_score

    def is_deuce(self):
        return (self.score_difference()==0 and self.player1.m_score>=self.MIN_DEUCE_SCORE)

    def advantage_score(self, score_diff):
        if score_diff == 1:
            return "Advantage player1"
        if score_diff == -1:
            return "Advantage player2"
        if score_diff >= 2:
            return "Win for player1"

        return "Win for player2"

    def normal_score(self):
        player1_score=self.SCOREBOARD[self.player1.m_score]
        player2_score=self.SCOREBOARD[self.player2.m_score]
        return player1_score+'-'+player2_score

    def get_score(self):
        score_diff=self.score_difference()

        if score_diff==0:
            if self.is_deuce():
                return "Deuce"
            else:
                return self.SCOREBOARD[self.player1.m_score]+"-All"
        elif self.player1.m_score >= self.MIN_ADV_SCORE or self.player2.m_score >= self.MIN_ADV_SCORE:
            score=self.advantage_score(score_diff)
        else:
            score=self.normal_score()

        return score
