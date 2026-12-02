# Classes 
class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.City, self.Street, self.BuildingNumber = city, street, building_number

    def GetFullAddress(self):
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


class Shipment:
    def __init__(self, code, desc, weight, fee, dest):
        self.__tracking_code = code
        self.__description = desc if desc else "General"
        self.__weight = weight if weight > 0 else 1.0
        self.__delivery_fee = fee if fee > 0 else 0.0
        self.Destination = dest

    def get_tracking_code(self): return self.__tracking_code
    def get_description(self): return self.__description
    def set_description(self, d):
        if d: self.__description = d

    def get_weight(self): return self.__weight
    def set_weight(self, w):
        if w > 0: self.__weight = w

    def get_delivery_fee(self): return self.__delivery_fee
    def __set_delivery_fee(self, f):
        if f > 0: self.__delivery_fee = f

    def get_estimated_cost(self):
        return self.__delivery_fee + (self.__weight * 5)

    def UpdateDeliveryFee(self, newFee):
        self.__set_delivery_fee(newFee)

    def PrintShipment(self):
        print(self.__tracking_code, self.__description, self.__weight, self.__delivery_fee, self.get_estimated_cost(), self.Destination.GetFullAddress())


class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10

    def indexer(self, idx, s=None):
        if 0 <= idx < 10:
            if s is None: return self.__shipments[idx]
            self.__shipments[idx] = s
        return None

    def AddShipment(self, s):
        for i in range(10):
            if self.__shipments[i] is None:
                self.__shipments[i] = s
                return True
        return False


# main
def main():
    center = DeliveryCenter()

    for i in range(3):
        addr = DeliveryAddress(input("City: "), input("Street: "), int(input("Building: ")))
        s = Shipment(input("Code: "), input("Desc: "), float(input("Weight: ")), float(input("Fee: ")), addr)
        center.AddShipment(s)

    for i in range(3):
        if center.indexer(i): center.indexer(i).PrintShipment()

    search = input("Search code: ")
    found = False
    for i in range(10):
        s = center.indexer(i)
        if s and s.get_tracking_code() == search:
            s.PrintShipment()
            found = True
            break
    if not found: print("Shipment not found.")

    a1 = DeliveryAddress("Cairo", "Tahrir", 10)
    a2 = DeliveryAddress(a1.City, a1.Street, a1.BuildingNumber)
    a2.City = "Giza"
    print(a1.GetFullAddress(), "|", a2.GetFullAddress())


main()