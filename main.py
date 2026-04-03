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

def create_note(notes):
    print("\n--- СОЗДАНИЕ ЗАМЕТКИ ---")
    title = input("Название заметки: ")
    content = input("Содержимое заметки: ")
    priority = input("Приоритет (high/medium/low): ")

    if notes:
        new_id = max(n["id"] for n in notes) + 1
    else:
        new_id = 1

    note = {
        "id": new_id,
        "title": title,
        "content": content,
        "priority": priority
    }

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

def edit_content(notes):
    print("\n--- ИЗМЕНЕНИЕ СОДЕРЖИМОГО ---")
    try:
        note_id = int(input("ID заметки: "))
    except ValueError:
        print("ID должен быть числом")
        return

    for note in notes:
        if note["id"] == note_id:
            new_content = input("Новое содержимое: ")
            note["content"] = new_content
            save_notes(notes)
            print("Содержимое изменено")
            return

    print(f"Заметка с ID {note_id} не найдена")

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

def list_notes(notes):
    print("\n--- ВСЕ ЗАМЕТКИ ---")
    if not notes:
        print("Нет заметок")
        return

    for note in notes:
        print(f"{note['id']}. {note['title']} [{note['priority']}]")
        print(f"   {note['content']}")
        print("-" * 30)

def main():
    notes = load_notes()

    while True:
        print("\n" + "=" * 40)
        print("        ЗАМЕТКИ")
        print("=" * 40)
        print("1. Создать заметку")
        print("2. Изменить название")
        print("3. Изменить содержимое")
        print("4. Удалить заметку")
        print("5. Показать все заметки")
        print("6. Выход")
        print("-" * 40)

        choice = input("Выберите действие: ")

        if choice == "1":
            create_note(notes)
        elif choice == "2":
            rename_note(notes)
        elif choice == "3":
            edit_content(notes)
        elif choice == "4":
            delete_note(notes)
        elif choice == "5":
            list_notes(notes)
        elif choice == "6":
            print("До свидания!")
            break
        else:
            print("Неверный выбор, попробуйте снова")

if __name__ == "__main__":
    main()