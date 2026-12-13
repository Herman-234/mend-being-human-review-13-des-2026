"""One-line review of being human.

The whole entry is a single sentence written like a game review:
praise for the visuals, a complaint about the missing tutorial,
the grind of adult bills, a body that complains back, and still
a four-star verdict because the player would play again.
"""

REVIEW = "Beautiful graphics, no tutorial: 18 years unlocking rent, final boss is my lower back, yet I'd respawn — ★★★★☆"

# The beats packed into the one line, in order.
BEATS = [
    ("Beautiful graphics", "the world really does look great"),
    ("no tutorial", "nobody explains how any of this works"),
    ("18 years unlocking rent", "adulthood is just paying to stay"),
    ("final boss is my lower back", "the hardest fight is your own body"),
    ("yet I'd respawn", "and still, given the choice, play again"),
]

STARS = "★★★★☆"
MAX_STARS = 5


def star_count(stars=STARS):
    """Count the filled stars in the rating."""
    return stars.count("★")


def verdict(stars=STARS):
    """Turn the star rating into a short spoken verdict."""
    score = star_count(stars)
    if score >= MAX_STARS:
        return "Perfect. Would live again, no notes."
    if score == 4:
        return "Flawed, painful, and still worth another run."
    if score == 3:
        return "Mixed feelings. Patch notes required."
    return "Hard to recommend in its current state."


def explain(beats=BEATS):
    """Yield one plain-language note for each beat in the review."""
    for phrase, meaning in beats:
        yield f"- {phrase}: {meaning}"


def check_review(review=REVIEW):
    """Sanity-check the entry before it is printed.

    The review must stay on one line, carry its star rating,
    and end on the respawn punchline that earns the fourth star.
    """
    assert "\n" not in review, "the review must be a single line"
    assert STARS in review, "the review must include its star rating"
    assert "respawn" in review, "the review must end on the respawn beat"
    assert star_count() == 4, "four stars: great game, rough body"
    return True


def main():
    """Print the review, its verdict, and the beat-by-beat notes."""
    check_review()
    print(REVIEW)
    print()
    print(f"Rating: {star_count()}/{MAX_STARS} — {verdict()}")
    print()
    print("Why it lands:")
    for note in explain():
        print(note)


if __name__ == "__main__":
    main()
