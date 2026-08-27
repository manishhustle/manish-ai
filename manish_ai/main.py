from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
MEMORY_FILE = ROOT / "memory" / "MEMORY.md"

def load_memory():
    if MEMORY_FILE.exists():
        return MEMORY_FILE.read_text(encoding="utf-8")
    return ""

def main():
    print("================================")
    print("          MANISH AI")
    print("================================")
    print("Terminal mode: ONLINE")
    print("English + Kinyarwanda")
    print("Type 'exit' to quit.")
    print()

    while True:
        try:
            message = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nManish AI: Goodbye.")
            break

        if not message:
            continue

        if message.lower() in {"exit", "quit"}:
            print("Manish AI: Goodbye.")
            break

        print("Manish AI: Claude Code integration is the next execution layer.")
        print()

if __name__ == "__main__":
    main()
