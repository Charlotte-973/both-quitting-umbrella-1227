import os

# Revised: v1 was generic and apologetic. The excuse now blames the owner
# shamelessly with specific details (bus-stop gust, sail angle, puddles,
# 9am meeting) and lands on "we were both quitting" as the punchline.
SENTENCE = (
    "Look, after a hundred drizzles you pointed me into a bus-stop gust "
    "like a sail and sprinted through puddles for a 9am meeting, so I "
    "assumed we were both quitting."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
