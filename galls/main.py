# main.py
import time
import re
import os
from dotenv import load_dotenv
from utils import write_command, press_key, press_key_no_delay, CONSOLE_FILE
from fish import cast_line
from blackjack import blackjack_game
from eightball import eight_ball

# Initialize environment
load_dotenv()

def listen(log_file):
    log_file.seek(0, os.SEEK_END)
    last_size = log_file.tell()

    while True:
        current_size = os.stat(log_file.name).st_size
        if current_size < last_size:
            log_file.seek(0, os.SEEK_SET)
            last_size = current_size

        line = log_file.readline()
        if not line:
            time.sleep(0.1)
            continue

        print(line.strip())
        parse(line)
        last_size = log_file.tell()

def parse(line):
    regex = re.search(
        r"\[(?:ALL|(?:C)?(?:T)?)\]\s+(.*?)[‎|﹫\w+]?\s*(?:\[DEAD\])?:\s?(\S+)?\s?(\S+)?", 
        line, 
        flags=re.UNICODE
    )
    
    username = regex.group(1) if regex else ""
    command = regex.group(2) if regex else ""
    args = regex.group(3) if regex else ""

    match command:
        case "!disconnect":
            write_command("disconnect")
            press_key()
        
        case "!i":
            if args:
                inspect_link = re.search(r"steam:\/\/rungame\/730\/[0-9]+\/\+csgo_econ_action_preview%20([A-Za-z0-9]+)", args)
                if inspect_link:
                    write_command(f"gameui_activate;csgo_econ_action_preview {inspect_link.group(1)}\n say Opened inspect link on my client.")
                else:
                    write_command("say Invalid inspect link.")
            else:
                write_command("say No inspect link provided.")
            press_key()
        
        case "!switchhands":
            write_command("switchhands \n say Switched viewmodel.")
            press_key()
        
        case "!play":
            if args:
                write_command(f"play {args}\n say Playing {args}.")
            else:
                write_command("say No sound provided")
            press_key()
        
        case "!flash":
            write_command("say fuck you.")
            press_key()
            write_command("flashbangs")
            for _ in range(13):
                press_key_no_delay()
                time.sleep(0.01 / 13)
        
        case "!fish":
            cast_line(username)

        case "!bjstart":
            if blackjack_game.game_active:
                write_command(f"say [BLACKJACK] Game already in progress with {blackjack_game.current_player}!")
            else:
                blackjack_game.start_game(username)
            press_key()
        
        case "!bjhit":
            blackjack_game.hit(username)
        
        case "!bjstand":
            blackjack_game.stand(username)

        case "!8ball":
            eight_ball.shake(username, args if args else "")
        
        case _:
            pass

if __name__ == '__main__':
    try:
        with open(CONSOLE_FILE, "r", encoding="utf-8") as log_file:
            print("Command processor started - waiting for input...")
            listen(log_file)
    except FileNotFoundError:
        print(f"Error: Could not find console file at {CONSOLE_FILE}")
    except KeyboardInterrupt:
        print("\nShutting down gracefully...")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")