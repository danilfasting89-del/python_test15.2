class Student:
    """Клас для представлення студента."""

    def __init__(self, gender: str, age: int, first_name: str, last_name: str, record_book: str):
        self.gender = gender
        self.age = age
        self.first_name = first_name
        self.last_name = last_name
        self.record_book = record_book  # номер залікової книжки

    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name}"

    def __eq__(self, other) -> bool:
        """Порівняння студентів за рядковим представленням."""
        if isinstance(other, Student):
            return str(self) == str(other)
        return False

    def __hash__(self) -> int:
        """Хеш для використання в множинах (set)."""
        return hash(str(self))