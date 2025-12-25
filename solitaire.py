#!/usr/bin/python3
# chrstnjeronimo@gmail.com
# solitaire.py
# Solitaire card game (Assignment #5 - unfinished)

import color
from color import bgcolor, fgcolor, nocolor
from cards import ( fresh_deck,
                    shuffle,
                    print_card,
                    cardFromName,
                    pipsFromCard,
                    suitFromCard,
                    suit
)

class Solitaire:
    def __init__(self):
        self.deck = fresh_deck()
        self.shuffle_deck()
        self.tableau = self.deal_tableau()
        self.foundation = [[], [], [], []]
        self.reshuffles_remaining = 6
        

    def shuffle_deck(self):
        shuffle(self.deck)

    def deal_tableau(self):
        tableau = [[]for _ in range(6)]

        for col in range(6):
            if len(self.deck) >= 2:
                tableau[col].append(self.deck.pop())
                tableau[col].append(self.deck.pop())


        return tableau
    

    def print_game(self):
        bgcolor(color.GREEN)
        print("\nFoundations: ", flush = True)
        for i in range(4):
            if len(self.foundation[i]) > 0:
                card = self.foundation[i][-1]
                print(f"{suit[i]}: ", end="")
                print_card(card)
            else:
                print(f"{suit[i]}: Empty", end=" ")

        print("\n\nTableau: ", end="")
        for i in range(6):
            print(f" {i + 1} ", end=" ")
        print()
        
        max_height = 0
        for col in self.tableau:
            if len(col) > max_height:
                max_height = len(col)
        
        for i in range(max_height):
            for col in self.tableau:
                if i < len(col):
                    card = col[i]
                    print_card(card)
                else:
                    bgcolor(color.GREEN)
                    print("   ", end=" ")
            print()

        nocolor(0)

    def search_for_card(self, card_str):
        card = cardFromName(card_str)
        if card == -1:
            return None
        for col_idx, col in enumerate(self.tableau):
            if card in col:
                return col_idx, col.index(card)
        return None
    
    def refill_if_col_empty(self, col_idx):
        if len(self.tableau[col_idx]) == 0:
            if len(self.deck) > 0:
                new_card = self.deck.pop()
                self.tableau[col_idx].append(new_card)
                print(f"Dealt new card to column {col_idx + 1}")
    
    def is_valid_move(self, from_pile, to_pile):
        if from_pile < 0 or from_pile >= 6 or to_pile < 0 or to_pile >= 6:
            return False
        
        if len(self.tableau[from_pile]) == 0:
            return False
        
        from_card = self.tableau[from_pile][-1]
        
        if len(self.tableau[to_pile]) == 0:
           # return pipsFromCard(from_card) == 12
            return True
        
        to_card = self.tableau[to_pile][-1]
        
        if suitFromCard(from_card) == suitFromCard(to_card):
            if pipsFromCard(from_card) == pipsFromCard(to_card) - 1:
                return True
        return False

    def move_to_column(self, card_str, target_column):
        search_result = self.search_for_card(card_str)
        if search_result:
            card_col, card_position = search_result
            cards_to_move = self.tableau[card_col][card_position:]
            moving_card = cards_to_move[0]
            valid = False
            if len(self.tableau[target_column]) == 0:
                valid = True
            else:
                target_card = self.tableau[target_column][-1]
                if suitFromCard(moving_card) == suitFromCard(target_card):
                    if pipsFromCard(moving_card) == pipsFromCard(target_card) - 1:
                        valid = True

            if valid:
                self.tableau[card_col] = self.tableau[card_col][:card_position]
                self.tableau[target_column].extend(cards_to_move)
                print(f"Moved {card_str} to column {target_column + 1}")
                self.refill_if_col_empty(card_col)
            else:
                print("Invalid move.")
        else:
            print("card not found.")

    def move_to_foundation(self, card_str):
        search_result = self.search_for_card(card_str)
        if not search_result:
            print("Cars not found.")
            return

        col_idx, card_pos = search_result
        if card_pos != len(self.tableau[col_idx]) - 1:
            print("Card must be at bottom of column.")
            return

        card = self.tableau[col_idx][-1]
        suit_idx = suitFromCard(card)

        valid = False
        if len(self.foundation[suit_idx]) == 0:
            if pipsFromCard(card) == 0:
                valid = True
        else:
            top_card = self.foundation[suit_idx][-1]
            if pipsFromCard(card) == pipsFromCard(top_card) + 1:
                valid = True

        if valid:
            self.foundation[suit_idx].append(card)
            self.tableau[col_idx].pop()
            print("Moved to foundation.")
            self.refill_if_col_empty(col_idx)
        else:
            print("Incalid foundation move.")
        
    def reshuffle(self):
        """
        Reshuffles the tableau piles if no moves are possible.
        """
        if self.reshuffles_remaining > 0:
            self.reshuffles_remaining -= 1
            tableau_cards = [card for col in self.tableau for card in col if card != -1]
            all_cards = tableau_cards + self.deck
            
            shuffle(all_cards)

            # Re-deal shuffled cards back to tableau columns
            self.tableau = [[] for _ in range(6)]

            #col = 0
            for col in range(6):
                if len(all_cards) >= 2:
                    self.tableau[col].append(all_cards.pop())
                    self.tableau[col].append(all_cards.pop())

            self.deck = all_cards

            print(f"Reshuffled! Remaining: {self.reshuffles_remaining}")
        else:
            print("No reshuffles left!")

    def play_game(self):
        while True:
            self.print_game()
            user_input = input("Enter your move (e.g., 'AH 1' to move Ace of Hearts to column 1, 'shuf' to reshuffle): ").strip().lower()
            
            if user_input == "quit":
                break
            elif user_input == "shuf":
                self.reshuffle()
            elif user_input == "help":
                print("Commands: 'shuf' to reshuffle, 'cheat' to increase reshuffles, 'move [card] [column]'.")
            elif user_input == "cheat":
                self.reshuffles_remaining += 6
                print(f"Cheats remaining: {self.reshuffles_remaining}")
            elif len(user_input.split()) == 1:
                self.move_to_foundation(user_input)
            elif len(user_input.split()) == 2:
                parts = user_input.split()
                try:
                    self.move_to_column(parts[0], int(parts[1]) - 1)
                except ValueError:
                    print("Invalid column.")
            else:
                print("Invalid input!")


if __name__ == "__main__":
    solitaire = Solitaire()
    solitaire.play_game()
