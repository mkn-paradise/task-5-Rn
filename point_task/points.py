from functools import lru_cache
import point_task.coord_ds as cds

@lru_cache(maxsize=None)
def make_point_class(n, name=None) -> type[tuple]:

    names = [f"x{i}" for i in range(n)]

    def __init__(self, *args):
        '''Метод __init__ порождаемого класса: принимает позиционные аргументы'''
        if len(args) != n:
            raise TypeError(f"expected {n} coordinates!")

        for attr, value in zip(names, args):
            setattr(self, attr, value)

    def to_tuple(self):
        '''Метод возвращает кортеж координат экземпляра класса'''
        return tuple(getattr(self, name) for name in names)


    def __repr__(self):
        '''Дополнительно реализован иметод __rept__ для красивого вывода в терминал'''
        return f"{to_tuple(self)}"


    def __iter__(self):
        '''Дополнительно реализован иметод __iter__ для передачи координат x0, x1, ..., xn-1'''
        for name in names:
            yield getattr(self, name)

    '''Построение словаря атрибутов класса'''
    cls_attrs = dict(
        __init__ = __init__,
        __repr__ = __repr__,
        __iter__ = __iter__,
        to_tuple = to_tuple,
        **{attr: cds.CoordDescriptor() for attr in names}
    )

    '''новый класс'''
    return type(name or f"Point{n}", (object,), cls_attrs)




