class GrandFather:
    def __init__(self, grandfather_name, family_name):
        self.grandfather_name = grandfather_name
        self.family_name = family_name

    def grandfather_info(self):
        print("Grandfather:", self.grandfather_name)
        print("Family Name:", self.family_name)


class Father(GrandFather):
    def __init__(self, father_name, grandfather_name, family_name):
        super().__init__(grandfather_name, family_name)
        self.father_name = father_name

    def father_info(self):
        print("Father:", self.father_name)


class Child(Father):
    def __init__(self, child_name, father_name, grandfather_name, family_name):
        super().__init__(father_name, grandfather_name, family_name)
        self.child_name = child_name

    def family_tree(self):
        self.grandfather_info()
        self.father_info()
        print("Child:", self.child_name)


obj = Child("Fennie", "Rajesh", "Ramesh", "Patel")

obj.family_tree()