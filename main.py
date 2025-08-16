Reset = '\033[0m'
Red = '\033[31m'
fin_val = 0
valued = '0'
try:
    num1 = input("What is the temperature you want converted with its units(f for farenhite/c for celsius)?").lower()
    num1 = list(num1)
    unit = num1[-1]
    value = num1[0:-1]
    for val in value:
        valued += val
    fin_val = int(valued)
    if unit == 'f':
        print("Converting to Celsius")
        out_val = round((fin_val - 32) * 5/9, 2)
        new_unit = 'C'
    else:
        print("Converting to Farenhite")
        out_val = round((fin_val * 9/5) + 32, 2)
        new_unit = 'F'
    print(f"Your final converted value is:{Red} {out_val}{new_unit}{Reset}")
    
except ValueError :
    print("Give your input in this format [23F/23C]")