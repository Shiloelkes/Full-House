# project: ניהול מלאי ביתי והכנת מנות
# file: main.py
# author: Shilo Elkeslacy


def validate_non_negative_integer(number):
    try:
        a = float(number)
        b = int(a)
        if (type(number) == bool
                or a != b
                or b < 0):
            return -1
        return b
    except (ValueError, TypeError, OverflowError):
        return -1

class Item:
    def __init__(self, name, closed_packs, has_open_pack, alert_threshold=0):
        clean_name=str(name).strip()
        if name and clean_name:
            self.name = clean_name
        else:
            raise ValueError(f"Name cannot be empty")
        cp=validate_non_negative_integer(closed_packs)
        if cp>=0:
            self.closed_packs=cp
        else:
            raise ValueError(f"closed packs must be a non-negative integer and {closed_packs} is {type(closed_packs)}")

        if type(has_open_pack)==bool:
            self.has_open_pack= has_open_pack
        else:
            raise ValueError(f"has open pack must be bool value and {has_open_pack} is {type(has_open_pack)}")
        at=validate_non_negative_integer(alert_threshold)
        if at>=0:
            self.alert_threshold=at
        else:
            raise ValueError(f"alert threshold must be a non-negative integer and {alert_threshold} is {type(alert_threshold)}")


    def open_pack(self):
        if self.closed_packs<1:
            print(f"error, there are no closed packs to open."
                  f"do you want to add {self.name} to the list?")
            return
        self.closed_packs= self.closed_packs - 1
        print(f"You opened a pack of {self.name}."
              f"There are {self.closed_packs} closed packs remaining")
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
        print(f"You have {self.closed_packs} closed {pack} of {self.name} remaining."
              f"Your alert threshold is {self.alert_threshold}."
              f"Would you like to add {self.name} to your shopping list?")

    def print(self):
        print(f"item: {self.name}, has: {self.closed_packs} closed packs."
              f"alert threshold set to: {self.alert_threshold}")
        if self.has_open_pack:
            print("there is open pack")
        else:
            print("there is no open pack")

def main():
    store=[]
    print(f'Home inventory project is running')
    #names=(132,"123","   '","   0   ","a F",None,"none","   ",0)
    #number=(-2.0,"2.0",0,-1,None,"inf","ABC",2.0)
    names=(False,True,0,"   ","   ")
    #for i,numbers in enumerate(number, start=1):
    for i, numbers in enumerate(names, start=1):
        print(f"+++++++ {i},{numbers} ++++++")
        try:
            item1 = Item(numbers, 2, True,2.0)
            item1.print()
        except (ValueError, TypeError, OverflowError) as e:
            print(f"{e}")
        else:
            item1.finish_open_pack()
            item1.finish_open_pack()
            item1.open_pack()
            item1.open_pack()
            item1.use_intact_packaging()
    # print("=============")
    # item2=Item("סוכר",2,False,4)
    # item2.use_intact_packaging()
    # item2.open_pack()
    # item2.finish_open_pack()
    # item2.open_pack()
    # item2.finish_open_pack()
    # item2.open_pack()
    # print("=====item3========")
    # item3=Item( "קמח",1,False)
    # item3.open_pack()
    # print("======item4=======")
    # item4=Item( "קמח מלא",2,False,1)
    # item4.open_pack()
    # item4.open_pack()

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