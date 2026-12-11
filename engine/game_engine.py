from content.story import play_story


def run_game():
    try:
        play_story()
    except (EOFError, KeyboardInterrupt):
        print("\nGame closed.")
