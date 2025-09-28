def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def kelvin_to_celsius(kelvin):
    return kelvin - 273.15

if __name__ == "__main__":
    temp_c = 25
    print(f"{temp_c}°C = {celsius_to_fahrenheit(temp_c)}°F")
    temp_f = 77
    print(f"{temp_f}°F = {fahrenheit_to_celsius(temp_f)}°C")
    temp_k = 300
    print(f"{temp_k}K = {kelvin_to_celsius(temp_k)}°C")