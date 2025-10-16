from game import TicTacToeGame
import random
from copy import deepcopy
class Player:
    def __init__(self, mark):
        self.mark = mark
    def get_move(self, game):
        while True:
            try:
                print("input next move in col, row (Ex: 1,0)")
                player_input = input()
                row, col = player_input.split(",")
                row = int(row)
                col = int(col)
                if game.position_is_valid(row,col):
                 return row,col
                else:
                 print("Not a legal move, try again.")
            except:
               print("Invalid input, try again")

class AIRandomPlayer:
   def __init__(self, mark):
      self.mark = mark

   def get_move(self, game):
      available_spaces = game.get_available_spaces()
      row, col = random.choice(available_spaces)
      return (row, col)
   
class PikaHeadAIPlayer(Player):
   def __init__(self, mark):
      super().__init__(mark)

   def get_move(self, game):
      available_spaces = game.get_available_spaces()
      for row, col in available_spaces:
         future_days = TicTacToeGame()
         future_days.board = deepcopy(game.board)
         future_days.board[row][col] = self.mark
         if future_days.check_win(self.mark):
            return (row, col)
      oppMark = 'X' if self.mark == 'O' else 'O'
      for row, col in available_spaces:
         future_days = TicTacToeGame()
         future_days.board = deepcopy(game.board)
         future_days.board[row][col] = oppMark
         if future_days.check_win(oppMark):
            return (row,col)
        #  silly code starts here vvv
      PREFERRED_SPACES = [(0,0),(0,2),(2,0),(2,2)]
      secondary_spaces = []
      
      if available_spaces.count("_") == 9: #  "am I going first?"
         row, col = random.choice(PREFERRED_SPACES)
         return (row, col)
      else:
         if available_spaces.count("_") == 8: #  going second
            if game.board[1][1] == "_":
                for space in PREFERRED_SPACES:
                 if game.board[space] == "_":
                    secondary_spaces.append(space)
                    if len(secondary_spaces) == 4:
                        row, col = random.choice(PREFERRED_SPACES)
                        return (row, col)
                    else:
                       row, col = 1,1
                       return (row,col)
            else: 
             row, col = random.choice(PREFERRED_SPACES)
             return row, col
               
         
      row, col = random.choice(available_spaces)
      return(row,col)
