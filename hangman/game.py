
import hangman.wordss as wordss
import random

def choose_secret_word(words: list[str]) -> str:
    word = words[random.randint(0,len(words)-1)]
    return word


def init_state(secret: str, max_tries: int) -> dict:

    game_mode = {
        "secret" :secret,
        "display": ["_"] * len(secret),
        "guessed": [],
        "wrong_guesses":0,
        "max_tries": max_tries
    }
    
    return game_mode

def validate_guess(ch: str, guessed: set[str]) -> tuple[bool, str]:
    if isinstance(ch,str):
        if ch == len(1):
            if ch  not in guessed:
                return (True, "תקין")
    return (False, " תבחר אות אחרת")


def apply_guess(state: dict, ch: str) -> bool:
    for i in state["secret"]:
        if i == ch:
            return True
    return False
    

def is_won(state: dict) -> bool:
    if state["secret"] == state["guessed"]:
        return True
    return False

def is_lost(state: dict) -> bool:
    if state["wrong_guesses"] >= state["max_tries"]:
        return True
    return False

def render_display(state: dict) -> str:
    ch = prompt_guess()
    for i,x in enumerate(state["guessed"]):
        if x == ch:
            state["display"][i] = x
            return state["display"]
        else:
            state["guessed"].add = x
            return state["display"]


def render_summary(state: dict) -> str:
    return state["display"],state["guessed"] 


def prompt_guess() -> str:
    guess = input("נחש אות אחת:")
    return guess


def print_status(state: dict) -> None:
    print(
        f"""
        {state["display"]}
        {state["guessed"]}
        {state["wrong_guesses"]}
        {state["max_tries"]}
          """)

def print_result(state: dict) -> None:
     if "_" not in init_state(state["display"]):
        print(
            f"""
            ניצחת
            {state["display"]}
            {state["guessed"]}
            {state["wrong_guesses"]}
            {state["max_tries"]}
            """)
     else:
         print(
            f"""
            הפסדת
            {state["display"]}
            {state["guessed"]}
            {state["wrong_guesses"]}
            {state["max_tries"]}
            """)

