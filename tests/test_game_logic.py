from pathlib import Path

from streamlit.testing.v1 import AppTest

from logic_utils import check_guess, get_range_for_difficulty


def test_new_game_resets_ended_game_status():
    app_path = Path(__file__).parents[1] / "app.py"
    app = AppTest.from_file(str(app_path)).run(timeout=15)
    app.session_state["status"] = "lost"

    app.button[1].click().run(timeout=15)

    assert app.session_state["status"] == "playing"


def test_easy_range():
    # Easy mode should use numbers from 1 to 20
    result = get_range_for_difficulty("Easy")
    assert result == (1, 20)

def test_winning_guess():
    # If the secret is 50 and guess is 50, it should be a win
    result = check_guess(50, 50)
    assert result == ("Win", "🎉 Correct!")

def test_guess_too_high():
    # If secret is 50 and guess is 60, hint should be "Too High"
    result = check_guess(60, 50)
    assert result == ("Too High", "📈 Go LOWER!")

def test_guess_too_low():
    # If secret is 50 and guess is 40, hint should be "Too Low"
    result = check_guess(40, 50)
    assert result == ("Too Low", "📉 Go HIGHER!")

def test_guess_hints_point_toward_secret():
    assert check_guess(40, 50) == ("Too Low", "📉 Go HIGHER!")
    assert check_guess(60, 50) == ("Too High", "📈 Go LOWER!")
