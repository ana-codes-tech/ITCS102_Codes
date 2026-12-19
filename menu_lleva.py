def validate_number(number):

    valid_number = True

    if number == "":
        valid_number = False
    else:
        for digit in number:
            if digit not in "0123456789":
                valid_number = False

    return valid_number
    
def validate_decimal(number):
    valid_number = True
    decimal_count = 0 

    if number == "" or number == ".":
        valid_number = False
    else:
        for digit in number:
            if digit == ".":
                decimal_count += 1
            elif digit not in "0123456789":
                valid_number = False

        if decimal_count > 1:
            valid_number = False

    return valid_number


def introduction_menu(): 
    while True:
        print()
        # 34 - on both sides --------------
        print("---------------------------------------------- INTRODUCTION TO PYTHON --------------------------------------------")
        print("1. Programming Definition")
        print("2. About Python")
        print("3. Python Features")
        print("4. Python Applications")
        print("5. Try This")
        print("0. Return to Main Menu")
        print()

        sub_choice = input("Enter your choice: ")
        if sub_choice == "1":
            print("\n PROGRAMMING DEFINITION: What is Programming? \n")
            print("     Programming is the process of creating a set of instructions that tells")
            print("         a computer what to do so that it can perform specific tasks. To understand it better")
            print("         let's relate it to cooking. The recipe book is like the program that contains specific")
            print("         instructions while following the recipe is like executing the program.")
        elif sub_choice == "2":
            print("\n ABOUT PYTHON: What is Python? \n")
            print("     Python is a high-level, and general-purpose programming language.")
            print("         It is considered to be an excellent first programming language ")
            print("         to learn due to its code readability. Just as we Filipinos use")
            print("         the alphabet to communicate with one another, computer use programming ")
            print("         languages such as Python to understand and execute instructions.")
            print()
            print("    At first look one may think that the name python is from a snake but it is actually")
            print("         from a British comedy show Monty Python's Flying Circus as the creator Guido van Rossum ")
            print("         was a fan of the show and wanted a fun name for the language.")
        elif sub_choice == "3":
            print("\n PYTHON FEATURES: The beauty of Python \n")
            print("     1.Easy to read and understand - Python uses simple english-like and clear formatting ")
            print("         making it easier for beginners to learn and understand. \n")
            print("     2.Simple syntax - Python requires fewer lines of code compared to many other programming ")
            print("         language, allowing programmers to write programs faster and with fewer errors. \n")
            print("     3. Versatility - Python can be used in many ways such as automation, web development and more \n")
            print("     4. Has many libraries - Python provides thousands of built-in and third-party libraries. ")
            print("         These libraries contain pre-written code that helps programmers perform tasks quickly ")
            print("         without creating everything from scratch. Some of its libraries include math library to ")
            print("         perform mathematical calculations, turtle library to create drawings and graphics, and more. ")
        elif sub_choice == "4":
            print("\n PYTHON APPLICATIONS: Where to use Python? \n")
            print("     1. Web Development: Python can be used to create websites and web applications. \n")
            print("     2. Data Science: Python helps collect, analyze, and visualize data. It is widely used ")
            print("         by data scientists to discover patterns and make data-driven decisions. \n")
            print("     3. Artificial Intelligence: Python is commonly used to develop AI systems and machine ")
            print("         learning tools due to its powerful libraries. \n")
            print("     4. Automation - Python can automate repetitive tasks such as file management, data ")
            print("         entry and sending emails reducing time and effort. \n")
            print("     5. Game Development - Python can be used to create different video games. Libraries ")
            print("         like pygame provide tools for designing game graphics and mechanics. \n")
        elif sub_choice == "5":
            print("\n TRY THIS: Hello, World! \n")
            print('print("Hello, World!")\n')
 
            while True:
                user_code = input("Type the exact Python code shown above: ")
                if user_code == 'print("Hello, World!")':
                    print("\nYou got it right!")
                    print("Output: Hello, World!")
                    break
                else:
                    print("Input incorrect. Try again.")
        elif sub_choice == "0":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice. Please choose from 0-5")

