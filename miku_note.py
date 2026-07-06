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
        json.dump(notes, f, ensure_ascii=False, indent=2)

def add_note():
    title = input("Tiêu đề ghi chú: ")
    content = input("Nội dung ghi chú: ")
    notes = load_notes()
    notes.append({"title": title, "content": content})
    save_notes(notes)
    print("💙 Miku đã lưu ghi chú của bạn!")

def list_notes():
    notes = load_notes()
    if not notes:
        print("Chưa có ghi chú nào.")
        return
    for i, note in enumerate(notes, 1):
        print(f"{i}. {note['title']}")

def view_note():
    notes = load_notes()
    list_notes()
    idx = int(input("Chọn số ghi chú để xem: ")) - 1
    if 0 <= idx < len(notes):
        print(f"--- {notes[idx]['title']} ---")
        print(notes[idx]['content'])
    else:
        print("Không tìm thấy ghi chú.")

def delete_note():
    notes = load_notes()
    list_notes()
    idx = int(input("Chọn số ghi chú để xóa: ")) - 1
    if 0 <= idx < len(notes):
        removed = notes.pop(idx)
        save_notes(notes)
        print(f"❌ Đã xóa ghi chú: {removed['title']}")
    else:
        print("Không tìm thấy ghi chú.")

def main():
    while True:
        print("\n🎀 Miku Note 🎀")
        print("1. Thêm ghi chú")
        print("2. Liệt kê ghi chú")
        print("3. Xem ghi chú")
        print("4. Xóa ghi chú")
        print("5. Thoát")
        choice = input("Chọn: ")
        if choice == "1":
            add_note()
        elif choice == "2":
            list_notes()
        elif choice == "3":
            view_note()
        elif choice == "4":
            delete_note()
        elif choice == "5":
            print("Tạm biệt, hẹn gặp lại 💙")
            break
        else:
            print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()
