# FILE NAME: cm_and_inch_converter.py
# AUTHOR: Ronan Mirchandani 
# DATE: 9/29/25
# DESCRIPTION: Converter from CM to inches

def main(): 
    cm_and_inch_converter()

def cm_and_inch_converter():
    print('Welcome tho this converter! Please make your choice from the following.')
    print(' 1. Convert from cm to in.')
    print(' 1. Convert from in to cm.')
    print()
    choice = int(input('Your Choice: '))
    #get the cm from the user
centi = int(input('Enter the number of centimeters: '))
main()

#devide input by 2.54

conv = centi / 2.54

print()
print(f'{centi} centimeters is {conv} inches')

