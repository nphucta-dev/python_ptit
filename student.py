from book import Entity


class Person(Entity):
    """Lớp cha đại diện cho người dùng."""

    def __init__(self, person_id: str, name: str):
        self._id = person_id
        self._name = name

    @property
    def id(self):
        return self._id

    @property
    def name(self):
        return self._name

    def show_info(self):
        print(f"ID: {self._id} | Tên: {self._name}")


class Student(Person):
    """Sinh viên kế thừa từ Person – Inheritance."""

    def __init__(self, student_id: str, name: str, class_name: str):
        super().__init__(student_id, name)
        self.__class_name = class_name
        self.__borrowed_books: list[str] = []   # Lưu mã sách đang mượn

    @property
    def class_name(self):
        return self.__class_name

    @property
    def borrowed_books(self):
        return list(self.__borrowed_books)

    def borrow(self, book_id: str):
        self.__borrowed_books.append(book_id)

    def return_book(self, book_id: str):
        if book_id in self.__borrowed_books:
            self.__borrowed_books.remove(book_id)
        else:
            raise ValueError(f"Sinh viên chưa mượn sách có mã '{book_id}'.")

    # Polymorphism: override show_info()
    def show_info(self):
        borrowed = ", ".join(self.__borrowed_books) if self.__borrowed_books else "Không có"
        print(f"{self._id:<8} | {self._name:<20} | Lớp: {self.__class_name:<10} | Đang mượn: {borrowed}")
