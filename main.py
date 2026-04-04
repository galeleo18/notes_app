import json
import os

DATA_FILE = "notes.json"

def load_notes():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_notes(notes):
    with open(DATA_FILE, "w") as f:
        json.dump(notes, f, indent=2)

def delete_note(notes):
    print("\n--- УДАЛЕНИЕ ЗАМЕТКИ ---")
    try:
        note_id = int(input("ID заметки: "))
    except ValueError:
        print("ID должен быть числом")
        return
    for i, note in enumerate(notes):
        if note["id"] == note_id:
            title = note["title"]
            del notes[i]
            save_notes(notes)
            print(f"Заметка '{title}' удалена")
            return
    print(f"Заметка с ID {note_id} не найдена")

def main():
    notes = load_notes()
    while True:
        print("\n=== ЗАМЕТКИ ===")
        print("1. Удалить заметку")
        print("2. Выход")

        choice = input("Выберите: ")

        if choice == "1":
            delete_note(notes)
        elif choice == "2":
            break

if __name__ == "__main__":
    main()