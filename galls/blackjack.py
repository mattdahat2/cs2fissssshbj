# blackjack.py
import random
import time  # Ensure this is imported
from enum import Enum
from utils import write_command, press_key

class Suit(Enum):
    HEARTS = "♥"
    DIAMONDS = "♦"
    CLUBS = "♣"
    SPADES = "♠"

class Card:
    def __init__(self, suit, rank, value):
        self.suit = suit
        self.rank = rank
        self.value = value

class BlackjackGame:
    def __init__(self):
        self.deck = []
        self.dealer_hand = []
        self.player_hand = []
        self.current_player = None
        self.game_active = False
        self.initialize_deck()
    
    def initialize_deck(self):
        ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
        values = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]  # Aces start as 11
        
        for suit in Suit:
            for i in range(len(ranks)):
                self.deck.append(Card(suit, ranks[i], values[i]))
        
        self.shuffle_deck()
    
    def shuffle_deck(self):
        random.shuffle(self.deck)
    
    def start_game(self, username):
        if self.game_active:
            write_command(f"say [BLACKJACK] Game already in progress!")
            press_key()
            return
            
        self.current_player = username
        self.game_active = True
        self.deck = []
        self.dealer_hand = []
        self.player_hand = []
        self.initialize_deck()
        
        # Deal initial cards
        self.player_hand.append(self.deal_card())
        self.dealer_hand.append(self.deal_card(hidden=True))
        self.player_hand.append(self.deal_card())
        self.dealer_hand.append(self.deal_card())
        
        self.show_initial_hands()
    
    def deal_card(self, hidden=False):
        if len(self.deck) == 0:
            self.initialize_deck()
        
        card = self.deck.pop()
        return (card, hidden)
    
    def show_initial_hands(self):
        # Show player's hand
        hand_str = ", ".join([f"{card.rank}{card.suit.value}" for card, hidden in self.player_hand])
        total = self.calculate_hand_value([card for card, hidden in self.player_hand])
        write_command(f"say [BLACKJACK] {self.current_player}'s hand: {hand_str} (Total: {total})")
        press_key()
        
        # Show dealer's hand (one hidden)
        visible_card = next(card for card, hidden in self.dealer_hand if not hidden)
        write_command(f"say [BLACKJACK] Dealer's hand: [Hidden], {visible_card.rank}{visible_card.suit.value}")
        press_key()
    
    def hit(self, username):
        if not self.game_active or username != self.current_player:
            return
            
        card, _ = self.deal_card()
        self.player_hand.append((card, False))
        total = self.calculate_hand_value([card for card, hidden in self.player_hand])
        
        write_command(f"say [BLACKJACK] {username} hits and gets {card.rank}{card.suit.value}. Total: {total}")
        press_key()
        
        if total > 21:
            write_command(f"say [BLACKJACK] {username} busts! Game over.")
            press_key()
            self.game_active = False
    
    def stand(self, username):
        if not self.game_active or username != self.current_player:
            return
            
        # Reveal dealer's hidden card
        for i, (card, hidden) in enumerate(self.dealer_hand):
            if hidden:
                self.dealer_hand[i] = (card, False)
        
        dealer_hand = [card for card, hidden in self.dealer_hand]
        dealer_total = self.calculate_hand_value(dealer_hand)
        
        hand_str = ", ".join([f"{card.rank}{card.suit.value}" for card in dealer_hand])
        write_command(f"say [BLACKJACK] Dealer's hand: {hand_str} (Total: {dealer_total})")
        press_key()
        
        # Dealer hits until 17 or higher
        while dealer_total < 17:
            time.sleep(1)
            card, _ = self.deal_card()
            self.dealer_hand.append((card, False))
            dealer_total = self.calculate_hand_value([card for card, hidden in self.dealer_hand])
            
            write_command(f"say [BLACKJACK] Dealer hits and gets {card.rank}{card.suit.value}. Total: {dealer_total}")
            press_key()
        
        time.sleep(1)
        if dealer_total > 21:
            write_command(f"say [BLACKJACK] Dealer busts! {self.current_player} wins!")
        else:
            player_total = self.calculate_hand_value([card for card, hidden in self.player_hand])
            if player_total > dealer_total:
                write_command(f"say [BLACKJACK] {self.current_player} wins! ({player_total} vs {dealer_total})")
            elif player_total == dealer_total:
                write_command(f"say [BLACKJACK] Push! ({player_total} vs {dealer_total})")
            else:
                write_command(f"say [BLACKJACK] Dealer wins! ({dealer_total} vs {player_total})")
        press_key()
        
        self.game_active = False
    
    def calculate_hand_value(self, hand):
        total = sum(card.value for card in hand)
        aces = sum(1 for card in hand if card.rank == "A")
        
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1
        
        return total

# Global game instance
blackjack_game = BlackjackGame()