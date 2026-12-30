import os

text = "In my defence, I saw you waving, but I was four minutes behind my timetable, a passenger was asleep on my stop bell, and I chose to read your wave as applause for the express."

def write_file():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        if not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w") as f:
            f.write(text)

        # Validation
        assert 1 <= len(text) <= 280
        assert '\n' not in text
        assert text == text.strip()
        assert text.endswith('.')
        assert text.count('.') == 1

    except Exception:
        # Fallback to ./output
        fallback_dir = "./output"
        os.makedirs(fallback_dir, exist_ok=True)
        path = os.path.join(fallback_dir, "entry.txt")
        with open(path, "w") as f:
            f.write(text)

        # Validation
        assert 1 <= len(text) <= 280
        assert '\n' not in text
        assert text == text.strip()
        assert text.endswith('.')
        assert text.count('.') == 1

if __name__ == "__main__":
    write_file()
