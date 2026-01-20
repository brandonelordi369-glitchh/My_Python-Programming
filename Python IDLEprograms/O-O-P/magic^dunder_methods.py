# good for encapsulation.
# for more info see CWH's video on this.

class Employee:
    name = "Clarke"

    def __len__(self, name):
        i = 0
        for i in name:
            i += 1
        return i

e = Employee()
print(e.name)
print(len(e.name))
