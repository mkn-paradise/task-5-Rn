class CoordDescriptor:
    '''значение -- число (int или float)'''

    def __set_name__(self, owner, name):
        '''Метод инициализирует имя атрибута хранения именем управляемого атрибута'''
        self.storage_name = name

    def __set__(self, instance, value):
        '''Метод добавляет в словарь управляемого экземпляра instance запись имя-значение, либо падает с ошибкой TypeError'''
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            instance.__dict__[self.storage_name] = value
        else:
            msg = f"{self.storage_name} must be int or float!"
            raise TypeError(msg)

# метод __get__ можно не реализовывавть, так как имя атрибута хранения совпадает с именем управляемого атрибута (координаты точки) 
# (привет __set_name__)

    # def __get__(self, instance, owner):   # instance -- управляемый экземпляр, owner -- управляемый класс
    #     if instance is None:
    #         return self
    #     else:
    #         return instance.__dict__[self.point_name]