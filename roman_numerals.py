def int_to_roman(num):
    values = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
        (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
    ]
    result = ''
    for value, numeral in values:
        count = num // value
        if count:
            result += numeral * count
            num -= value * count
    return result

def roman_to_int(s):
    roman_values = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    total = 0
    prev_value = 0

    for char in reversed(s):
        value = roman_values[char]
        if value < prev_value:
            total -= value
        else:
            total += value
        prev_value = value

    return total

if __name__ == "__main__":
    test_numbers = [4, 9, 27, 58, 394, 1994, 2024]
    print("Integer to Roman:")
    for num in test_numbers:
        print(f"{num:4} = {int_to_roman(num)}")

    print("\nRoman to Integer:")
    test_romans = ['IV', 'IX', 'XXVII', 'LVIII', 'CCCXCIV', 'MCMXCIV', 'MMXXIV']
    for roman in test_romans:
        print(f"{roman:10} = {roman_to_int(roman)}")