def print_menu():
    while True:
        print()
        print("--------------------------------------- PRINT STATEMENTS & INPUT/OUTPUT ---------------------------------------")
        print("1. Print Statement Definition")
        print("2. Input & Output Definition")
        print("3. Printing Variables & Multiple Values")
        print("4. Using sep and Parameters")
        print("5. Try this: User Information")
        print("0. Return to Main Menu")
        print()

        sub_choice = input("Enter your choice: ")
        if sub_choice == "1":
            print()
            print("     PRINT STATEMENT DEFINITION: What is print()? \n" )
            print("             Python's print() function is used to display data or text to the console \n \
                or other output stream. It can display strings, numbers and other objects. \n \
                When displaying object, print() converts it to a readable string representation.\n \
                We can use either double or single quotation marks for strings. \n")
        elif sub_choice == "2":
            print("\n   INPUT & OUTPUT DEFINITION")
            print("\n       The input() function allows the user to interact with the program-to enter")
            print("         information. The entered information is a string by default and is then stored in a variable.")
            print("\n       The output is the process of displaying information to the user using print")
            print("         function to show text, numbers, or results of the expressions on the screen.")
            print("\nThere are several ways to format output and the example below is called comma-separated arguments.")
            print('\n Example: \nname = input("Enter your name: ")')
            print('print("Hello", name)')
            print('\n The program asks the user for a name which is the input and displays a greeting.')
        elif sub_choice == "3":
            print("\n PRINTING VARIABLES & MULTIPLE VALUES \n")
            print("     Display variables and multiple information on the console using print().")
            print("\n Example:\n")
            print("name = 'Ana'")
            print("age = 19")
            print("weight = 43.5")
            print("print('Name:', name)")
            print("print('Age:', age)")
            print("print('Weight:', weight)")
            print("\n Output: \n")
            print("Name: Ana")
            print("Age: 19")
            print("Weight: 43.5")
        elif sub_choice == "4":
            print("\n OPTIONAL PARAMETERS OF PYTHON: Using sep & end \n")
            print("     sep changes the separator between printed values.")
            print("\nExample: ")
            print("print('one', 'two', 'three', sep='-' )\n")
            print("Output:")
            print("one-two-three \n") #check if u can fix the spacing here
            print("     By default print() ends with a new line and using end changes\n\
            the ending character or string.")
            print("")
            print("\nExample: ")
            print("print('Hello', end=' ')")
            print("print('World!')")
            print("\n Output:")
            print("\nHello World!")
            print("Explanation: Using end=' ' replaces the default new line with a space ")
        elif sub_choice == "5":
            print("\n TRY THIS: User Information \n")
            while True:
                name = input("Enter your name: ").strip()
                if name != "":
                    name = name.title()
                    break
                else:
                    print("Name cannot be empty. Provide a valid name.")
            while True:
                year_level = input("Enter your college year level (1-4): ")
                if validate_number(year_level):
                    year_level = int(year_level)

                    if year_level >= 1 and year_level <= 4:
                        break
                    else:
                        print("Please enter a year level from 1-4 only.")
                else:
                    print("Invalid input. Please enter a whole number.")
            while True:
                course = input("Enter your chosen course or program: ").strip()
                if course != "":
                    course = course.upper()
                    break
                else:
                    print("Course cannot be empty. Provide a valid name.")
            
            print("\n USER INFORMATION")
            print("Name         :", name)
            print("Year Level   :", year_level)
            print("Course       :", course)
            print("Now you have successfully used input() and print(). Congrats!")
        elif sub_choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please choose from 0-5.")


