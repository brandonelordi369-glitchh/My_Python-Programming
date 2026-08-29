# Write a function print_details(**kwargs) that prints key-value pairs passed as arguments.


def display_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


display_details(name="Brandon Harris", age=25, city="Wellington")
