# Create a class Employee with a private attribute _salary.
#     - Use @property to define a getter for salary.
#     - Use @salary.setter to prevent setting negative values (print a warning instead).
#     - Create an object and test by setting positive and negative salaries.

class Employee:
    def __init__(self, salary):
        self._salary = 0
        self.salary = salary

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, new_salary):
        if new_salary < 0:
            print("You better not give the Salary!")
        else:
            self._salary = new_salary


e1 = Employee(-300)
# print(e1.salary)

# e1.salary = -1
# print(e1.salary)
