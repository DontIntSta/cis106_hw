class Car:
	make = ""
	model = ""
	stickerPrice = 0.00

	def __init__(self, mk, md, sp):
		self.make = mk
		self.model = md
		self.stickerPrice = float(sp)

	def getMake(self):
		return self.make

	def getModel(self):
		return self.model

	def getStickerPrice(self):
		return self.stickerPrice

	def getDiscountPrice(self):
		return self.getStickerPrice() * 0.90

class Sport(Car):
	optionWheels = False
	optionEngine = False
	optionInterior = False

	def __init__(self, mk, md, sp):
		Car.__init__(self, mk, md, sp)

	def setWheels(self, va):
		self.optionWheels = bool(va)

	def setEngine(self, va):
		self.optionEngine = bool(va)

	def setInterior(self, va):
		self.optionInterior = bool(va)

	def getStickerPrice(self):
		rt = self.stickerPrice

		if self.optionWheels:
			rt = rt + 1000

		if self.optionEngine:
			rt = rt + 3000

		if self.optionInterior:
			rt = rt + 2000

		return rt

car = Car("Honda", "Fiata", 30000)
spo = Sport("Mazda", "Miata", 60000)

spo.setWheels(True)
spo.setEngine(True)
spo.setInterior(True)

print("A {} {} with a sticker price of {} has a discount price of {}".format(car.getMake(), car.getModel(), car.getStickerPrice(), car.getDiscountPrice()))
print("A {} {} with a sticker price of {} has a discount price of {}".format(spo.getMake(), spo.getModel(), spo.getStickerPrice(), spo.getDiscountPrice()))
