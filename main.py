import os

SENTENCE = "Sunday Hangover Chili: when the kitchen smells like stale lime and regret, stir in three crushed tortilla chips at the simmer so they melt into the gravy and hide the canned beans."

def main():
    output_dirs = ["/output", "."]
    for d in output_dirs:
        try:
            os.makedirs(d, exist_ok=True)
            path = os.path.join(d, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(SENTENCE)
            print(f"Successfully wrote entry to {path}")
            return
        except (PermissionError, OSError):
            continue

if __name__ == "__main__":
    main()
