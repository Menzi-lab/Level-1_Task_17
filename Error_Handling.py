

#Task 17 : Error handling in Python

while True:
    try:
        x = int(input("Please enter a number: "))
file = open("non_existent_file.txt", "r")  # This will raise a FileNotFoundError
        
        break  # Exit the loop if the input is valid
    except Exception:
        print("An error occurred.")    
    except ValueError:
        print("Invalid input. Please enter a valid number.")
    except FileNotFoundError:
        print("The specified file was not found.")

        