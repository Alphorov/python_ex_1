import math

def main():

    # Create a variable age with your age and print it.
    age: int = 19
    print("My age is" , age)

    # Store your name in a string variable and print "Hello, <your name>".
    name: str = "Platon"
    print("Hello," , name)

    # Make a list of 5 favorite fruits and print the second fruit.
    fav_fruits: list[str] = ['apple', 'cherry', 'strowberry', 'banana', 'peach']
    print("My second favorite fruit is", fav_fruits[1])

    # Convert the string "123" into an integer and add 10 to it.
    string: str = '123'
    number: int = int(string) + 10
    print(number)

    # Import the math module and print the square root of 16.
    print(math.sqrt(16))

main()