
# display options func
def main_menu():
    print("""Welcome to Advance Unit Convertor where you can convert:
    1) Meter to kilometer
    2) Kilometer to meter
    3) Centimeter to meter
    4) Centimeter to millimeter
        Additional options:
        5) Fahrenheit to Celsius
        6) Celsius to Fahrenheit
        7) Pounds to kilograms
        8) Kilograms to pounds
    9) Quit
        """)


def kilo_to_meter(num):
    return num*1000

def meter_to_kilo(num):
    return num/1000

def cm_to_meter(num):
    return num/100

def meter_to_cm(num):
    return num*100

def F_to_C(num):
    return ((num - 32) / 1.8)

def C_to_F(num):
    return ((num * 1.8)+32)

def lbs_to_kg(num):
    return num/2.205

def kg_to_lbs(num):
    return num*2.205
    

def main():
    main_menu()

    choice = 0

    # looping for user input
    while choice != 9:
        # user selects a menu option
            choice = int(input("Enter the number of conversion to start converting: "))

            if choice != 9:
                # number to be converted
                num = int(input("Enter number to be converted: "))

            match choice:
                case 1:
                    ans = meter_to_kilo(num)
                    print(f"{num}m is {ans}km")
                case 2:
                    ans = kilo_to_meter(num)
                    print(f"{num}km is {ans}m")
                case 3:
                    ans = cm_to_meter(num)
                    print(f"{num}cm is {ans}m")
                case 4:
                    ans = meter_to_cm(num)
                    print(f"{num}m is {ans}cm")
                case 5:
                    ans = F_to_C(num)
                    print(f"{num}F is {ans}C")
                case 6:
                    ans = C_to_F(num)
                    print(f"{num}C is {ans}F")
                case 7:
                    ans = lbs_to_kg(num)
                    print(f"{num}lbs is {ans}kg")
                case 8:
                    ans = kg_to_lbs(num)
                    print(f"{num}kg is {ans}lbs")
                case 9:
                    exit()


if __name__=="__main__":
    main()
