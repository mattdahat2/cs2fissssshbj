# eightball.py
import random
from utils import write_command, press_key

class EightBall:
    def __init__(self):
        # Now with exactly 7 answers per category (21 total)
        self.responses = {
            "positive": [
                "It is certain.",
                "It is decidedly so.",
                "Without a doubt.",
                "Yes - definitely.",
                "You may rely on it.",
                "As I see it, yes.",
                "Signs point to yes."
            ],
            "neutral": [
                "Reply hazy, try again.",
                "Ask again later.",
                "Better not tell you now.",
                "Cannot predict now.",
                "Concentrate and ask again.",
                "The stars are uncertain.",
                "The answer is cloudy."
            ],
            "negative": [
                "Don't count on it.",
                "My reply is no.",
                "My sources say no.",
                "Outlook not so good.",
                "Very doubtful.",
                "The omens say no.",
                "Chances are slim."
            ]
        }
        
        # New equal-probability response selector
        self.all_responses = (
            self.responses["positive"] + 
            self.responses["neutral"] + 
            self.responses["negative"]
        )

    def shake(self, username, question):
        if not question:
            write_command("say [8BALL] Please ask a question (e.g. !8ball will I win?)")
            press_key()
            return

        # Select completely randomly from all responses
        response = random.choice(self.all_responses)
        write_command(f"say [8BALL] ✨ {username}'s question: '{question}?' | Answer: {response}")
        press_key()

# Global instance
eight_ball = EightBall()