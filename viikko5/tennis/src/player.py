class Player:
    def __init__(self, name):
        self.name=name
        self.m_score=0

    def add_point(self):
        self.m_score+=1