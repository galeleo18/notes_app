import json
import os

DATA_FILE = "notes.json"

def load_notes():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_notes(notes):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(notes, f, indent=2, ensure_ascii=False)

def rename_note(notes):
    print("\n--- ИЗМЕНЕНИЕ НАЗВАНИЯ ---")
    try:
        note_id = int(input("ID заметки: "))
    except ValueError:
        print("ID должен быть числом")
        return

    for note in notes:
        if note["id"] == note_id:
            new_title = input("Новое название: ")
            note["title"] = new_title
            save_notes(notes)
            print(f"Название изменено на '{new_title}'")
            return

    print(f"Заметка с ID {note_id} не найдена")

def show_notes(notes):
    if not notes:
        print("Нет заметок")
        return
    for note in notes:
        print(f"{note['id']}. {note['title']} [{note['priority']}] - {note['content']}")

def main():
    notes = load_notes()
    while True:
        print("\n=== ЗАМЕТКИ ===")
        print("1. Изменить название")
        print("2. Показать все")
        print("3. Выход")

        choice = input("Выберите: ")

        if choice == "1":
            rename_note(notes)
        elif choice == "2":
            show_notes(notes)
        elif choice == "3":
            break


if __name__ == "__main__":
    main()