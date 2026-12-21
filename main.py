# Entry for "Funniest Excuse for Sleeping Through Your Alarm"
# on make.fun. Running this file emits one short excuse line:
# printed to stdout and, when the judging sandbox provides
# /input or /output, also saved as entry.txt.
import os

# The joke is half-asleep logic: the sleeper heard the alarm,
# decided it was the smoke alarm testing itself, and stayed
# in bed out of politeness. It sounds like something a real
# person would mutter while still half dreaming, and the
# believable little detail is what makes the lie funnier.
# Revised once so the excuse reads like one muttered breath.
ENTRY = (
    "I heard it, I just thought it was the smoke alarm "
    "testing itself, so I stayed in bed to give it privacy."
)


def emit() -> None:
    """Write the entry where the harness expects it, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