def var_menu():
    while True:
        print("\n---------------------------------------------- VARIABLES ----------------------------------------------\n")
        print("1. Variables Definition")
        print("2. Variables Naming Rules")
        print("3. Common Data Types")
        print("4. Examples")
        print("5. Try this")
        print("0. Return to Main Menu")
        print()

        sub_choice = input("Enter your choice: ")
        if sub_choice == "1":
            print("\n VARIABLES DEFINITION: What is a variable? \n")
            print("     A variable acts as a container that stores data in a program.") 
            print("Python variables store references to objects, not the actual values ")
            print("themselves. It allows programmers to save, access and modify data.")
        elif sub_choice == "2":
            print("\n VARIABLES NAMING RULES \n")
            print("~ A variable must start with a letter or underscore (_).")
            print("~ A variable cannot start with a number.")
            print("~ Variable names can contain letters, numbers and underscores.")
            print("~ Variable names are case sensitive. age, Age, AGE are different.")
            print("~ Do not use Python keywords as variable names.")
            print("~ Variable names cannot contain spaces.")

        elif sub_choice == "3":
            print("\n COMMON DATA TYPES \n")
            print("Python has several built-in data types:\n")
            print("TEXT TYPE\nSTRING(str) - represents immutable sequence of unicode characters for storing")
            print("and manipulating data enclosed in quotes. Example: name = 'Ana'\n")
            print("NUMERIC TYPES\nINTEGER(int) - used for whole numbers. Example: age = 10")
            print("FLOAT (float) - used for decimal numbers. Example: grade = 80.6\n")
            print("BOOLEAN\n(bool) - represents True or False. Example: is_raining = True\n")
            print("SEQUENCE TYPE\nLIST (list) - stores multiple items in one variable. Like a hanger rack")
            print("where you can store your clothes and access them one by one using their index number.")
            print("Example: anime = ['AOT', 'Black Clover', '86']\n")
            print("MAPPING TYPE\nDICTIONARY (dict) - stores data in key value pairs using curly braces {}")
            print("Example: student = {'name': 'Ana', 'age': 19}        <note: name & age are the key>") 
        elif sub_choice == "4":
            print("\n EXAMPLES \n")
            print("LEGAL VARIABLE NAMES")
            print('myvar = "John"\n\
_my_var = "John" \n \
myVar = "John" \n \
MYVAR = "John" \n \
myvar2 = "John"')
            print("\n ILLEGAL VARIABLE NAMES")
            print('2myvar = "John"\n\
my-var = "John"\n\
my var = "John"')
            print("\n VARIABLE EXAMPLES")
            name = "Ana"
            age = 19
            grade = 97.4
            is_student = True
            print("Name:", name)
            print("Age:", age)
            print("Grade:", grade)
            print("Is student:", is_student)
            print("\n Checking of Data Types")
            print(type(name))
            print(type(age))
            print(type(grade))
            print(type(is_student))

        elif sub_choice == "5":
            print("\n TRY THIS: User Info and Data Types")
            while True:
                name = input("Enter your name: ").strip()
                if name != "":
                    break
                else:
                    print("Name cannot be empty. Please enter your name.")
            while True:
                age = input("Enter your age: ")
                if validate_number(age):
                    age = int(age)
                    break
                else:
                    print("Invalid input. Please enter a whole number.")
            while True:
                grade = input("Enter your grade: ")
                if validate_decimal(grade):
                    grade = float(grade)
                    break
                else:
                    print("Invalid input. Please enter a valid number.")
            print("\nEntered Values:")
            print("Name:", name)
            print("Age:", age)
            print("Grade:", grade)
            print("\nData Types")
            print("Name:", type(name))
            print("Age:", type(age))
            print("Grade:", type(grade))
        elif sub_choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please choose from 0-5.")

