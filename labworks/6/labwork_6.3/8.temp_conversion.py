class HighTemperatureError(Exception):
    pass


try:
    temperature = input("Enter temperature in Celsius: ")

    if not temperature.replace(".", "", 1).isdigit():
        raise TypeError("Temperature must be a number.")

    temperature = float(temperature)

    assert temperature >= -273 and temperature <= 10000, "Temperature is out of range."

    if temperature > 1000:
        raise HighTemperatureError("Temperature is too high.")

    fahrenheit = (temperature * 9/5) + 32

    print("Temperature in Fahrenheit:", fahrenheit)


except TypeError as e:
    print("TypeError:", e)

except AssertionError as e:
    print("AssertionError:", e)

except HighTemperatureError as e:
    print("HighTemperatureError:", e)

finally:
    print("Temperature conversion completed.")