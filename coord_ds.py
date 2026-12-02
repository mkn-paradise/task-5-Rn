class CoordDescriptor:
    '''значение -- число (int или float)'''

# set_name сохраняет имя атрибута хранения
    # def __init__(self, point_name):
    #     self.point_name = point_name

    def __set__(self, instance, value):
        if isinstance(type(value), int) or isinstance(type(value), float):
            instance.__dict__[self.storage_name] = value
        else:
            msg = f"{self.storage_name} must be int or float!"
            raise TypeError(msg)

    def __set_name__(self, owner, name):
        self.storage_name = name

    def print_hy():
        print("hy!")

# метод __get__ можно не реализовывавть  

    # def __get__(self, instance, owner):   # instance -- управляемый экземпляр, owner -- управляемый класс
    #     if instance is None:
    #         return self
    #     else:
    #         return instance.__dict__[self.point_name]