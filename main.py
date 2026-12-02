from point_task.points import make_point_class


def main():
    P3 = make_point_class(3)
    p = P3(1, 2.5, 3)
    print(p)                    
    print(p.x0, p.x1, p.x2)     

    print(p.to_tuple())        
    print(list(p))              
    print(sum(p))               
    x, y, z = p                 
    print(x, y, z)

    Vec2 = make_point_class(2, "Vec2")
    v = Vec2(10, 20)
    print(v)                    # Vec2(10, 20)
    print(type(v).__name__) 

    try:
        P3(1, 2, "a")
    except TypeError as e:
        print("Ошибка:", e)   

    try:
        P3(1, 2)
    except TypeError as e:
        print("Ошибка:", e) 

if __name__ == "__main__":
    main()
