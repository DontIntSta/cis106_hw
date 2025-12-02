class Employee:
	firstName = ""
	lastName = ""
	annualSalary = 0.00

	def __init__(self, fn, ln, asa):
		self.firstName = fn
		self.lastName = ln
		self.annualSalary = asa

	def getFirstName(self):
		return self.firstName

	def getLastName(self):
		return self.lastName

	def getAnnualSalary(self):
		return self.annualSalary

	def getBonus(self):
		return self.annualSalary * 0.10

class Manager(Employee):
	def __init__(self, fn, ln, asa):
		Employee.__init__(self, fn, ln, asa)

	def getBonus(self):
		return self.annualSalary * 0.20

	def getLongTermBonus(self):
		return self.annualSalary * 0.50

emp = Employee("Employee", "Test", 60000)
man = Manager("Test", "Testington", 100000)

print("{} {} has a salary of {} and a bonus of {}".format(emp.getFirstName(), emp.getLastName(), emp.getAnnualSalary(), emp.getBonus()))
print("{} {} has a salary of {} and a bonus of {} and a long-term bonus of {}".format(man.getFirstName(), man.getLastName(), man.getAnnualSalary(), man.getBonus(), man.getLongTermBonus()))