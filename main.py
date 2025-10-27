import wordss 
import game


def play(words: list[str], max_tries: int = 10) -> None:
    init_state = game.init_state(words, max_tries)

    while True:
        if game.is_lost(init_state) == True:
            game.print_result(init_state)
            break
        if game.is_won (init_state) == True:
            game.print_result(init_state)
            break
        if game.apply_guess(init_state,"d") == True:
            game.render_display(init_state)
        game.validate_guess(init_state,game.prompt_guess())
print(play(wordss.words))