# One Line: Your Wi-Fi Router Finally Confesses
# Writes the entry line to /output/entry.txt when run by the harness,
# and prints it when run locally.
import os

LINE = "I didn't drop your call — I watched you pace into the one dead corner I warned you about, and I let the buffering teach the lesson."

if os.path.isdir("/output"):
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
def main() -> None:
    # The router's confession, printed for the judge and written to /output above.
    print(LINE)
    print(len(LINE), "chars")


if __name__ == "__main__":
    main()
