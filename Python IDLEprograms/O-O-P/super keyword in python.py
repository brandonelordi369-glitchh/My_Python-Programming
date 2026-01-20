class Parentclass:
    def parentMethod(self):
        print("This is the parent method.(1)")

class Childclass(Parentclass):

    def parentMethod(self):
        print("Harry")
        print("This is the parent method.(2)")

    def childMethod(self):
        print("This is the Child Method.")
        super().parentMethod()

    # def parentMethod(self):
    #     return super().parentMethod()


child_Object = Childclass()
child_Object.childMethod()
child_Object.parentMethod()
