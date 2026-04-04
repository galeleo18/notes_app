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

def create_note(notes):
    print("\n--- СОЗДАНИЕ ЗАМЕТКИ ---")
    title = input("Название: ")
    content = input("Текст: ")
    priority = input("Приоритет (high/medium/low): ")
    if notes:
        new_id = max(n["id"] for n in notes) + 1
    else:
        new_id = 1
    note = {"id": new_id, "title": title, "content": content, "priority": priority}
    notes.append(note)
    save_notes(notes)
    print(f"Заметка '{title}' создана с ID {new_id}")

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

def main():
    notes = load_notes()
    while True:
        print("\n=== ЗАМЕТКИ ===")
        print("1. Создать заметку")
        print("1. Изменить название")
        print("2. Выход")

        choice = input("Выберите: ")

        if choice == "1":
            create_note(notes)
            rename_note(notes)
        elif choice == "2":
            break


if __name__ == "__main__":
    main()