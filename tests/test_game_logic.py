from pathlib import Path

from streamlit.testing.v1 import AppTest

from logic_utils import check_guess

def test_new_game_resets_ended_game_status():
    app_path = Path(__file__).parents[1] / "app.py"
    app = AppTest.from_file(str(app_path)).run(timeout=15)
    app.session_state["status"] = "lost"

    app.button[1].click().run(timeout=15)

    assert app.session_state["status"] == "playing"

def test_winning_guess():
    # If the secret is 50 and guess is 50, it should be a win
    result = check_guess(50, 50)
    assert result == "Win"

def test_guess_too_high():
    # If secret is 50 and guess is 60, hint should be "Too High"
    result = check_guess(60, 50)
    assert result == "Too High"

def test_guess_too_low():
    # If secret is 50 and guess is 40, hint should be "Too Low"
    result = check_guess(40, 50)
    assert result == "Too Low"
