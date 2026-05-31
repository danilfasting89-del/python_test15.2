class GroupIsFullError(Exception):
    """Виняток, що виникає при спробі додати студента в переповнену групу (більше 10)."""

    def __init__(self, message="Група вже містить максимальну кількість студентів (10)."):
        self.message = message
        super().__init__(self.message)