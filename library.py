from book import Book
from student import Student


class Library:
    """Quản lý toàn bộ sách và sinh viên trong thư viện."""

    def __init__(self):
        self.__books: dict[str, Book] = {}
        self.__students: dict[str, Student] = {}

    # ─────────────────────────────────────────
    # BOOK MANAGEMENT
    # ─────────────────────────────────────────

    def add_book(self, book: Book):
        if book.id in self.__books:
            raise ValueError(f"Mã sách '{book.id}' đã tồn tại.")
        self.__books[book.id] = book
        print(f"✔ Đã thêm sách '{book.title}' thành công.")

    def view_books(self):
        if not self.__books:
            print("Danh sách sách trống.")
            return
        print(f"\n{'─'*65}")
        print(f"{'Mã':<6} | {'Tên sách':<20} | {'Tác giả':<20} | SL")
        print(f"{'─'*65}")
        for book in self.__books.values():
            book.show_info()
        print(f"{'─'*65}\n")

    def search_book(self, book_id: str) -> Book | None:
        book = self.__books.get(book_id)
        if book:
            print("✔ Đã tìm thấy sách:")
            book.show_info()
        else:
            print(f"✘ Không tìm thấy sách có mã '{book_id}'.")
        return book

    def delete_book(self, book_id: str):
        if book_id not in self.__books:
            print(f"✘ Không tìm thấy sách có mã '{book_id}'.")
            return
        title = self.__books[book_id].title
        del self.__books[book_id]
        print(f"✔ Đã xóa sách '{title}' (mã: {book_id}).")

    # ─────────────────────────────────────────
    # STUDENT MANAGEMENT
    # ─────────────────────────────────────────

    def add_student(self, student: Student):
        if student.id in self.__students:
            raise ValueError(f"Mã sinh viên '{student.id}' đã tồn tại.")
        self.__students[student.id] = student
        print(f"✔ Đã thêm sinh viên '{student.name}' thành công.")

    def view_students(self):
        if not self.__students:
            print("Danh sách sinh viên trống.")
            return
        print(f"\n{'─'*70}")
        print(f"{'Mã SV':<8} | {'Họ tên':<20} | {'Lớp':<10} | Đang mượn")
        print(f"{'─'*70}")
        for student in self.__students.values():
            student.show_info()
        print(f"{'─'*70}\n")

    def search_student(self, student_id: str) -> Student | None:
        student = self.__students.get(student_id)
        if student:
            print("✔ Đã tìm thấy sinh viên:")
            student.show_info()
        else:
            print(f"✘ Không tìm thấy sinh viên có mã '{student_id}'.")
        return student

    def delete_student(self, student_id: str):
        if student_id not in self.__students:
            print(f"✘ Không tìm thấy sinh viên có mã '{student_id}'.")
            return
        name = self.__students[student_id].name
        del self.__students[student_id]
        print(f"✔ Đã xóa sinh viên '{name}' (mã: {student_id}).")

    # ─────────────────────────────────────────
    # BORROW / RETURN
    # ─────────────────────────────────────────

    def borrow_book(self, student_id: str, book_id: str):
        student = self.__students.get(student_id)
        if not student:
            print(f"✘ Không tìm thấy sinh viên có mã '{student_id}'.")
            return

        book = self.__books.get(book_id)
        if not book:
            print(f"✘ Không tìm thấy sách có mã '{book_id}'.")
            return

        try:
            book.borrow()
            student.borrow(book_id)
            print(f"✔ Sinh viên '{student.name}' đã mượn sách '{book.title}'. Còn lại: {book.quantity}.")
        except ValueError as e:
            print(f"✘ {e}")

    def return_book(self, student_id: str, book_id: str):
        student = self.__students.get(student_id)
        if not student:
            print(f"✘ Không tìm thấy sinh viên có mã '{student_id}'.")
            return

        book = self.__books.get(book_id)
        if not book:
            print(f"✘ Không tìm thấy sách có mã '{book_id}'.")
            return

        try:
            student.return_book(book_id)
            book.return_book()
            print(f"✔ Sinh viên '{student.name}' đã trả sách '{book.title}'. Tổng còn: {book.quantity}.")
        except ValueError as e:
            print(f"✘ {e}")
