from book import Book
from student import Student
from library import Library


def get_int(prompt: str, min_val: int = 0) -> int:
    """Nhập số nguyên với kiểm tra ngoại lệ."""
    while True:
        try:
            value = int(input(prompt))
            if value < min_val:
                print(f"✘ Giá trị phải >= {min_val}. Vui lòng nhập lại.")
                continue
            return value
        except ValueError:
            print("✘ Dữ liệu không hợp lệ. Vui lòng nhập số nguyên.")


def print_menu():
    print("\n" + "=" * 45)
    print("       LIBRARY MANAGEMENT SYSTEM")
    print("=" * 45)
    print("  1.  Add Book")
    print("  2.  View Books")
    print("  3.  Search Book")
    print("  4.  Delete Book")
    print("  5.  Add Student")
    print("  6.  View Students")
    print("  7.  Search Student")
    print("  8.  Delete Student")
    print("  9.  Borrow Book")
    print("  10. Return Book")
    print("  0.  Exit")
    print("=" * 45)


def handle_add_book(lib: Library):
    print("\n── Thêm Sách ──")
    book_id = input("Mã sách: ").strip()
    title   = input("Tên sách: ").strip()
    author  = input("Tác giả: ").strip()
    quantity = get_int("Số lượng: ", min_val=0)
    try:
        lib.add_book(Book(book_id, title, author, quantity))
    except ValueError as e:
        print(f"✘ {e}")


def handle_search_book(lib: Library):
    print("\n── Tìm Sách ──")
    book_id = input("Nhập mã sách: ").strip()
    lib.search_book(book_id)


def handle_delete_book(lib: Library):
    print("\n── Xóa Sách ──")
    book_id = input("Nhập mã sách cần xóa: ").strip()
    lib.delete_book(book_id)


def handle_add_student(lib: Library):
    print("\n── Thêm Sinh Viên ──")
    student_id = input("Mã sinh viên: ").strip()
    name       = input("Họ tên: ").strip()
    class_name = input("Lớp: ").strip()
    try:
        lib.add_student(Student(student_id, name, class_name))
    except ValueError as e:
        print(f"✘ {e}")


def handle_search_student(lib: Library):
    print("\n── Tìm Sinh Viên ──")
    student_id = input("Nhập mã sinh viên: ").strip()
    lib.search_student(student_id)


def handle_delete_student(lib: Library):
    print("\n── Xóa Sinh Viên ──")
    student_id = input("Nhập mã sinh viên cần xóa: ").strip()
    lib.delete_student(student_id)


def handle_borrow(lib: Library):
    print("\n── Mượn Sách ──")
    student_id = input("Mã sinh viên: ").strip()
    book_id    = input("Mã sách muốn mượn: ").strip()
    lib.borrow_book(student_id, book_id)


def handle_return(lib: Library):
    print("\n── Trả Sách ──")
    student_id = input("Mã sinh viên: ").strip()
    book_id    = input("Mã sách muốn trả: ").strip()
    lib.return_book(student_id, book_id)


ACTIONS = {
    "1":  handle_add_book,
    "2":  lambda lib: lib.view_books(),
    "3":  handle_search_book,
    "4":  handle_delete_book,
    "5":  handle_add_student,
    "6":  lambda lib: lib.view_students(),
    "7":  handle_search_student,
    "8":  handle_delete_student,
    "9":  handle_borrow,
    "10": handle_return,
}


def main():
    lib = Library()

    # Dữ liệu mẫu
    lib.add_book(Book("B01", "Python Basic", "Nguyễn Văn A", 10))
    lib.add_book(Book("B02", "OOP Python",   "Trần Văn B",   5))
    lib.add_student(Student("SV01", "Lê Thị C", "CNTT01"))

    while True:
        print_menu()
        choice = input("Chọn chức năng: ").strip()

        if choice == "0":
            print("👋 Thoát chương trình. Tạm biệt!")
            break

        action = ACTIONS.get(choice)
        if action:
            action(lib)
        else:
            print("✘ Lựa chọn không hợp lệ. Vui lòng chọn từ 0–10.")


if __name__ == "__main__":
    main()
