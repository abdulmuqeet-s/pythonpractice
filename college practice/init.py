class Employee:
    def __init__(self,emp_name,id,company):
        self.emp_name=emp_name
        self.id=id
        self.company=company

    def display(self):
        print(self.emp_name)
        print(self.id)
        print(self.company)

e1=Employee("muqeet",23,"mrf")
e1.display()
e2=Employee("sohith",22,"mnr")
e2.display()
        