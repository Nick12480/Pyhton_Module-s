def check_temperature(temp_str):
    try:
        temperature = int(temp_str)
        if temperature < 0:
            print("Error: ",temperature,"°C is too cold for plants (min 0°C)\n")
            return None
        elif temperature > 40:
            print("Erroe: ",temperature,"°C is too hot for plants (max 40°C)\n")
            return None
        else:
            print("Temperature ",temperature,"°C is perfect for plants!\n")
    except ValueError:
        print("Error: '",temp_str,"' is not a valid input")

def test_temperature_input():
    print("=======TEST=======")
    test_case = ("30","666","-50","abc")
    for temp in test_case:
        print("Testing temperator :",temp)
        check_temperature(temp)
    print("All tests completed - program didn't crash!")

if __name__ == "__main__":
    test_temperature_input()