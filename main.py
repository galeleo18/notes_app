# main.py - ВЕТКА feature/edit-content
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


def edit_note(notes):
    print("\n--- ИЗМЕНЕНИЕ СОДЕРЖИМОГО ---")
    try:
        note_id = int(input("ID заметки: "))
    except ValueError:
        print("❌ ID должен быть числом")
        return
    for note in notes:
        if note["id"] == note_id:
            new_content = input("Новый текст: ")
            note["content"] = new_content
            save_notes(notes)
            print("✅ Содержимое изменено")
            return
    print(f"❌ Заметка с ID {note_id} не найдена")


def main():
    notes = load_notes()
    while True:
        print("\n=== ЗАМЕТКИ ===")
        print("1. Изменить содержимое")
        print("2. Выход")

        choice = input("Выберите: ")

        if choice == "1":
            edit_note(notes)
        elif choice == "2":
            break


if __name__ == "__main__":
    main()