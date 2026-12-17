import os

LINE = "Honey, I told Alexa to call my grandson and she ordered soup — even the robot knows you don't visit."

def main():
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
