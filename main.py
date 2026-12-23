"""A tiny 3 PM note from an empty mug."""

SCENE = {
    "hour": "3 PM",
    "object": "empty mug",
    "mood": "quietly hopeful",
    "wish": "one last warm refill before the afternoon slips away",
}


def compose() -> str:
    line = (
        f"At {SCENE['hour']}, my {SCENE['object']} sits {SCENE['mood']}, "
        f"dreaming of {SCENE['wish']}."
    )
    assert "\n" not in line
    assert len(line) <= 160
    return line


if __name__ == "__main__":
    print(compose())
