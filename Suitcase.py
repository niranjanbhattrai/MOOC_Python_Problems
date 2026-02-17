class Item:
    def __init__(self, title: str, weight: int):
        self.__title = title
        self.__weight = weight

    @property
    def title(self):
        return self.__title

    @property
    def weight(self):
        return self.__weight

    def __str__(self):
        return f"{self.__title} ({self.__weight} kg)"


class Suitcase:
    def __init__(self, max_weight: int, item_list = None):
        self.max_weight = max_weight
        self.__weight = 0
        if item_list is None:
            self.items = []
        else:
            self.items = item_list

    @property
    def weight(self):
        return self.__weight

    def add_item(self, item: Item):
        if item.weight + self.__weight < self.max_weight:
            self.items.append(item)
            self.__weight += item.weight
        else:
            print("Can't add any more item to this suitcase")

    def __str__(self):
        if len(self.items) == 0 or len(self.items) > 1:
            return f"{len(self.items)} items ({self.__weight} kg)"
        else:
            return f"{len(self.items)} item ({self.__weight} kg)"

    def print_items(self):
        for item in self.items:
            print(f"{item.title} ({item.weight} kg)")

    def get_weight(self):
        val = 0
        if self.items is None:
            return 0
        else:
            for item in self.items:
                val += item.weight
        return val

    def heaviest_item(self):
        heavy_item = self.items[0]
        for item in self.items[1:]:
            if item.weight > heavy_item.weight:
                heavy_item = item
        return heavy_item

class CargoHold:
    def __init__(self, max_weight:int, suitcases = None):
        self.__max_weight = max_weight
        if suitcases is None:
            self.__total_weight = 0
        else:
            self.__total_weight =0
            for suitcase in suitcases:
                self.__total_weight += suitcase.get_weight()
        if suitcases is None:
            self.suitcases = []
        else:
            self.suitcases = suitcases

    def add_suitcase(self, suitcase: Suitcase):
        if suitcase.get_weight() < self.__max_weight:
            self.suitcases.append(suitcase)
            self.__total_weight += suitcase.get_weight()
        else:
            print("Cannot add the suitcase. Exceeds maximum woods.")

    def __str__(self):
        return f"{len(self.suitcases)} suitcases, space for {self.__max_weight- self.__total_weight} kg"

    def print_items(self):
        for suitcase in self.suitcases:
            suitcase.print_items()


if __name__ == "__main__":
    book = Item("ABC Book", 2)
    phone = Item("Nokia 3210", 1)
    brick = Item("Brick", 4)

    adas_suitcase = Suitcase(10)
    adas_suitcase.add_item(book)
    adas_suitcase.add_item(phone)

    peters_suitcase = Suitcase(10)
    peters_suitcase.add_item(brick)

    cargo_hold = CargoHold(1000)
    cargo_hold.add_suitcase(adas_suitcase)
    cargo_hold.add_suitcase(peters_suitcase)

    print("The suitcases in the cargo hold contain the following items:")
    cargo_hold.print_items()
