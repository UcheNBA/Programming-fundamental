class Phone:
    def _init_(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

phone1 = Phone("Iphone", "XR", 180000)
phone2 = Phone("Samsung", "Galaxy", 250000)
phone3 = Phone("Tecno", "Camon", 200000)

print(phone1.brand)
print(phone2.model)
print(phone3.price)