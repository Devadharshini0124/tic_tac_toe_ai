import math
import os
import sys

class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]  # 3x3 board as a flat list
        self.current_player = 'X'  # Human is 'X', AI is 'O'
        self.game_over = False
        self.winner = None
        
    def print_board(self):
        """Display the current game board"""
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\n" + "="*30)
        print("      TIC-TAC-TOE AI")
        print("="*30)
        print("\n  You are X, AI is O\n")
        
        for row in range(3):
            print("  " + " | ".join(self.board[row*3:(row+1)*3]))
            if row < 2:
                print("  " + "-"*9)
        
        print("\n" + "="*30)
        
        # Show position numbers for reference
        print("\nPosition numbers:")
        print(" 1 | 2 | 3 ")
        print("-----------")
        print(" 4 | 5 | 6 ")
        print("-----------")
        print(" 7 | 8 | 9 ")
        print()
    
    def print_board_no_clear(self):
        """Display the board without clearing the screen (for showing after move)"""
        print("\n" + "="*30)
        print("      TIC-TAC-TOE AI")
        print("="*30)
        print("\n  You are X, AI is O\n")
        
        for row in range(3):
            print("  " + " | ".join(self.board[row*3:(row+1)*3]))
            if row < 2:
                print("  " + "-"*9)
        
        print("\n" + "="*30)
        print()
    
    def make_move(self, position, player):
        """Make a move on the board"""
        if self.board[position] == ' ':
            self.board[position] = player
            return True
        return False
    
    def available_moves(self):
        """Return list of available positions"""
        return [i for i, spot in enumerate(self.board) if spot == ' ']
    
    def check_winner(self):
        """Check if there's a winner or a tie"""
        # Winning combinations
        win_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
            [0, 4, 8], [2, 4, 6]              # diagonals
        ]
        
        for combo in win_combinations:
            a, b, c = combo
            if self.board[a] != ' ' and self.board[a] == self.board[b] == self.board[c]:
                return self.board[a]  # Return the winner ('X' or 'O')
        
        # Check for tie
        if ' ' not in self.board:
            return 'Tie'
        
        return None
    
    def minimax(self, depth, is_maximizing, alpha, beta):
        """
        Minimax algorithm with alpha-beta pruning
        Returns the best score for the current board state
        """
        result = self.check_winner()
        
        # Terminal states
        if result == 'O':  # AI wins
            return 10 - depth
        elif result == 'X':  # Human wins
            return depth - 10
        elif result == 'Tie':  # Tie
            return 0
        
        if is_maximizing:
            best_score = -math.inf
            for move in self.available_moves():
                # Make the move
                self.board[move] = 'O'
                # Recursively get the score
                score = self.minimax(depth + 1, False, alpha, beta)
                # Undo the move
                self.board[move] = ' '
                # Update best score
                best_score = max(score, best_score)
                # Alpha-beta pruning
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break
            return best_score
        else:
            best_score = math.inf
            for move in self.available_moves():
                # Make the move
                self.board[move] = 'X'
                # Recursively get the score
                score = self.minimax(depth + 1, True, alpha, beta)
                # Undo the move
                self.board[move] = ' '
                # Update best score
                best_score = min(score, best_score)
                # Alpha-beta pruning
                beta = min(beta, best_score)
                if beta <= alpha:
                    break
            return best_score
    
    def get_best_move(self):
        """Find the best move for the AI using minimax"""
        best_score = -math.inf
        best_move = None
        
        # If it's the first move, make it faster by choosing center or corner
        if len(self.available_moves()) == 9:
            # Prefer center, then corners
            if self.board[4] == ' ':
                return 4
            else:
                return 0
        
        # Otherwise, use minimax
        for move in self.available_moves():
            self.board[move] = 'O'
            score = self.minimax(0, False, -math.inf, math.inf)
            self.board[move] = ' '
            
            if score > best_score:
                best_score = score
                best_move = move
        
        return best_move
    
    def human_turn(self):
        """Handle human player's turn - board stays visible while asking for input"""
        print()  # Add a blank line before asking for input
        while True:
            try:
                move = input("Enter your move (1-9) or 'q' to quit: ").strip()
                
                if move.lower() == 'q':
                    print("\nThanks for playing!")
                    sys.exit(0)
                
                move = int(move) - 1  # Convert to 0-based index
                
                if move < 0 or move > 8:
                    print("Invalid position! Please enter a number between 1 and 9.")
                    continue
                
                if self.board[move] != ' ':
                    print("That position is already taken! Try again.")
                    continue
                
                # Make the move
                self.make_move(move, 'X')
                # Show the updated board without clearing
                print(f"\nYou placed 'X' at position {move + 1}")
                self.print_board_no_clear()
                return
                
            except ValueError:
                print("Invalid input! Please enter a number between 1 and 9.")
    
    def ai_turn(self):
        """Handle AI player's turn"""
        print("\nAI is thinking...")
        move = self.get_best_move()
        self.make_move(move, 'O')
        # Show the updated board without clearing
        print(f"AI placed 'O' at position {move + 1}")
        self.print_board_no_clear()
    
    def play(self):
        """Main game loop"""
        print("\nWelcome to Tic-Tac-Toe with an unbeatable AI!")
        print("You are 'X', the AI is 'O'.")
        print("The board positions are numbered 1-9 as shown below.")
        print("Good luck!\n")
        
        input("Press Enter to start...")
        
        # Show initial empty board
        self.print_board()
        
        while not self.game_over:
            # Check for winner
            self.winner = self.check_winner()
            if self.winner:
                self.game_over = True
                break
            
            if self.current_player == 'X':
                # Human's turn
                self.human_turn()
                self.current_player = 'O'
            else:
                # AI's turn
                self.ai_turn()
                self.current_player = 'X'
        
        # Game over, show final result
        if self.winner == 'X':
            print("🎉 Congratulations! You won! 🎉")
        elif self.winner == 'O':
            print("🤖 AI wins! Better luck next time! 🤖")
        else:
            print("🤝 It's a tie! Good game! 🤝")
        
        play_again = input("\nPlay again? (y/n): ").strip().lower()
        if play_again == 'y':
            self.__init__()  # Reset the game
            self.play()
        else:
            print("\nThanks for playing! Goodbye!")

def explain_algorithm():
    """Explain the Minimax algorithm with alpha-beta pruning"""
    print("\n" + "="*50)
    print("MINIMAX ALGORITHM WITH ALPHA-BETA PRUNING")
    print("="*50)
    print("\nHow the AI works:")
    print("1. The AI explores all possible future game states")
    print("2. It assigns scores to each outcome:")
    print("   - AI wins: +10 (adjusted for move depth)")
    print("   - Human wins: -10 (adjusted for move depth)")
    print("   - Tie: 0")
    print("3. The AI maximizes its score while assuming the human will minimize it")
    print("\nAlpha-Beta Pruning:")
    print("- Eliminates branches that won't affect the final decision")
    print("- Dramatically reduces computation time")
    print("- Makes the algorithm efficient enough for Tic-Tac-Toe")
    print("\nResult: The AI is UNBEATABLE - it will either win or tie every game!")
    print("="*50)
    input("\nPress Enter to continue to the game...")

# Main program
if __name__ == "__main__":
    # Show algorithm explanation first
    explain_algorithm()
    
    # Start the game
    game = TicTacToe()
    game.play()