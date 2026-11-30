from gitflow_demo import greet


def test_greet_returns_personalized_message() -> None:
    assert greet("Mounish") == "Hello there, Mounish!"


def test_greet_trims_surrounding_whitespace() -> None:
    assert greet("  Mounish  ") == "Hello there, Mounish!"
