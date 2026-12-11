from content.story import play_story
from security.security import audit_log


def run_game():
    try:
        play_story()
    except (EOFError, KeyboardInterrupt):
        audit_log("Game End", "Interrupted")
        print("\nGame closed.")
