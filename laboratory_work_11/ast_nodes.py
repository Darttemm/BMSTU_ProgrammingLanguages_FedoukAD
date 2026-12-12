class Node:
    def __init__(self, **attrs):
        self.kind = type(self).__name__
        for name, value in attrs.items():
            setattr(self, name, value)

    def to_dict(self):
        def convert(value):
            if isinstance(value, Node):
                return value.to_dict()
            if isinstance(value, list):
                return [convert(item) for item in value]
            return value

        return {name: convert(value) for name, value in vars(self).items()}


class Программа(Node): pass
class Объявл(Node): pass
class Присв(Node): pass
class Если(Node): pass
class Пока(Node): pass
class Печать(Node): pass
class Возврат(Node): pass
class Блок(Node): pass
class БинОп(Node): pass
class УнОп(Node): pass
class Число(Node): pass
class Строка(Node): pass
class Имя(Node): pass