def operators_menu():
    while True:
        print("\n---------------------------------------------- OPERATORS ----------------------------------------------\n")
        print("1. Arithmetic Operators")
        print("2. Comparison Operators")
        print("3. Logical Operators")
        print("4. Assignment Operators")
        print("5. Try this")
        print("0. Return to Main Menu")
        print()

        sub_choice = input("Enter your choice: ")
        a = 10
        b = 5
        if sub_choice == "1":
            print("\n ARITHMETIC OPERATORS \n")
            print("Python has seven main arithmetic operators:")
            print("Let's use this values\na = 10\nb = 5")
            
            print("\n1. Addition (a+b):", a + b)
            print("2. Subtraction (a-b):", a - b)
            print("3. Multiplication (a*b):", a * b)
            print("4. Division (a/b):", a / b)
            print("5. Floor Division (a//b):", a // b)
            print("6. Modulus (%):", a % b)
            print("7. Exponentiation (a ** b):", a **b )
        elif sub_choice == "2":
            print("\n COMPARISON OPERATORS \n")
            print("Python provides six main comparison operators comparing\ntwo values and returning either True or False.")
            print("1. Equal to (a==b):", a == b)
            print("2. Not equal to (a!=b):", a != b)
            print("3. Greater than (a>b):", a > b)
            print("4. Greater than or equal (a>=b):", a >= b)
            print("5. Less than (a<b):", a < b)
            print("6. Less than or equal (a<=b):", a <= b)

        elif sub_choice == "3":
            print("\n LOGICAL OPERATORS \n")
            print("Python has three logical operators which evaluates Boolean\nexpressions and return True or False.")
            print("\n1. and operator - returns True only if both operands/conditions are true.")
            print("2. or operator - returns True if at least one operand/condition is true.")
            print("3. not operator - reverses the Boolean result.\n")
            print("a>9 and b<10:", a > 9 and b < 10)
            print("a>9 or b<10:", a>9 or b<10)
            print("not(a==10):", not(a == 10))
        elif sub_choice == "4":
            print("\n ASSIGNMENT OPERATORS \n")
            print("Used to assign values and update them using different operations.")
            print('''For assignment operators we can combine the = operator with an arithmetic  
operator to perform calculation and update the variable in one step.\n''')
            print("\nExamples:")  
            print("+= : Add and Assign")
            print("-= : Subtract and Assign")
            print("*= : Multiply and Assign")
            print("/= : Divide and Assign")
            print("\nCode:\nnumber = 10")
            number = 10
            print("\nOutput:\nOriginal Value:", number)
            number += 7
            print("\nOutput:\nAfter number += 7:", number)
            number *= 5
            print("\nOutput:\nAfter number *= 5:", number)
            number -= 4
            print("\nOutput:\nAfter number -= 4:", number)
            number /= 2
            print("\nOutput:\nAfter number /= 2:", number)

        elif sub_choice == "5":
            print("\n TRY THIS: Simple Calculator \n")
            while True: 
                no_1 = input("Enter the first WHOLE nonnegative number: ")
                if no_1 == "":
                    print("Invalid input. Please enter a WHOLE nonnegative number.")
                elif no_1[0]== "-":
                    print("Negative numbers are not allowed here. Please only choose a nonnegative number.")   
                elif validate_number(no_1):
                    no_1 = int(no_1)
                    break
                
                else:
                    print("Invalid input. Please enter a whole nonnegative number.")
            while True:
                no_2 = input("Enter the second WHOLE nonnegative number: ")
                if no_2 == "":
                    print("Invalid input. Please enter a WHOLE nonnegative number.")
                elif no_2[0]== "-":
                    print("Negative numbers are not allowed here. Please only choose a nonnegative number.")
                elif validate_number(no_2):
                    no_2 = int(no_2)
                    break
                else:
                    print("Invalid input. Please enter a WHOLE nonnegative number.")

            print("\n================== RESULTS ==================")
            print("Addition        :", no_1 + no_2)
            print("Subtraction     :", no_1 - no_2)
            print("Multiplication  :", no_1 * no_2)
            
            if no_2 != 0: # check second number because its the divisor
                print("Division:", no_1 / no_2)
            else:
                print("Division    : Cannot divide by zero.")
            print("Are they equal?", no_1 == no_2)
            print("Is the first number less than the second?", no_1 < no_2)
        

        elif sub_choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please choose from 0-5.")
        
def conditional_menu():
    while True:
        print("\n------------------------------------- CONDITIONAL STATEMENTS ----------------------------------------------\n")
        print("1. Conditional Statements Definition")
        print("2. If Statement ")
        print("3. If-Else Statement ")
        print("4. If-Elif-Else Statement ")
        print("5. Nested if statement")
        print("0. Return to Main Menu")
        print()

        sub_choice = input("Enter your choice: ")
        if sub_choice == "1":
            print("\n CONDITIONAL STATEMENTS DEFINITION \n")
            print("Let programmers execute code based on whether expressions evaluate to True or False. ")
            print("They control program flow by relying on boolean expression such as comparisons.")
            print("Used so that programmers can give different conditions with different execution.")
        elif sub_choice == "2":
            print("\n IF STATEMENT \n")
            print("The if statement evaluates a condition and if the condition is true")
            print("the code block inside the statement will be executed.\nIf false the code block is skipped.")
            print("\nTry this. I put a condition that if the age is >= 18, the statement")
            print("'You meet the age requirement for this event' will be executed.\n")

            while True:
                age = input("Enter your age: ")
                if validate_number(age):
                    age = int(age)
                    break 
                else:
                    print("Invalid input. Please enter a valid age.")
        
            if age >= 18:
                print("You meet the age requirement for this event.")
            
            print("Program finished.")

        elif sub_choice == "3":
            print("\n IF-ELSE STATEMENT \n")
            print('''if-else statement creates a simple two-way choice. If the condition is true,
execute one block; otherwise execute the else block.''')
            print("\nEXAMPLE: \na=100\nb=50")
            print("\nif b > a:\n  print('b is greater than a')")
            print("else:\n  print('b is not greater than a')")
            print("\nOUTPUT:\nb is not greater than a")
        
        elif sub_choice == "4":
            print("\n IF-ELIF-ELSE STATEMENT \n")
            print('''Using elif allows multiple expressions for True and execute a 
block of code as soon as one of the conditions evaluates to True. ''')
            print("\nTry this example. I used the grading system in SHS. Showing grades and their equivalent award.\n")
            while True:
                grade = input("Enter your grade (0-100): ")
                if validate_decimal(grade):
                    grade = float(grade)
                    if grade >= 0 and grade <= 100:
                        break
                    else:
                        print("Invalid grade. Please enter a grade from 0-100.")
                else:
                    print("Invalid input. Please enter a valid number.")
           
            if grade >= 97.5:
                print("Highest Honor")
            elif grade >= 94.5:
                print("High Honors")
            elif grade >= 89.5:
                print("With Honors")
            else:
                print("Keep practicing! Never give up!")  

        elif sub_choice == "5":
            print("\n NESTED IF STATEMENT \n")
            print('''A nested if statement is an if statement inside another if statement.
So there will be an outer and inner/nested if.''')
            print('''\nTry this the first condition I put to execute the block of code inside is
that height must be greater than or equal to 157" 
If that condition is true, the program then check if the reach result is at least 208 cm.\n''')
            while True:
                height = input("Height in cm: ")
                if validate_number(height):
                    height = int(height)
                    break
                else:
                    print("Invalid input. Please enter a whole number.")
            while True:
                r_test = input("Reach test result in cm: ")
                if validate_number(r_test):
                    r_test = int(r_test)
                    break
                else:
                    print("Invalid input. Please enter a whole number.")
            if height >= 157:
                if r_test >= 208:
                    print("Congrats! You passed the sample required height and reach.")
    
                else:
                    print("Sorry. You did not pass the reach requirement.")
            else:
                print("You must be at least 157cm tall.") 
        elif sub_choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please choose from 0-5.")

def loops_menu():
    while True:
        print("\n---------------------------------------------- LOOPS ----------------------------------------------\n")
        print("1. Loops Definition")
        print("2. For Loop ")
        print("3. While Loop ")
        print("0. Return to Main Menu")
        print()

        sub_choice = input("Enter your choice: ")
        if sub_choice == "1":
            print("\n LOOPS DEFINITION \n")
            print('''A loop is a programming structure that repeatedly executes a 
block of code as long as a condition is met or for a specific number of times.''')
            print("Looping helps save time by reducing the lines of code to write.")

        elif sub_choice == "2":
            print("\n FOR LOOP \n")
            print("A for loop repeats code once for each item in an iterable. Using range()\n\
            we can repeat code specific number of times. Syntax: range(start, stop, step)")
            print('\nTry this example. Instead of printing numbers one by one we can do this instead.\n')
            print("Pick a number from 1-100.")
            while True:    
                n = input("How many numbers would you like to display? ")
                if validate_number(n):
                    n = int(n)
                    if n >= 1 and n <= 100:
                        break
                    else:
                        print("Please enter a number from 1-100.")
                else:
                    print("Invalid input. Please enter a whole number.")
            print("\n ---COUNTING RESULTS----")
            for number in range(1, n + 1):
                print(number)
        
        elif sub_choice == "3":
            print("\n WHILE LOOP \n")
            print('''A while loop is used to keep a program running as long as the condition 
is true. We can control while loop using break to exit the loop and
using continue to skip to the next iteration.''')
            print('\nTry this example. Choose a number and then the program will count from that up to 100')
            while True:
                no = input("Enter a number 0-100: ")
                if validate_number(no):
                    no = int(no)
                    if no >= 0 and no <= 100:
                        break
                    else:
                        print("Please enter a number from 0-100.")
                else:
                    print("Invalid input. Please enter a whole number.")
            while no <= 100:
                print("Count:", no)
                no += 1
        
        elif sub_choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please choose from 0-3.")

def function_menu():
    while True:
        print("\n---------------------------------------------- FUNCTIONS ----------------------------------------------\n")
        print("1. Function Definition") 
        print("2. Function Syntax & Parameters")
        print("3. Types of Functions")
        print("4. Return Statement")
        print("5. Try This")
        print("0. Return to Main Menu")
        print()

        sub_choice = input("Enter your choice: ")
        if sub_choice == "1":
            print("\n FUNCTION DEFINITION: What is function? \n")
            print("Function is a reusable block of code defined using the def keyword.")
            print("Benefits of using function include code reusability, better organization,\neasier debugging and less repeated code.")
        elif sub_choice == "2":
            print("\nFUNCTION SYNTAX AND PARAMETERS\n")
            print('''Function is defined using the def keyword, followed by the function name,
parentheses for parameters, a colon and an indent block for the function.''')
            print('\ndef greet(name):')
            print('     print("Hello,", name)')
            print('greet("Ana")')
            print('''\nIn this example greet is the name of the function,
name is the Parameter that receives a value and 
greet('Ana') is the function call with an argument.''')
        elif sub_choice == "3":
            print("\n 5 TYPES OF FUNCTION \n")
            print("1. Built-in: Preset programs already provided by python.\nExamples: len(), type()")
            print("2. User-defined: Programmer's own custom program, saved with def.\nExamples: def bill(), def greet()")
            print("3. Imported: Functions that can be used through imported modules.\nExample: math.sqrt(25)")
            print("4. Lambda - A small function with no name created using lambda keyword.\nExample: lambda x: x*2")
            print("5. Recursive - A function that calls itself on a smaller job.")
        elif sub_choice == "4":
            print("\n RETURN STATEMENT \n")
            print('''The return statement is used to send a value back to 
the part of the program that called the function.
Without a return statement the function automatically returns None.''')
            def add(a, b):
                return a + b
            result = add(101, 355)
            print("\nExample:\ndef add(a,b):\n    return a + b")
            print("result = add(101,355)")
            print("\nThe sum is:", result)
        elif sub_choice == "5":
            def greet(name):
                print("Hello,", name)
            print("\n-----GREETING ACTIVITY USING FUNCTION-----")
            while True:
                user_name = input("Enter your name: ").strip()
                if user_name != "":
                    break
                else:
                    print("Name cannot be empty. Provide a valid name.")
            greet(user_name.title())
        elif sub_choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please choose from 0-5.")

def list_menu():
    while True:
        print("\n---------------------------------------------- LISTS ----------------------------------------------\n")
        print("1. List Definition") 
        print("2. List Syntax & Operations")
        print("3. List Methods")
        print("4. Try this")
        print("0. Return to Main Menu")
        print()

        sub_choice = input("Enter your choice: ")
        if sub_choice == "1":
            print("\n LIST DEFINITION: What is a list?\n")
            print("A list is used to store different items in one variable using square brackets.")
            print("List is dynamic and changeable so we can add, remove and update their elements.")
            print("\nExample:\nfruits = ['mangosteen', 'rambutan', 'atis']")
        elif sub_choice == "2":
            print("\n LIST SYNTAX & OPERATIONS \n")
            print("~Creating a List~")
            print("\nCode:\nfruits = ['mangosteen', 'rambutan', 'atis']")
            fruits = ['mangosteen', 'rambutan', 'atis']
            print("\nOutput Initial List:", fruits)
            input("\nPress Enter to continue...")
            print("\n~Accessing Elements~\n")
            print("\nOutput First Element:", fruits[0], "\nCode:\nfruits[0]    -Accessing items in the list starts at index 0 not 1.")
            print("\nOutput Last Element:", fruits[-1], "\nCode:\nfruits[-1]   -To easily access the last item in a list, we use -1.")
            input("\nPress Enter to continue...")
            print("\n~Membership~\n")
            print("Output:")
            print("rambutan" in fruits, "\n'rambutan' in fruits   -To check if rambutan exists in the list.")
            print("\nOutput First Two Elements:", fruits[0:2]) 
            print("Code:\nfruits[0:2]   uses slicing to access a range of elements.")
            print("The syntax is list[start:end].")
            print("Congrats! You have completed list syntax and operations.")
        elif sub_choice == "3":
            print("\n LIST METHODS \n")
            fruits = ['mangosteen', 'rambutan', 'atis']
            print("\n~Updating an Element~\n")
            fruits[2] = "tomato"
            print("Updated List:", fruits) 
            print("fruits[2] = 'tomato' updates the item at index 2.")
            print("\n~Adding an Element~\n")
            fruits.append("banana")
            print("After Adding:", fruits, "fruits.append('banana') \nTo add an item at the end of the list use append.")  
            print("\n~Removing an Element~\n")
            fruits.remove('mangosteen')
            print("After Removing:", fruits, "fruits.remove('mangosteen'),  \nUse remove() when deleting an item in the list by its name.")  

        elif sub_choice == "4":
            print("\n TRY THIS: Enter 3 of your favorites hobbies \n")
            hobbies = []
            for i in range(3):
                while True:
                    hobby = input("Enter a Hobby: ").strip()
                    if hobby != "":
                        hobbies.append(hobby)
                        break
                    else:
                        print("Please enter a hobby. Blank input is not allowed.")
            print("\nYour Hobbies List:", hobbies)
            print("Your First Hobby:", hobbies[0])
            print("Total Hobbies:", len(hobbies))
        elif sub_choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please choose from 0-4.")

def dictionary_menu():
    while True:
        print("\n---------------------------------------------- DICTIONARIES ----------------------------------------------\n")
        print("1. Dictionary Definition") 
        print("2. Dictionary Syntax & Operations")
        print("3. Dictionary Methods")
        print("4. Try this")
        print("0. Return to Main Menu")
        print()

        sub_choice = input("Enter your choice: ")
        if sub_choice == "1":
            print("\n DICTIONARY DEFINITION: What is a dictionary?")
            print('''A dictionary is a collection of data stored in key-value pairs.
Each key must be unique to access its corresponding value.''')
            print("Dictionaries are ordered, changeable, and do not allow duplicate keys.")

        elif sub_choice == "2":
            print("\n DICTIONARY SYNTAX & OPERATIONS \n")
            print("~1.Creating a dictionary~\n")
            student = {
            'name': 'Ana',
            'age': 19,
            'course': 'BSIT'
            }
            
            print("Code:")
            print("student = {")
            print("     'name': 'Ana',")
            print("     'age': 19,")
            print("     'course': 'BSIT'")
            print("}")
            print("\nOutput:\nOriginal Dictionary: {'name': 'Ana', 'age': 19, 'course': 'BSIT'}")
            print('''\nExplanation:\nstudent is the name of the dictionary, name, age and course 
are all keys while Ana, 19 and BSIT are the values''')
            
            input("\nPress Enter to continue...")
            print("\n~2.Accessing values~\n by calling the key student['name']")
            print("\nCode:\nprint((student['name']))")
            print("\nOuput:")
            print(student['name'])
            input("\nPress Enter to continue...")
            print("\n~3.Adding a new key-value pair\n")
            print("Code:\nstudent['year'] = 'First Year'")
            print("\nOutput:")
            student['year'] = 'First Year'
            print(student)
            input("\nPress Enter to continue...")
            print("\n~4.Removing an item~\n")
            print("Code:\ndel student['course']")
            print("\nOutput:")
            del student['course']
            print("After Removing:", student)
            print("\nCongrats! You have completed Dictionary & Syntax Operations.")

        elif sub_choice == "3":
            print("\n DICTIONARY METHODS \n")
            student = {
                'name': 'Ana',
                'age': 19,
                'course': 'BSIT'
            }
            print("Code:\nstudent = {" \
            "'name': 'Ana'," \
            "'age': 19," \
            "'course': 'BSIT'}")
            print("1. keys(), this method returns all the keys in the dictionary.\nExample:\nMethod call: student.keys()")
            print("keys():", student.keys())
            print("\n2. values(), this method returns all the values in the dictionary.\nExample:\nMethod call: student.values()")
            print("values():", student.values())
            print('''\n3. items(), this method returns both keys and values as pairs.
Example:\nMethod call: student.items()''')
            print("items():", student.items())
            print('''\n4. get(), this method retrieves the value of a specified key.
If the key does not exist, it returns None instead of causing a KeyError.
Example:\nMethod call: student.get('year')''')
            print("get():", student.get('year'))
            print('''\n5. update(), this method updates an existing key's value
and add a new key-value pair in the dictionary.
Example:\nMethod call: student.update({'age': 20})''')
            student.update({'age': 20})
            print("update():", student)
        
        elif sub_choice == "4":
            print("\n TRY THIS: Flower information activity \n")
            flower = {}
            while True:
                flower_name= input('Enter a flower name: ').strip()

                if flower_name != "":
                    flower['name'] = flower_name.title()
                    break
                else:
                    print("Flower name cannot be empty. Please enter a name")
            while True:
                price = input("Enter the flower's price: ")

                if validate_decimal(price):
                    flower['price'] = float(price)
                    break
                else:
                    print("Invalid price. Please enter a valid number.")

            while True:
                recipient_name = input("Enter recipient's Name: ").strip()
                if recipient_name != "":
                    flower['owner'] = recipient_name.title()
                    break
                else:
                    print("Recipient's name cannot be empty. Please enter a name.")
            
            print("\n--- Flower Tag ---")
            for key, value in flower.items():
                print(key.title(), ":", value)
        elif sub_choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please choose from 0-4.")

def others_menu():
    while True:
        print("\n---------------------------------------------- OTHER TOPICS ----------------------------------------------\n")
        print("1. Escape Sequences") 
        print("2. Type Conversion")
        print("3. Loop Patterns")
        print("0. Return to Main Menu")
        print()

        sub_choice = input("Enter your choice: ")
        if sub_choice == "1":
            print("\n ESCAPE SEQUENCES \n")
            print("1. New Line (\\n)")
            print("Hello\nWorld")
            print("\n2. Tab (\\t)")
            print("Hello\tWorld")
            print("\n3. Backslash (\\\\)")
            print("C:\\Users\\Ana")
            print("\n4. Single Quote (\\')")
            print("It\'s a nice journey.")
            print("\n5. Double Quote (\\\")")
            print("My friend said, \"Hi!\"")

        elif sub_choice == "2":
            print("\n TYPE CONVERSION \n")
            print("String to Integer")
            print("\nCode:\nage = int('19')")
            age = int("19")
            print("\nOutput:")
            print(age, type(age))
            input("\nPress Enter to continue...")
            
            print("String to Float")
            print("\nCode\ngrade = float('98.9')")
            grade = float("98.9")
            print("\nOutput:")
            print(grade, type(grade))
            input("\nPress Enter to continue...")
            
            print("Integer to String")
            print("\nCode:\nnumber = str(100)")
            number = str(100)
            print("\nOutput:")
            print(number, type(number))
            input("\nPress Enter to continue...")

            print("Float to Integer")
            print("\nCode:\nprice = int(34.53)")
            price = int(34.53)
            print("\nOutput:")
            print(price, type(price))
            print("Note: Converting a float to an integer removes the decimal.")
            print("\nCongrats! You have Finished Type Conversion")

        elif sub_choice == "3":
            print("\n LOOP PATTERNS \n")
            print("1. Increasing Star Pattern")
            print("Code:\n")
            print("for row in range(5):")
            print("     for col in range(row + 1):")
            print("         print('*', end=' ')")
            print("     print()")
            print("\nOutput:")
            for row in range(5):
                for col in range(row + 1):
                    print("*", end=" ")
                print()

            print("\n2. Number Triangle")
            print("Code:\n")
            print("for i in range(1, 5):")
            print("     for j in range(1, i + 1):")
            print("         print(j, end=' ')")
            print("     print()")
            print("\nOutput:")
            for i in range(1, 5):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()
        
        elif sub_choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please choose from 0-3.")

def get_understanding(prompt):
    while True:
        rating = input(prompt)
        if validate_number(rating):
            rating = int(rating)

            if rating >= 1 and rating <= 10:
                return rating
            else:
                print("Invalid input. Please enter a number from 1-10 only.")
        else:
            print("Invalid input. Please enter a number from 1-10 only.")

def calculate_improvement(before, after):
    difference = after - before
    return difference

def main():

    while True:
        print("\n-^           START OF THE INTERACTIVE MENU PROGRAM           ^-")
        print()
        print("1. Introduction to Python")
        print("2. Print Statements & Input/Output")
        print("3. Variables and Data Types")
        print("4. Operators")
        print("5. Conditional Statements")
        print("6. Loops")
        print("7. Function")
        print("8. List")
        print("9. Dictionaries")
        print("10. Others")
        print("0. Exit Program")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            introduction_menu()
          
        elif choice == "2":
            print_menu()
           
        elif choice == "3":
            var_menu()
           
        elif choice == "4":
            operators_menu()
            
        elif choice == "5":
            conditional_menu()
            
        elif choice == "6":
            loops_menu()
            
        elif choice == "7":
            function_menu()
            
        elif choice == "8":
            list_menu()
            
        elif choice == "9":
            dictionary_menu()
            
        elif choice == "10":
            others_menu()    
            
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Invalid choice, please only choose from 0-10.")


print("                                            ITCS102                           ")
print("=============================================================================================") # 61 =
print()
print("                               Made by Ana Theresa Lleva BSIT 1A              ")
print()
print("                        Welcome to my Python Interactive Menu Program!        ")
print("                       I hope we all can learn python better with this!       ")
print()
print("=============================================================================================")
print()

print("                 ---                 Welcome to My Program!                 ---")

while True:
    name = input("Enter your name: ").strip() #strip removes spaces both at the beginning and end
    if name != "":
        name = name.title()
        break
    else:
        print("Name cannot be empty. Please enter your name.")
while True:
    year = input("Enter your college year level (1-4): ")
    if year == "1" or year == "2" or year == "3" or year == "4":
        year = int(year)
        break

    else:
        print("Invalid input. Please enter a college year level from 1-4 only.")
    
understanding_before = get_understanding(
    "Before exploring my program, rate your understanding of Python based on your own opinion (1-10): "
)

while True:
    ready = input("Are you ready to learn Python? (yes/no): ").upper()
    if ready == "YES" or ready == "NO":
        break
    else:
        print("Invalid input. Please enter either YES or NO.")

print("Greetings,", name,"! Hope you can learn something from this!")
print()
print("LEARNER'S INFORMATION")
print("Name:", name)
print("Year Level:", year)
print("Understanding of Python before trying my Program:", understanding_before, "/10")
print("Ready?: ", ready)

if ready == "NO":
    print("Sad, bye :<")
elif ready == "YES": 
    print("Let's do this!")
    print()

    main()

    print("--------------------------------------------------------------------------------------------------------------------")
    print("                                         LEARNING REFLECTION")

    #the program will only ask for understanding after if the user chose to exit the program regardless of whether
    # they finished every menu and submenus

    understanding_after = get_understanding(
        "After using my Python Interactive Menu Program, rate your understanding of Python based on your own opinion (1-10): "
    )

    improvement = calculate_improvement(
    understanding_before,
    understanding_after
    )
    
    print()

    print("========================================= Learner's Information ====================================================\n")
    print("Name:", name)
    print("Year Level:", year)
    print("Previous level of Understanding:", understanding_before, "/10")
    print("Current level of Understanding:", understanding_after, "/10")
    print("\n===================================================================================================================\n")


    print("Change in Understanding:", improvement, "point(s)")

    if improvement > 0:
        print("Congratulations! You have improved! I am proud of you!")
        print("Keep up the great work!")

    elif improvement == 0:
        print("Your understanding stayed the same.")
        print("Keep learning, go beyond your limits. You can do this!")

    else:
        print("Don't Give Up, Struggling is normal it's part of learning.")
        print("Learning takes time, what matters is you keep on trying. \n Try and try until you reach your goal.")

    print()
    print("Thank you for using my Python Interactive Menu Program!")
    print("--------------------------------------------------------------------------------------------------------------------")

#===REFERENCES===
#aside from the provided learning material, I also used online resources.
#Introduction to Python. (n.d.). W3Schools. https://www.w3schools.com/python/python_intro.asp