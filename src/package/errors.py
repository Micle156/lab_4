class PackageError(Exception):
    """базовое исключение пакета"""


class EmptyStructureError(PackageError):
    """операция над пустой структурой"""


class InvalidTypeError(PackageError):
    """неверный тип"""


class InvalidValueError(PackageError):
    """недопустимое значение"""