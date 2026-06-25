from abc import ABC, abstractmethod


class Entity(ABC):
    """Lớp cha trừu tượng cho các thực thể trong thư viện."""

    @abstractmethod
    def show_info(self):
        pass


class Book(Entity):
    """Quản lý thông tin sách với encapsulation."""

    def __init__(self, book_id: str, title: str, author: str, quantity: int):
        self.__id = book_id
        self.__title = title
        self.__author = author
        self.__quantity = quantity

    # --- Getters ---
    @property
    def id(self):
        return self.__id

    @property
    def title(self):
        return self.__title

    @property
    def author(self):
        return self.__author

    @property
    def quantity(self):
        return self.__quantity

    # --- Controlled quantity update ---
    def borrow(self):
        if self.__quantity <= 0:
            raise ValueError("Sách hiện không còn trong kho.")
        self.__quantity -= 1

    def return_book(self):
        self.__quantity += 1

    # --- Polymorphism: mỗi class hiển thị khác nhau ---
    def show_info(self):
        print(f"{self.__id:<6} | {self.__title:<20} | {self.__author:<20} | SL: {self.__quantity}")
