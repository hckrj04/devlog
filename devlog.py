# My first devlog.

import json
import sys
from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).with_name("devlog.json")


def load_notes():
    if not LOG_FILE.exists():
        return []
    try:
        with LOG_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            print("devlog.json har oväntat format. Kontrollera filen manuellt.")
            sys.exit(1)
        return data
    except OSError:
        print("Kunde inte läsa devlog.json.")
        sys.exit(1)
    except json.JSONDecodeError:
        print("devlog.json verkar trasig. Kontrollera filen manuellt.")
        sys.exit(1)


def save_notes(notes):
    try:
        with LOG_FILE.open("w", encoding="utf-8") as f:
            json.dump(notes, f, ensure_ascii=False, indent=2)
            f.write("\n")
    except OSError:
        print("Kunde inte spara till devlog.json.")
        sys.exit(1)


def show_note(note):
    time = note.get("time", "?")
    text = note.get("text", "")
    print(f"[{time}] {text}")


def cmd_add(args):
    text = " ".join(args).strip()
    if not text:
        print('Saknar anteckninstext. Använd: python devlog.py add "din text"')
        return

    notes = load_notes()
    note = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "text": text,
    }
    notes.append(note)
    save_notes(notes)
    print("Sparad.")
    show_note(note)


def cmd_list(_args):
    notes = load_notes()
    if not notes:
        print("inga anteckningar ännu.")
        return

    # Visa senast först
    for note in reversed(notes):
        show_note(note)


def cmd_search(args):
    query = " ".join(args).strip()
    if not query:
        print('Saknar sökord. Använd python devlog.py search "ord"')
        return

    notes = load_notes()
    matches = [n for n in notes if query.lower() in n.get("text", "").lower()]

    if not matches:
        print(f'Inga anteckningar matchade "{query}".')
        return

    # Visa senaste först även i sökresultat
    for note in reversed(matches):
        show_note(note)


def print_help():
    print("Devlog - enkel anteckningslogg")
    print()
    print("Kommandon:")
    print(' python devlog.py add "din anteckning"    Spara nu anteckning')
    print(" python devlog.py list                    Visa alla anteckningar")
    print(' python devlog.py search "din anteckning" Sök efter anteckning')


def main():
    args = sys.argv[1:]

    if not args:
        print_help()
        return

    command = args[0].lower()
    rest = args[1:]

    if command == "add":
        cmd_add(rest)
    elif command == "list":
        cmd_list(rest)
    elif command == "search":
        cmd_search(rest)
    else:
        print(f"Okänt kommando: {command}")
        print("Tillgängliga kommandon: add, list, search")
        print()
        print_help()


if __name__ == "__main__":
    main()
