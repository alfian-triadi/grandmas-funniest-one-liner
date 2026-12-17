import os

# Revised line: "soup for one" sharpens the lonely-grandma punchline --
# Alexa mishears the call request, and even she knows the grandson
# never visits, so the soup order is only for Grandma herself.
LINE = "Honey, I told Alexa to call my grandson; she ordered soup for one — even the robot knows you don't visit."

def main():
    # Entry must be exactly one line, at most 120 characters.
    assert "\n" not in LINE and "\r" not in LINE
    assert 0 < len(LINE) <= 120, len(LINE)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
