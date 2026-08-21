def repeat(n):
    def decorator(func):
        def wrapper(a):
            for i in range(n):
                func(a)
        return wrapper
    return decorator


@repeat(9)
def say_hello(name):
    print(f"Hello! {name}")


say_hello("Vaikartana")
