# project: ניהול מלאי ביתי והכנת מנות
# file: main.py
# author: Shilo Elkeslacy


def check_closed_packs(number):
    try:
        a = float(number)
        b = int(a)
        if (type(number) == bool
                or a != b
                or b < 0):
            raise ValueError
        return True

    except (ValueError, TypeError, OverflowError):
        print(f"closed packs must be a non-negative integer {number} {type(number)}")
        return False
    except Exception as e:
        print(f"{type(e)}: {e}")


class Item:
    def __init__(self, name, closed_packs, has_open_pack, alert_threshold=0):
        self.name = name
        if check_closed_packs(closed_packs):
            self.closed_packs=closed_packs
        else:
            print("wrong closed packs units")
            return
        self.has_open_pack= has_open_pack
        self.alert_threshold= alert_threshold


    def open_pack(self):
        if self.closed_packs<1:
            print(f"error, there are no closed packs to open. do you want to add {self.name} to the list?")
            return
        self.closed_packs= self.closed_packs - 1
        print(f"You opened a pack of {self.name}. There are {self.closed_packs} closed packs remaining")
        if self.has_open_pack:
            print(f"Note: You already have an open pack of {self.name}")
        if self.is_at_or_below_alert_threshold():
            self.suggest_adding_to_shopping_list()
        self.has_open_pack=True

    def finish_open_pack(self):
        if not self.has_open_pack:
            print(f"error, there is no open pack of {self.name}")
            return
        self.has_open_pack = False
        print(f"You finished the open pack of {self.name}")
        if self.is_at_or_below_alert_threshold():
            self.suggest_adding_to_shopping_list()
        if self.closed_packs>0:
            print("Would you like to open a new one?")

    def use_intact_packaging(self):
        if self.closed_packs<1:
            print(f"error, there is no closed pack of {self.name}")
            return
        self.closed_packs=self.closed_packs-1
        print(f"You used 1 pack of {self.name}. There are {self.closed_packs} closed packs remaining")
        if self.is_at_or_below_alert_threshold():
            self.suggest_adding_to_shopping_list()

    def is_at_or_below_alert_threshold(self):
        if self.closed_packs <= self.alert_threshold:
            return True
        return False

    def suggest_adding_to_shopping_list(self):
        if self.closed_packs==1:
            pack="pack"
        else:
            pack="packs"
        print(f"You have {self.closed_packs} closed {pack} of {self.name} remaining. Your alert threshold is {self.alert_threshold}. Would you like to add {self.name} to your shopping list?")

    def print(self):
        print(f"item: {self.name}, has: {self.closed_packs} closed packs")
        if self.has_open_pack:
            print("there is open pack")
        else:
            print("there is no open pack")

def main():
    print(f'Home inventory project is running')
    item1=Item("שמן",2,True)
    item1.open_pack()
    item1.finish_open_pack()
    item1.finish_open_pack()
    item1.open_pack()
    item1.open_pack()
    item1.use_intact_packaging()
    print("=============")
    item2=Item("סוכר",2,False,4)
    item2.use_intact_packaging()
    item2.open_pack()
    item2.finish_open_pack()
    item2.open_pack()
    item2.finish_open_pack()
    item2.open_pack()
    print("=====item3========")
    item3=Item( "קמח",1,False)
    item3.open_pack()
    print("======item4=======")
    item4=Item( "קמח מלא",2,False,1)
    item4.open_pack()
    item4.open_pack()

    # numbers=(None,"inf","nan",90071992547409935)
    # for number in numbers:
    #     try:
    #         a=float(number)
    #         b=int(a)
    #         if (type(number)==bool
    #                 or a!=b
    #                 or b<0):
    #             raise ValueError
    #         print(a,b)
    #
    #     except (ValueError, TypeError, OverflowError):
    #         print(f"closed packs must be a non-negative integer {number} {type(number)}")
    #     except Exception as e:
    #         print(f"{type(e)}: {e}")


if __name__ == '__main__':
    main()