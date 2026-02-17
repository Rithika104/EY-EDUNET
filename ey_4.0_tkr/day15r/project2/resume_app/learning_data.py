# Comprehensive curriculum and MCQ data for the Resume Screening System LEARNING HUB

LEARNING_DATA = {
    "python": {
        "beginner": {
            "title": "Python: The Foundation",
            "introduction": "Python is a high-level, interpreted programming language known for its readability and versatile applications in web development, data science, and automation.",
            "detailed_description": "This course is designed for absolute beginners who want to start their journey in programming with Python. You will learn the core concepts of Python syntax, data types, control structures, and functions. By the end of this module, you will be able to write simple Python scripts to automate tasks and solve basic problems.",
            "key_topics": ["Variables & Data Types", "Control Flow (If/Else, Loops)", "Functions & Modules", "File Handling", "Basic Error Handling"],
            "prerequisites": ["None. No prior programming experience required."],
            "learning_outcomes": ["Understand Python syntax and basic concepts.", "Write and run simple Python programs.", "Work with variables, lists, dictionaries, and loops.", "Define and use functions to organize code."],
            "estimated_duration": "4 Weeks (3-5 hours/week)",
            "content": """
                <h4>Welcome to Python Programming</h4>
                <p>Python is one of the most popular and versatile programming languages in the world today. Created by Guido van Rossum and first released in 1991, Python emphasizes code readability and simplicity, making it an excellent choice for beginners while remaining powerful enough for advanced applications in web development, data science, artificial intelligence, automation, and more.</p>
                
                <h5>1. Variables and Data Types - The Foundation</h5>
                <p>Variables are containers for storing data values. Unlike many other programming languages, Python is <b>dynamically typed</b>, meaning you don't need to declare the type of a variable explicitly—Python infers it automatically based on the value you assign.</p>
                
                <h6>1.1 Understanding Variables</h6>
                <p>A variable is created the moment you first assign a value to it. Variable names should be descriptive and follow these rules:</p>
                <ul>
                    <li>Must start with a letter (a-z, A-Z) or underscore (_)</li>
                    <li>Can contain letters, numbers, and underscores</li>
                    <li>Case-sensitive (age, Age, and AGE are different variables)</li>
                    <li>Cannot use Python keywords (like if, for, while, etc.)</li>
                </ul>
                
                <p><b>Variable Naming Conventions:</b></p>
                <code>
                # Good variable names (snake_case for Python)<br>
                user_name = "Alice"<br>
                total_price = 99.99<br>
                is_active = True<br>
                <br>
                # Avoid these<br>
                x = "Alice"  # Not descriptive<br>
                UserName = "Alice"  # PascalCase (use for classes)<br>
                userName = "Alice"  # camelCase (not Pythonic)
                </code>
                
                <h6>1.2 Core Data Types</h6>
                
                <p><b>Integers (int):</b> Whole numbers without decimal points</p>
                <code>
                age = 25<br>
                year = 2024<br>
                negative_num = -10<br>
                large_number = 1_000_000  # Underscores for readability<br>
                <br>
                # Integer operations<br>
                sum_result = 10 + 5  # 15<br>
                difference = 10 - 3  # 7<br>
                product = 4 * 5  # 20<br>
                quotient = 20 / 4  # 5.0 (always returns float)<br>
                floor_division = 20 // 3  # 6 (rounds down)<br>
                remainder = 20 % 3  # 2 (modulo operator)<br>
                power = 2 ** 3  # 8 (exponentiation)
                </code>
                
                <p><b>Floats (float):</b> Numbers with decimal points</p>
                <code>
                price = 19.99<br>
                temperature = -3.5<br>
                pi = 3.14159<br>
                scientific = 1.5e-4  # 0.00015 (scientific notation)<br>
                <br>
                # Float precision considerations<br>
                result = 0.1 + 0.2  # 0.30000000000000004 (floating-point arithmetic)<br>
                # Use round() for display: round(result, 2) → 0.3
                </code>
                
                <p><b>Strings (str):</b> Text data enclosed in quotes</p>
                <code>
                name = "Python"<br>
                message = 'Hello, World!'<br>
                multiline = '''This is a<br>
                multiline string'''<br>
                <br>
                # String operations<br>
                greeting = "Hello" + " " + "World"  # Concatenation<br>
                repeated = "Ha" * 3  # "HaHaHa"<br>
                length = len("Python")  # 6<br>
                <br>
                # String indexing (0-based)<br>
                first_char = "Python"[0]  # 'P'<br>
                last_char = "Python"[-1]  # 'n'<br>
                slice_str = "Python"[0:3]  # 'Pyt'<br>
                <br>
                # String methods<br>
                upper_case = "hello".upper()  # "HELLO"<br>
                lower_case = "WORLD".lower()  # "world"<br>
                capitalized = "python".capitalize()  # "Python"<br>
                replaced = "Hello World".replace("World", "Python")  # "Hello Python"<br>
                split_words = "apple,banana,cherry".split(",")  # ['apple', 'banana', 'cherry']
                </code>
                
                <p><b>Booleans (bool):</b> True or False values</p>
                <code>
                is_student = True<br>
                has_license = False<br>
                <br>
                # Boolean operations<br>
                result_and = True and False  # False<br>
                result_or = True or False  # True<br>
                result_not = not True  # False<br>
                <br>
                # Comparison operators return booleans<br>
                is_equal = (5 == 5)  # True<br>
                is_not_equal = (5 != 3)  # True<br>
                is_greater = (10 > 5)  # True<br>
                is_less_equal = (3 <= 3)  # True
                </code>
                
                <h6>1.3 Type Conversion</h6>
                <p>Converting between different data types is a common operation:</p>
                <code>
                # String to Integer<br>
                age_str = "25"<br>
                age_int = int(age_str)  # 25<br>
                <br>
                # Integer to String<br>
                number = 42<br>
                number_str = str(number)  # "42"<br>
                <br>
                # String to Float<br>
                price_str = "19.99"<br>
                price_float = float(price_str)  # 19.99<br>
                <br>
                # Checking types<br>
                print(type(42))  # &lt;class 'int'&gt;<br>
                print(type(3.14))  # &lt;class 'float'&gt;<br>
                print(type("Hello"))  # &lt;class 'str'&gt;<br>
                print(type(True))  # &lt;class 'bool'&gt;
                </code>
                
                <h5>2. Data Structures - Organizing Your Data</h5>
                
                <h6>2.1 Lists - Ordered, Mutable Collections</h6>
                <p>Lists are the most versatile data structure in Python. They can contain items of different types and can be modified after creation.</p>
                <code>
                # Creating lists<br>
                fruits = ["apple", "banana", "cherry"]<br>
                numbers = [1, 2, 3, 4, 5]<br>
                mixed = [1, "hello", 3.14, True]<br>
                empty_list = []<br>
                <br>
                # Accessing elements (0-indexed)<br>
                first_fruit = fruits[0]  # "apple"<br>
                last_fruit = fruits[-1]  # "cherry"<br>
                <br>
                # Slicing<br>
                subset = numbers[1:4]  # [2, 3, 4]<br>
                first_three = numbers[:3]  # [1, 2, 3]<br>
                last_two = numbers[-2:]  # [4, 5]<br>
                <br>
                # Modifying lists<br>
                fruits.append("orange")  # Add to end<br>
                fruits.insert(1, "mango")  # Insert at index 1<br>
                fruits.remove("banana")  # Remove first occurrence<br>
                popped = fruits.pop()  # Remove and return last item<br>
                fruits.pop(0)  # Remove and return item at index 0<br>
                <br>
                # List operations<br>
                length = len(fruits)  # Number of items<br>
                fruits.sort()  # Sort in place<br>
                fruits.reverse()  # Reverse in place<br>
                count = fruits.count("apple")  # Count occurrences<br>
                index = fruits.index("cherry")  # Find index of item<br>
                <br>
                # List comprehension (advanced)<br>
                squares = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16]<br>
                evens = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]
                </code>
                
                <h6>2.2 Tuples - Ordered, Immutable Collections</h6>
                <p>Tuples are similar to lists but cannot be modified after creation. They're faster and use less memory than lists.</p>
                <code>
                # Creating tuples<br>
                coordinates = (10, 20)<br>
                rgb_color = (255, 128, 0)<br>
                single_item = (42,)  # Note the comma!<br>
                <br>
                # Accessing elements<br>
                x = coordinates[0]  # 10<br>
                y = coordinates[1]  # 20<br>
                <br>
                # Tuple unpacking<br>
                x, y = coordinates  # x=10, y=20<br>
                r, g, b = rgb_color  # r=255, g=128, b=0<br>
                <br>
                # Use cases for tuples<br>
                # - Function return values<br>
                # - Dictionary keys (lists can't be keys)<br>
                # - Data that shouldn't change
                </code>
                
                <h6>2.3 Dictionaries - Key-Value Pairs</h6>
                <p>Dictionaries store data in key-value pairs, allowing fast lookups by key.</p>
                <code>
                # Creating dictionaries<br>
                person = {<br>
                &nbsp;&nbsp;"name": "Alice",<br>
                &nbsp;&nbsp;"age": 30,<br>
                &nbsp;&nbsp;"city": "New York"<br>
                }<br>
                <br>
                # Accessing values<br>
                name = person["name"]  # "Alice"<br>
                age = person.get("age")  # 30 (safer method)<br>
                country = person.get("country", "USA")  # "USA" (default value)<br>
                <br>
                # Modifying dictionaries<br>
                person["email"] = "alice@example.com"  # Add new key<br>
                person["age"] = 31  # Update existing key<br>
                del person["city"]  # Remove key-value pair<br>
                removed = person.pop("email")  # Remove and return value<br>
                <br>
                # Dictionary methods<br>
                keys = person.keys()  # dict_keys(['name', 'age'])<br>
                values = person.values()  # dict_values(['Alice', 31])<br>
                items = person.items()  # dict_items([('name', 'Alice'), ('age', 31)])<br>
                <br>
                # Checking existence<br>
                has_name = "name" in person  # True<br>
                has_email = "email" in person  # False
                </code>
                
                <h6>2.4 Sets - Unordered, Unique Collections</h6>
                <p>Sets automatically remove duplicates and are optimized for membership testing.</p>
                <code>
                # Creating sets<br>
                numbers = {1, 2, 3, 4, 5}<br>
                unique_letters = set("hello")  # {'h', 'e', 'l', 'o'}<br>
                <br>
                # Set operations<br>
                numbers.add(6)  # Add element<br>
                numbers.remove(3)  # Remove element (error if not found)<br>
                numbers.discard(10)  # Remove if exists (no error)<br>
                <br>
                # Set mathematics<br>
                set1 = {1, 2, 3, 4}<br>
                set2 = {3, 4, 5, 6}<br>
                union = set1 | set2  # {1, 2, 3, 4, 5, 6}<br>
                intersection = set1 & set2  # {3, 4}<br>
                difference = set1 - set2  # {1, 2}
                </code>
                
                <h5>3. Control Flow - Making Decisions</h5>
                
                <h6>3.1 If-Elif-Else Statements</h6>
                <p>Control flow allows your program to make decisions based on conditions.</p>
                <code>
                # Basic if statement<br>
                age = 18<br>
                if age >= 18:<br>
                &nbsp;&nbsp;print("You are an adult")<br>
                <br>
                # If-else<br>
                temperature = 25<br>
                if temperature > 30:<br>
                &nbsp;&nbsp;print("It's hot!")<br>
                else:<br>
                &nbsp;&nbsp;print("It's comfortable")<br>
                <br>
                # If-elif-else<br>
                score = 85<br>
                if score >= 90:<br>
                &nbsp;&nbsp;grade = "A"<br>
                elif score >= 80:<br>
                &nbsp;&nbsp;grade = "B"<br>
                elif score >= 70:<br>
                &nbsp;&nbsp;grade = "C"<br>
                else:<br>
                &nbsp;&nbsp;grade = "F"<br>
                <br>
                # Multiple conditions<br>
                age = 25<br>
                has_license = True<br>
                if age >= 18 and has_license:<br>
                &nbsp;&nbsp;print("You can drive")<br>
                <br>
                # Ternary operator (one-line if-else)<br>
                status = "adult" if age >= 18 else "minor"
                </code>
                
                <h6>3.2 For Loops - Iteration</h6>
                <p>For loops iterate over sequences (lists, strings, ranges, etc.).</p>
                <code>
                # Iterating over a list<br>
                fruits = ["apple", "banana", "cherry"]<br>
                for fruit in fruits:<br>
                &nbsp;&nbsp;print(fruit)<br>
                <br>
                # Using range()<br>
                for i in range(5):  # 0, 1, 2, 3, 4<br>
                &nbsp;&nbsp;print(i)<br>
                <br>
                for i in range(1, 6):  # 1, 2, 3, 4, 5<br>
                &nbsp;&nbsp;print(i)<br>
                <br>
                for i in range(0, 10, 2):  # 0, 2, 4, 6, 8 (step of 2)<br>
                &nbsp;&nbsp;print(i)<br>
                <br>
                # Enumerate for index and value<br>
                for index, fruit in enumerate(fruits):<br>
                &nbsp;&nbsp;print(f"{index}: {fruit}")<br>
                <br>
                # Iterating over dictionary<br>
                person = {"name": "Alice", "age": 30}<br>
                for key, value in person.items():<br>
                &nbsp;&nbsp;print(f"{key}: {value}")
                </code>
                
                <h6>3.3 While Loops - Conditional Iteration</h6>
                <p>While loops continue as long as a condition is True.</p>
                <code>
                # Basic while loop<br>
                count = 0<br>
                while count < 5:<br>
                &nbsp;&nbsp;print(count)<br>
                &nbsp;&nbsp;count += 1<br>
                <br>
                # User input validation<br>
                password = ""<br>
                while len(password) < 8:<br>
                &nbsp;&nbsp;password = input("Enter password (min 8 chars): ")<br>
                <br>
                # Break and continue<br>
                while True:<br>
                &nbsp;&nbsp;user_input = input("Enter 'quit' to exit: ")<br>
                &nbsp;&nbsp;if user_input == "quit":<br>
                &nbsp;&nbsp;&nbsp;&nbsp;break  # Exit loop<br>
                &nbsp;&nbsp;if user_input == "":<br>
                &nbsp;&nbsp;&nbsp;&nbsp;continue  # Skip to next iteration<br>
                &nbsp;&nbsp;print(f"You entered: {user_input}")
                </code>
                
                <h5>4. Functions - Reusable Code Blocks</h5>
                
                <h6>4.1 Defining and Calling Functions</h6>
                <p>Functions are reusable blocks of code that perform specific tasks.</p>
                <code>
                # Basic function<br>
                def greet():<br>
                &nbsp;&nbsp;print("Hello, World!")<br>
                <br>
                greet()  # Call the function<br>
                <br>
                # Function with parameters<br>
                def greet_person(name):<br>
                &nbsp;&nbsp;print(f"Hello, {name}!")<br>
                <br>
                greet_person("Alice")  # Hello, Alice!<br>
                <br>
                # Function with return value<br>
                def add(a, b):<br>
                &nbsp;&nbsp;return a + b<br>
                <br>
                result = add(5, 3)  # 8<br>
                <br>
                # Multiple return values<br>
                def get_user_info():<br>
                &nbsp;&nbsp;name = "Alice"<br>
                &nbsp;&nbsp;age = 30<br>
                &nbsp;&nbsp;return name, age  # Returns tuple<br>
                <br>
                user_name, user_age = get_user_info()
                </code>
                
                <h6>4.2 Default Parameters and Keyword Arguments</h6>
                <code>
                # Default parameters<br>
                def greet(name="Guest"):<br>
                &nbsp;&nbsp;print(f"Hello, {name}!")<br>
                <br>
                greet()  # Hello, Guest!<br>
                greet("Alice")  # Hello, Alice!<br>
                <br>
                # Keyword arguments<br>
                def create_profile(name, age, city="Unknown"):<br>
                &nbsp;&nbsp;return f"{name}, {age}, from {city}"<br>
                <br>
                profile1 = create_profile("Alice", 30)  # Positional<br>
                profile2 = create_profile(name="Bob", age=25, city="NYC")  # Keyword<br>
                profile3 = create_profile("Charlie", city="LA", age=28)  # Mixed
                </code>
                
                <h6>4.3 Docstrings and Function Documentation</h6>
                <code>
                def calculate_area(length, width):<br>
                    '''<br>
                    Calculate the area of a rectangle.<br>
                    <br>
                    Args:<br>
                        length (float): The length of the rectangle<br>
                        width (float): The width of the rectangle<br>
                    <br>
                    Returns:<br>
                        float: The area of the rectangle<br>
                    '''<br>
                    return length * width<br>
                <br>
                # Access docstring<br>
                print(calculate_area.__doc__)
                </code>
                
                <h5>5. File Handling - Reading and Writing Data</h5>
                
                <h6>5.1 Reading Files</h6>
                <code>
                # Reading entire file<br>
                with open("data.txt", "r") as file:<br>
                &nbsp;&nbsp;content = file.read()<br>
                &nbsp;&nbsp;print(content)<br>
                <br>
                # Reading line by line<br>
                with open("data.txt", "r") as file:<br>
                &nbsp;&nbsp;for line in file:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;print(line.strip())  # Remove newline characters<br>
                <br>
                # Reading all lines into a list<br>
                with open("data.txt", "r") as file:<br>
                &nbsp;&nbsp;lines = file.readlines()
                </code>
                
                <h6>5.2 Writing Files</h6>
                <code>
                # Writing to a file (overwrites existing content)<br>
                with open("output.txt", "w") as file:<br>
                &nbsp;&nbsp;file.write("Hello, World!\\n")<br>
                &nbsp;&nbsp;file.write("This is a new line.")<br>
                <br>
                # Appending to a file<br>
                with open("output.txt", "a") as file:<br>
                &nbsp;&nbsp;file.write("\\nAppended line")<br>
                <br>
                # Writing multiple lines<br>
                lines = ["Line 1\\n", "Line 2\\n", "Line 3\\n"]<br>
                with open("output.txt", "w") as file:<br>
                &nbsp;&nbsp;file.writelines(lines)
                </code>
                
                <h5>6. Practical Examples and Exercises</h5>
                
                <h6>Example 1: Temperature Converter</h6>
                <code>
                def celsius_to_fahrenheit(celsius):<br>
                &nbsp;&nbsp;\"\"\"Convert Celsius to Fahrenheit\"\"\"<br>
                &nbsp;&nbsp;return (celsius * 9/5) + 32<br>
                <br>
                def fahrenheit_to_celsius(fahrenheit):<br>
                &nbsp;&nbsp;\"\"\"Convert Fahrenheit to Celsius\"\"\"<br>
                &nbsp;&nbsp;return (fahrenheit - 32) * 5/9<br>
                <br>
                # Usage<br>
                temp_c = 25<br>
                temp_f = celsius_to_fahrenheit(temp_c)<br>
                print(f"{temp_c}°C = {temp_f}°F")
                </code>
                
                <h6>Example 2: Simple Calculator</h6>
                <code>
                def calculator(num1, num2, operation):<br>
                &nbsp;&nbsp;\"\"\"Perform basic arithmetic operations\"\"\"<br>
                &nbsp;&nbsp;if operation == "+":<br>
                &nbsp;&nbsp;&nbsp;&nbsp;return num1 + num2<br>
                &nbsp;&nbsp;elif operation == "-":<br>
                &nbsp;&nbsp;&nbsp;&nbsp;return num1 - num2<br>
                &nbsp;&nbsp;elif operation == "*":<br>
                &nbsp;&nbsp;&nbsp;&nbsp;return num1 * num2<br>
                &nbsp;&nbsp;elif operation == "/":<br>
                &nbsp;&nbsp;&nbsp;&nbsp;if num2 != 0:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return num1 / num2<br>
                &nbsp;&nbsp;&nbsp;&nbsp;else:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return "Error: Division by zero"<br>
                &nbsp;&nbsp;else:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;return "Invalid operation"<br>
                <br>
                result = calculator(10, 5, "+")  # 15
                </code>
                
                <h6>Example 3: Word Counter</h6>
                <code>
                def count_words(text):<br>
                &nbsp;&nbsp;\"\"\"Count word frequency in text\"\"\"<br>
                &nbsp;&nbsp;words = text.lower().split()<br>
                &nbsp;&nbsp;word_count = {}<br>
                &nbsp;&nbsp;for word in words:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;# Remove punctuation<br>
                &nbsp;&nbsp;&nbsp;&nbsp;word = word.strip('.,!?;:')<br>
                &nbsp;&nbsp;&nbsp;&nbsp;word_count[word] = word_count.get(word, 0) + 1<br>
                &nbsp;&nbsp;return word_count<br>
                <br>
                text = "Hello world! Hello Python. Python is great."<br>
                counts = count_words(text)<br>
                # {'hello': 2, 'world': 1, 'python': 2, 'is': 1, 'great': 1}
                </code>
                
                <h5>7. Best Practices and Common Pitfalls</h5>
                
                <h6>Best Practices:</h6>
                <ul>
                    <li><b>Use meaningful variable names:</b> <code>user_age</code> instead of <code>x</code></li>
                    <li><b>Follow PEP 8 style guide:</b> Python's official style guide</li>
                    <li><b>Write docstrings:</b> Document your functions</li>
                    <li><b>Use list comprehensions:</b> More Pythonic and often faster</li>
                    <li><b>Handle exceptions:</b> Use try-except blocks for error-prone code</li>
                    <li><b>Use 'with' for files:</b> Automatically closes files</li>
                </ul>
                
                <h6>Common Pitfalls:</h6>
                <ul>
                    <li><b>Mutable default arguments:</b> Don't use <code>def func(lst=[]):</code></li>
                    <li><b>Indentation errors:</b> Python uses indentation for code blocks</li>
                    <li><b>Integer division:</b> Use <code>//</code> for integer division, <code>/</code> always returns float</li>
                    <li><b>Modifying list while iterating:</b> Create a copy first</li>
                    <li><b>Not closing files:</b> Always use <code>with</code> statement</li>
                </ul>
                
                <h5>8. Next Steps in Your Python Journey</h5>
                <p>After mastering these fundamentals, you're ready to explore:</p>
                <ul>
                    <li><b>Object-Oriented Programming:</b> Classes, inheritance, polymorphism</li>
                    <li><b>Modules and Packages:</b> Organizing larger projects</li>
                    <li><b>Error Handling:</b> Advanced exception handling techniques</li>
                    <li><b>File Formats:</b> Working with JSON, CSV, XML</li>
                    <li><b>Web Development:</b> Django, Flask frameworks</li>
                    <li><b>Data Science:</b> NumPy, Pandas, Matplotlib</li>
                    <li><b>Automation:</b> Scripting and task automation</li>
                </ul>
                
                <p><b>Practice Resources:</b></p>
                <ul>
                    <li>Python.org official documentation</li>
                    <li>LeetCode, HackerRank for coding challenges</li>
                    <li>Real Python tutorials</li>
                    <li>Automate the Boring Stuff with Python (book)</li>
                </ul>
            """,
            "quiz": [
                {"question": "What is the output of print(type(5.0))?", "options": ["int", "float", "complex", "number"], "answer": 1},
                {"question": "How do you create a variable with the numeric value 5?", "options": ["x = 5", "int x = 5", "x := 5", "var x = 5"], "answer": 0},
                {"question": "Which data type is used for unique elements?", "options": ["List", "Tuple", "Set", "Dictionary"], "answer": 2},
                {"question": "What is the correct syntax to output 'Hello World' in Python?", "options": ["echo('Hello World')", "p('Hello World')", "print('Hello World')", "printf('Hello World')"], "answer": 2},
                {"question": "Which of these is NOT a valid variable name?", "options": ["my_var", "_myvar", "2myvar", "myVar"], "answer": 2},
                {"question": "How do you start a comment in Python?", "options": ["//", "/*", "#", "--"], "answer": 2},
                {"question": "What is the correct extension for Python files?", "options": [".pt", ".py", ".pyt", ".python"], "answer": 1},
                {"question": "What is the value of 10 % 3?", "options": ["1", "3", "3.33", "0"], "answer": 0},
                {"question": "Which keyword is used to create a function?", "options": ["function", "def", "create", "fun"], "answer": 1},
                {"question": "What is the output of 'hello'[0]?", "options": ["h", "e", "l", "o"], "answer": 0},
                {"question": "Which list method adds an element to the end?", "options": ["add()", "insert()", "append()", "push()"], "answer": 2},
                {"question": "Which data structure is immutable?", "options": ["List", "Dictionary", "Set", "Tuple"], "answer": 3},
                {"question": "How do you write 'Else if' in Python?", "options": ["elseif", "else if", "elif", "elsif"], "answer": 2},
                {"question": "What is the value of 2 ** 3?", "options": ["6", "8", "9", "5"], "answer": 1},
                {"question": "Which operator is used for integer division?", "options": ["/", "//", "%", "\\"], "answer": 1},
                {"question": "What does len() return for a list [1, 2, 3]?", "options": ["2", "3", "4", "Error"], "answer": 1},
                {"question": "Which method removes all items from a list?", "options": ["delete()", "remove()", "clear()", "pop()"], "answer": 2},
                {"question": "What is the output of bool(0)?", "options": ["True", "False", "None", "Error"], "answer": 1},
                {"question": "Which function converts a string to an integer?", "options": ["str()", "float()", "int()", "convert()"], "answer": 2},
                {"question": "How do you create an empty dictionary?", "options": ["{}", "[]", "()", "set()"], "answer": 0}
            ]
        },
        "intermediate": {
            "title": "Python: Object Oriented Programming",
            "introduction": "Move beyond scripts and learn how to build robust applications using classes and objects.",
            "detailed_description": "Take your Python skills to the next level by mastering Object-Oriented Programming (OOP) concepts. This module covers classes, objects, inheritance, polymorphism, and encapsulation. You will also dive into advanced functions, list comprehensions, and exception handling to write more efficient and maintainable code.",
            "key_topics": ["Classes & Objects", "Inheritance & Polymorphism", "Encapsulation & Abstraction", "Lambda Functions & Comprehensions", "Exception Handling"],
            "prerequisites": ["Basic Python knowledge (Variables, Loops, Functions)."],
            "learning_outcomes": ["Apply OOP principles to design software.", "Create and manage classes and objects.", "Use advanced Python features like list comprehensions and generators.", "Handle errors gracefully using try-except blocks."],
            "estimated_duration": "5 Weeks (4-6 hours/week)",
            "content": """
                <h5>1. Object-Oriented Programming (OOP)</h5>
                <p>OOP is a programming paradigm that organizes code around "objects" - instances of classes that bundle data (attributes) and behavior (methods) together.</p>
                <ul>
                    <li><b>Classes & Objects:</b> A class is a blueprint; an object is an instance. <code>class Dog: pass</code> then <code>my_dog = Dog()</code></li>
                    <li><b>The __init__ Constructor:</b> Special method called when creating an object. <code>def __init__(self, name): self.name = name</code></li>
                    <li><b>Inheritance:</b> Child classes inherit attributes and methods from parent classes. Promotes code reuse.</li>
                    <li><b>Encapsulation:</b> Bundle data with methods that operate on it. Use <code>__private</code> attributes for data hiding.</li>
                    <li><b>Polymorphism:</b> Different classes can have methods with the same name but different implementations.</li>
                </ul>
                <p><b>Example:</b></p>
                <code>
                class Animal:<br>
                &nbsp;&nbsp;def __init__(self, name):<br>
                &nbsp;&nbsp;&nbsp;&nbsp;self.name = name<br>
                &nbsp;&nbsp;def speak(self):<br>
                &nbsp;&nbsp;&nbsp;&nbsp;pass<br>
                <br>
                class Dog(Animal):<br>
                &nbsp;&nbsp;def speak(self):<br>
                &nbsp;&nbsp;&nbsp;&nbsp;return f"{self.name} says Woof!"
                </code>
                
                <h5>2. Advanced Functions & Comprehensions</h5>
                <p>Python provides powerful tools for writing concise, expressive code.</p>
                <ul>
                    <li><b>Lambda Functions:</b> Anonymous, single-expression functions. <code>square = lambda x: x**2</code></li>
                    <li><b>List Comprehensions:</b> Create lists in one line. <code>[x*2 for x in range(5) if x % 2 == 0]</code> → <code>[0, 4, 8]</code></li>
                    <li><b>Dict/Set Comprehensions:</b> Similar syntax for dictionaries and sets.</li>
                    <li><b>*args:</b> Accept variable number of positional arguments as a tuple.</li>
                    <li><b>**kwargs:</b> Accept variable number of keyword arguments as a dictionary.</li>
                    <li><b>Map, Filter, Reduce:</b> Functional programming tools for data transformation.</li>
                </ul>
                
                <h5>3. Exception Handling</h5>
                <p>Handle errors gracefully to prevent program crashes and provide meaningful feedback.</p>
                <ul>
                    <li><b>try:</b> Code that might raise an exception.</li>
                    <li><b>except:</b> Code to run if an exception occurs. Can catch specific exceptions.</li>
                    <li><b>else:</b> Runs if no exception was raised.</li>
                    <li><b>finally:</b> Always executes, regardless of exceptions (cleanup code).</li>
                    <li><b>raise:</b> Manually trigger an exception. <code>raise ValueError("Invalid input")</code></li>
                </ul>
                <p><b>Best Practice:</b> Catch specific exceptions rather than using bare <code>except:</code></p>
            """,
            "quiz": [
                {"question": "What is the primary purpose of '__init__' in a class?", "options": ["To destroy an object", "To initialize object attributes", "To create a global variable", "To define a static method"], "answer": 1},
                {"question": "Which keyword is used for inheritance in Python?", "options": ["extends", "inherits", "Parenthesis after class name", "base"], "answer": 2},
                {"question": "What does '*' in *args represent?", "options": ["A pointer", "Dynamic number of positional arguments", "Keyword arguments", "A required argument"], "answer": 1},
                {"question": "How do you handle multiple exceptions in one block?", "options": ["except (Error1, Error2):", "except Error1 or Error2:", "except Error1, Error2:", "catch Error1, Error2:"], "answer": 0},
                {"question": "What is the output of [x*2 for x in range(3)]?", "options": ["[0, 2, 4]", "[2, 4, 6]", "[0, 1, 2]", "Error"], "answer": 0},
                {"question": "Which block always executes in a try-except statement?", "options": ["else", "except", "finally", "try"], "answer": 2},
                {"question": "What is 'self' in a method?", "options": ["A keyword", "The first argument representing the class instance", "A global variable", "The method name"], "answer": 1},
                {"question": "What does a decorator do?", "options": ["Deletes a function", "Modifies behavior of a function/class", "Changes the variable type", "Is just a comment"], "answer": 1},
                {"question": "Which function allows you to call a method of the parent class?", "options": ["base()", "this()", "super()", "parent()"], "answer": 2},
                {"question": "What is a lambda function?", "options": ["A function that returns nothing", "An anonymous one-line function", "A recursive function", "A built-in function like print"], "answer": 1},
                {"question": "How do you define a private attribute in a class?", "options": ["Using 'private'", "Using '__' prefix", "Using '@'", "Using '!'"], "answer": 1},
                {"question": "Which method is called when an object is used as a string?", "options": ["__string__", "__str__", "__repr__", "__print__"], "answer": 1},
                {"question": "What is polymorphism?", "options": ["Having many fields", "Ability to take many forms", "Hiding data", "Copying classes"], "answer": 1},
                {"question": "What is a class attribute?", "options": ["A variable unique to each instance", "A variable shared by all instances", "A method", "A private variable"], "answer": 1},
                {"question": "How do you check if an object is an instance of a class?", "options": ["is_instance()", "instanceof()", "isinstance()", "type() == class"], "answer": 2},
                {"question": "What does the 'pass' keyword do?", "options": ["Stops the program", "Does nothing (null operation)", "Skips the current loop", "Exits the function"], "answer": 1},
                {"question": "What is an abstract class?", "options": ["A class with no methods", "A class that cannot be instantiated", "A class with all private methods", "A class with only static methods"], "answer": 1},
                {"question": "Which of these is used to raise an exception manually?", "options": ["throw", "raise", "error", "except"], "answer": 1},
                {"question": "What is a generator?", "options": ["A tool to generate documentation", "A function that returns an iterator", "A random number generator", "A list creator"], "answer": 1},
                {"question": "What is the use of the '@property' decorator?", "options": ["To make a method private", "To define a getter for a class attribute", "To speed up execution", "To define a class method"], "answer": 1}
            ]
        },
        "advance": {
            "title": "Python: Advanced Mastery",
            "introduction": "Master high-performance Python programming, memory management, and meta-programming techniques.",
            "detailed_description": "Become a Python expert by exploring advanced topics such as decorators, metaprogramming, concurrency, and memory management. This course bridges the gap between a proficient Python developer and an expert capable of building high-performance, scalable applications.",
            "key_topics": ["Decorators & Metaclasses", "Concurrency (Threading, Multiprocessing, Asyncio)", "Memory Management & Garbage Collection", "Context Managers", "Optimization Techniques"],
            "prerequisites": ["Strong understanding of Python OOP and functional programming."],
            "learning_outcomes": ["Implement decorators and metaclasses for code enhancement.", "Write concurrent code using asyncio and threading.", "Optimize Python application performance and memory usage.", "Understand the Global Interpreter Lock (GIL) and how to bypass it."],
            "estimated_duration": "6 Weeks (5-7 hours/week)",
            "content": """
                <h5>1. Decorators & Metaprogramming</h5>
                <p>Decorators allow you to wrap another function to extend its behavior. Metaprogramming involves writing code that manipulates other code.</p>
                <ul>
                    <li><b>Function Decorators:</b> <code>@timer</code></li>
                    <li><b>Class Decorators:</b> Modifying class behavior.</li>
                    <li><b>Metaclasses:</b> Use <code>type</code> or inherit from <code>type</code> to control class creation.</li>
                </ul>
                
                <h5>2. Concurrency & Parallelism</h5>
                <p>Understand how Python handles multiple tasks simultaneously.</p>
                <ul>
                    <li><b>GIL:</b> The Global Interpreter Lock limits execution to one thread at a time for bytecode.</li>
                    <li><b>Multithreading:</b> Best for I/O-bound tasks.</li>
                    <li><b>Multiprocessing:</b> Best for CPU-bound tasks (bypasses GIL).</li>
                    <li><b>Asyncio:</b> Single-threaded concurrency using coroutines.</li>
                </ul>
                
                <h5>3. Memory Management & Optimization</h5>
                <p>How Python manages resources under the hood.</p>
                <ul>
                    <li><b>Garbage Collection:</b> Reference counting and generational GC.</li>
                    <li><b>__slots__:</b> Reduce memory footprint of objects.</li>
                    <li><b>Context Managers:</b> The <code>with</code> statement for resource safety.</li>
                </ul>
            """,
            "quiz": [
                {"question": "What is the Global Interpreter Lock (GIL)?", "options": ["A tool for database locking", "A mechanism that prevents multiple native threads from executing Python bytecodes at once", "A security feature for web apps", "A memory management tool"], "answer": 1},
                {"question": "Which module is used for true parallelism in Python?", "options": ["threading", "asyncio", "multiprocessing", "concurrent.futures"], "answer": 2},
                {"question": "What does 'yield' do in a function?", "options": ["Stops the function", "Turns it into a generator", "Returns a list", "Deletes the function"], "answer": 1},
                {"question": "How do you create a metaclass?", "options": ["Inherit from object", "Inherit from type", "Use @metaclass", "Define __meta__"], "answer": 1},
                {"question": "What is the purpose of '__slots__'?", "options": ["To speed up execution", "To restrict attribute creation and save memory", "To define private methods", "To handle exceptions"], "answer": 1},
                {"question": "Which garbage collection method does Python primarily use?", "options": ["Mark and Sweep", "Reference Counting", "Tracing", "Stop-the-world"], "answer": 1},
                {"question": "What is a closure?", "options": ["A way to close files", "A function object that remembers values in enclosing scopes", "A method that deletes instances", "A type of loop"], "answer": 1},
                {"question": "What does the '@functools.wraps' decorator do?", "options": ["Speeds up functions", "Preserves original function metadata", "Handles errors", "Automatically logs calls"], "answer": 1},
                {"question": "What is 'monkey patching'?", "options": ["Debugging code", "Dynamic replacement of attributes at runtime", "Using animals in code", "A security optimization"], "answer": 1},
                {"question": "Which method is used to implement a Context Manager?", "options": ["__start__ / __stop__", "__enter__ / __exit__", "__open__ / __close__", "__init__ / __del__"], "answer": 1},
                {"question": "What is the difference between '__str__' and '__repr__'?", "options": ["No difference", "__str__ is for users, __repr__ is for developers/debugging", "__str__ is faster", "__repr__ is for strings only"], "answer": 1},
                {"question": "What is an 'await' keyword used for?", "options": ["To pause a loop", "To wait for a coroutine to complete", "To delay thread execution", "To handle timeouts"], "answer": 1},
                {"question": "What is 'Method Resolution Order' (MRO)?", "options": ["The speed of methods", "The order in which Python looks for a method in a class hierarchy", "The memory address of methods", "The number of arguments in a method"], "answer": 1},
                {"question": "Which built-in function is used to create a class dynamically?", "options": ["class()", "type()", "create()", "object()"], "answer": 1},
                {"question": "What is a weak reference (weakref)?", "options": ["A reference that doesn't prevent garbage collection", "A broken link", "A private variable", "A reference to a small object"], "answer": 0},
                {"question": "What does 'asyncio.gather' do?", "options": ["Starts multiple threads", "Runs multiple coroutines concurrently and waits for them", "Deletes coroutines", "Sorts data"], "answer": 1},
                {"question": "What is a 'coroutine'?", "options": ["A small function", "A function that can be suspended and resumed", "A recursive loop", "A type of constant"], "answer": 1},
                {"question": "What is 'pickling' in Python?", "options": ["Storing data in a database", "Serializing and de-serializing objects", "Optimizing code", "Cleaning a list"], "answer": 1},
                {"question": "What is the purpose of the 'nonlocal' keyword?", "options": ["To define global variables", "To work with variables in the nearest enclosing scope", "To speed up local access", "To import external modules"], "answer": 1},
                {"question": "What is 'duck typing'?", "options": ["Typing with birds", "Checking types at runtime", "Determining if an object can perform an action regardless of its class", "Using sound in code"], "answer": 2}
            ]
        }
    },
    "django": {
        "beginner": {
            "title": "Django: MVT & Models",
            "introduction": "Set up your first project, understand the Model-View-Template architecture, create database schemas, and handle basic URL routing.",
            "detailed_description": "Learn the fundamentals of Django, a high-level Python web framework that encourages rapid development and clean, pragmatic design. You will understand the Model-View-Template (MVT) architecture, how to define data models, and how to create views and templates to display your data. This course is perfect for building your first dynamic website.",
            "key_topics": ["Django Installation & Setup", "MVT Architecture", "Models & Database Migrations", "URL Routing & Views", "Django Templates"],
            "prerequisites": ["Basic Python knowledge (Functions, Classes)."],
            "learning_outcomes": ["Set up a Django development environment.", "Create Django projects and apps.", "Define database schema using Django Models.", "Build dynamic web pages using Views and Templates."],
            "estimated_duration": "4 Weeks (4-6 hours/week)",
            "content": """
                <h5>1. MVT Architecture & Project Structure</h5>
                <p>Django follows the <b>Model-View-Template (MVT)</b> pattern, a slightly different approach than the traditional MVC (Model-View-Controller) architecture. In Django, the framework itself acts as the 'Controller'.</p>
                <ul>
                    <li><b>Model:</b> The Data Layer. It defines your data structure as Python classes and maps them to database tables using an ORM (Object-Relational Mapper).</li>
                    <li><b>View:</b> The Logic Layer. It receives HTTP requests, interacts with the Model to fetch/save data, and chooses a Template to render.</li>
                    <li><b>Template:</b> The Presentation Layer. It uses the Django Template Language (DTL) to dynamically generate HTML and present data to the user.</li>
                </ul>
                <p><b>Core Files:</b></p>
                <ul>
                    <li><code>settings.py</code>: Manages project configuration (database, apps, security, middleware).</li>
                    <li><code>urls.py</code>: The project's 'routing table' that maps URLs to view functions.</li>
                    <li><code>manage.py</code>: A command-line utility for administrative tasks like starting the server or creating users.</li>
                    <li><code>wsgi.py/asgi.py</code>: Entry points for web servers to serve your project.</li>
                </ul>
                
                <h5>2. Models & Migrations</h5>
                <p>Models are the "Source of Truth" for your application's data. Each model corresponds to a single database table.</p>
                <ul>
                    <li><b>Fields:</b>
                        <ul>
                            <li><code>CharField</code>: For short text (requires <code>max_length</code>).</li>
                            <li><code>TextField</code>: For large blocks of text.</li>
                            <li><code>IntegerField</code> / <code>FloatField</code>: For numbers.</li>
                            <li><code>DateTimeField</code>: For timestamps (use <code>auto_now_add=True</code> for creation time).</li>
                            <li><code>ForeignKey</code>: For One-to-Many relationships.</li>
                            <li><code>ManyToManyField</code>: For Many-to-Many relationships.</li>
                        </ul>
                    </li>
                    <li><b>The Workflow:</b>
                        <ol>
                            <li>Define or modify a model in <code>models.py</code>.</li>
                            <li>Run <code>python manage.py makemigrations</code> to generate migration files (blueprints).</li>
                            <li>Run <code>python manage.py migrate</code> to apply those changes to your actual database.</li>
                        </ol>
                    </li>
                    <li><b>Primary Keys:</b> By default, Django automatically adds an <code>id</code> field as an auto-incrementing integer primary key.</li>
                </ul>
                
                <h5>3. Views & URL Routing</h5>
                <p>The URLconf (URL Configuration) acts as the bridge between a URL and the view that handles it.</p>
                <ul>
                    <li><b>Map Logic:</b> <code>from django.urls import path</code> is used to define paths in <code>urls.py</code>.</li>
                    <li><b>Example:</b> <code>path('home/', views.home_view, name='home')</code>.
                        <ul>
                            <li>The <code>name</code> attribute allows you to perform 'reverse URL matching' in templates (e.g., <code>{% url 'home' %}</code>) and code.</li>
                        </ul>
                    </li>
                    <li><b>View Parameters:</b> Views always take a <code>request</code> object as the first argument and must return an <code>HttpResponse</code> (or a subclass like <code>JsonResponse</code>).</li>
                    <li><b>Dynamic URLs:</b> Capture values from URLs using angle brackets, e.g., <code>path('post/&lt;int:id&gt;/', views.post_detail)</code>.</li>
                </ul>

                <h5>4. Templates</h5>
                <p>Django's template language allows you to generate dynamic HTML.</p>
                <ul>
                    <li><b>Variables:</b> Output data using double braces: <code>{{ variable_name }}</code>.</li>
                    <li><b>Tags:</b> Logic is handled with tags: <code>{% if user.is_authenticated %}</code> or <code>{% for item in list %}</code>.</li>
                    <li><b>Filters:</b> Transform values: <code>{{ value|title }}</code> or <code>{{ date|date:"Y-m-d" }}</code>.</li>
                </ul>
            """,
            "quiz": [
                {"question": "What is the primary role of 'Model' in Django MVT?", "options": ["Handle User Interface", "Define data structure and data access", "Route URLs", "Display animations"], "answer": 1},
                {"question": "Which command is used to create migration files?", "options": ["python manage.py migrate", "python manage.py makemigrations", "python manage.py build", "python manage.py create_db"], "answer": 1},
                {"question": "Where do you configure database settings in a Django project?", "options": ["models.py", "views.py", "settings.py", "urls.py"], "answer": 2},
                {"question": "What is 'Django Template Language' (DTL) used for?", "options": ["Database queries", "Styling CSS", "Dynamic HTML generation", "Server configuration"], "answer": 2},
                {"question": "Which file handles project-wide URL routing?", "options": ["views.py", "models.py", "urls.py", "admin.py"], "answer": 2},
                {"question": "How do you start the local development server?", "options": ["python manage.py start", "python manage.py runserver", "python manage.py host", "django-admin start"], "answer": 1},
                {"question": "What does a View usually return?", "options": ["A JSON object only", "An HttpResponse or exception", "A Python list", "None"], "answer": 1},
                {"question": "Which field type is suitable for storing a person's name?", "options": ["IntegerField", "CharField", "BooleanField", "ImageField"], "answer": 1},
                {"question": "What is the Purpose of 'manage.py'?", "options": ["To store secrets", "A command-line utility for administrative tasks", "To write CSS", "To handle database migrations only"], "answer": 1},
                {"question": "What is a 'slug' in Django?", "options": ["A slow database query", "A URL-friendly short label for an item", "A type of view", "A template tag"], "answer": 1},
                {"question": "Which decorator is used to restrict a view to logged-in users?", "options": ["@login_required", "@user_only", "@auth", "@check_status"], "answer": 0},
                {"question": "What is the Django Admin interface?", "options": ["A tool for users to chat", "An automatically generated UI for model management", "A database engine", "A CSS framework"], "answer": 1},
                {"question": "How do you display a variable 'name' in a Django template?", "options": ["[name]", "{name}", "{{ name }}", "<name>"], "answer": 2},
                {"question": "What is the purpose of 'INSTALLED_APPS' in settings.py?", "options": ["To list apps used in the project", "To install software on the OS", "To list Python versions", "To store user passwords"], "answer": 0},
                {"question": "Which command applies migrations to the database?", "options": ["makemigrations", "migrate", "apply", "update"], "answer": 1},
                {"question": "What is a QuerySet?", "options": ["A list of SQL statements", "A collection of objects from the database", "A type of form", "A dictionary of settings"], "answer": 1},
                {"question": "What does 'CSRF' stand for?", "options": ["Cross-Site Request Forgery", "Central Secure Response File", "Core System Reset Function", "Code Style Review Form"], "answer": 0},
                {"question": "Which tag is used for template inheritance?", "options": ["{% include %}", "{% extends %}", "{% block %}", "{% base %}"], "answer": 1},
                {"question": "How do you create a new Django app?", "options": ["django-admin startproject", "python manage.py startapp", "python manage.py createapp", "new-app django"], "answer": 1},
                {"question": "What is the default primary key created by Django for a model?", "options": ["uid", "id", "pk_id", "entry_id"], "answer": 1}
            ]
        },
        "intermediate": {
            "title": "Django: Generic Views & Auth",
            "introduction": "Streamline code with Class-Based Views, implement robust user authentication systems, and work with Django's built-in Admin interface.",
            "detailed_description": "Enhance your Django applications by leveraging Generic Class-Based Views (CBVs) for efficient code reuse. This module also covers the implementation of a secure user authentication system (login, logout, registration) and how to customize the powerful Django Admin interface.",
            "key_topics": ["Class-Based Views (ListView, DetailView, CreateView)", "User Authentication (Login, Logout)", "Django Forms & Validation", "Admin Interface Customization", "Context Processors"],
            "prerequisites": ["Basic knowledge of Django MVT and Models."],
            "learning_outcomes": ["Use Generic Class-Based Views to simplify view logic.", "Implement secure user authentication and permissions.", "Create and validate forms using Django Forms.", "Customize the Django Admin panel."],
            "estimated_duration": "5 Weeks (5-7 hours/week)",
            "content": """
                <h5>1. Generic Class-Based Views (CBVs)</h5>
                <p>CBVs allow you to handle common patterns (listing, detailed view, editing) with minimal code.</p>
                <ul>
                    <li><code>ListView</code>: Display a list of objects.</li>
                    <li><code>DetailView</code>: Display a single object.</li>
                    <li><code>CreateView / UpdateView / DeleteView</code>: Form handling for CRUD.</li>
                </ul>
                
                <h5>2. Authentication & Permissions</h5>
                <p>Django includes a built-in authentication system to manage users, groups, and permissions.</p>
                <ul>
                    <li><b>User model:</b> The core of the auth system.</li>
                    <li><b>LoginView/LogoutView:</b> Built-in views for session management.</li>
                    <li><b>Decorators:</b> <code>@login_required</code> and <code>PermissionRequiredMixin</code>.</li>
                </ul>
                
                <h5>3. Forms & Validation</h5>
                <p>Django Forms handle HTML generation and data validation.</p>
                <ul>
                    <li><b>Form:</b> Standard form class.</li>
                    <li><b>ModelForm:</b> Automatically creates a form from a model.</li>
                </ul>
            """,
            "quiz": [
                {"question": "What is the primary benefit of Class-Based Views (CBVs)?", "options": ["They are faster than FBVs", "They promote code reuse through mixins and inheritance", "They don't require URL routing", "They only work with JSON"], "answer": 1},
                {"question": "Which generic view is used to display a list of database records?", "options": ["DetailView", "ListView", "CreateView", "TemplateView"], "answer": 1},
                {"question": "How do you specify the model for a generic ListView?", "options": ["data = MyModel", "model = MyModel", "source = MyModel", "db = MyModel"], "answer": 1},
                {"question": "Which Mixin is used to restrict a CBV to logged-in users?", "options": ["LoginRequiredMixin", "AuthMixin", "UserMixin", "AccessMixin"], "answer": 0},
                {"question": "What does 'form.is_valid()' do?", "options": ["Cleans the database", "Checks if submitted data matches field requirements", "Saves the form to the DB", "Deletes redundant data"], "answer": 1},
                {"question": "Which class is used to create a form directly from a Model?", "options": ["BasicForm", "ModelForm", "DataForm", "AutoForm"], "answer": 1},
                {"question": "What is the purpose of 'get_context_data' in a CBV?", "options": ["To save the model", "To add extra variables to the template context", "To handle POST requests", "To define the URL"], "answer": 1},
                {"question": "Which view is used to display a single object's details?", "options": ["ListView", "SingleView", "DetailView", "ObjectView"], "answer": 2},
                {"question": "Where are the default authentication views located?", "options": ["django.contrib.auth.views", "django.auth", "django.urls", "django.views"], "answer": 0},
                {"question": "What is 'cleansed data' in a Django form?", "options": ["JSON data", "Validated and converted data in 'form.cleaned_data'", "Data from a fresh database", "Compressed data"], "answer": 1},
                {"question": "How do you override the template name in a CBV?", "options": ["template = 'name.html'", "template_name = 'name.html'", "html = 'name.html'", "path = 'name.html'"], "answer": 1},
                {"question": "What does a 'slug' help with in DetailViews?", "options": ["Speeds up the DB", "Provides human-readable URLs for better SEO", "Hides user IDs", "Handles file uploads"], "answer": 1},
                {"question": "Which method handles GET requests in a generic view?", "options": ["do_get()", "get()", "on_load()", "fetch()"], "answer": 1},
                {"question": "What is the Purpose of 'success_url' in CreateView?", "options": ["To show an error", "To redirect after a successful form submission", "To link to a CSS file", "To store the DB path"], "answer": 1},
                {"question": "How do you add a custom validator to a form field?", "options": ["By defining a 'check_field' method", "By defining a 'clean_fieldname' method", "Using '@validate'", "In settings.py"], "answer": 1},
                {"question": "What is a 'Mixin' in Django?", "options": ["A type of database", "A class that provides specific functionality to be inherited", "A template tag", "A javascript library"], "answer": 1},
                {"question": "Which of these is a built-in Django permission?", "options": ["can_edit", "add_modelname", "edit_all", "super_user"], "answer": 1},
                {"question": "What is the default context name for the object list in ListView?", "options": ["items", "list", "object_list", "data"], "answer": 2},
                {"question": "How do you access the current user in a template?", "options": ["{{ user }}", "{{ request.user }}", "{{ current_user }}", "{user}"], "answer": 1},
                {"question": "What is the difference between 'form.save()' and 'form.save(commit=False)'?", "options": ["No difference", "commit=False creates an object instance without saving it to the DB", "commit=False deletes the object", "commit=False is faster"], "answer": 1}
            ]
        },
        "advance": {
            "title": "Django: DRF & Custom Middleware",
            "introduction": "Architect RESTful APIs with Django Rest Framework, write custom middleware for security, and optimize query performance with select_related.",
            "detailed_description": "Master the art of building scalable APIs with Django REST Framework (DRF). This advanced course delves into serialization, viewsets, and routers. You will also learn about performance optimization techniques like `select_related` and `prefetch_related`, as well as how to write custom middleware for advanced request processing.",
            "key_topics": ["Django REST Framework (Serializers, ViewSets)", "API Authentication & Permissions", "Query Optimization (select_related, prefetch_related)", "Custom Middleware", "Signals & Caching"],
            "prerequisites": ["Solid understanding of Django Views, Models, and Forms."],
            "learning_outcomes": ["Build robust RESTful APIs using DRF.", "Optimize database queries for high performance.", "Implement custom middleware for request/response processing.", "Use Signals to decouple application logic."],
            "estimated_duration": "6 Weeks (6-8 hours/week)",
            "content": """
                <h5>1. Django REST Framework (DRF)</h5>
                <p>DRF is a powerful toolkit for building Web APIs.</p>
                <ul>
                    <li><b>Serializers:</b> Convert complex data to JSON.</li>
                    <li><b>ViewSets & Routers:</b> Automated URL routing for APIs.</li>
                    <li><b>Permissions:</b> <code>IsAuthenticated</code>, <code>IsAdminUser</code>, or custom.</li>
                </ul>
                
                <h5>2. Query Optimization & Scaling</h5>
                <p>Handling large datasets efficiently.</p>
                <ul>
                    <li><code>select_related</code>: SQL JOIN for ForeignKey/OneToOne.</li>
                    <li><code>prefetch_related</code>: Separate lookup for ManyToMany.</li>
                    <li><code>bulk_create</code> / <code>bulk_update</code>: Efficient batch operations.</li>
                </ul>
                
                <h5>3. Advanced Backend Patterns</h5>
                <ul>
                    <li><b>Middleware:</b> Processing requests globally.</li>
                    <li><b>Signals:</b> Decoupled code execution on model events.</li>
                    <li><b>Custom Managers:</b> Custom QuerySet logic.</li>
                </ul>
            """,
            "quiz": [
                {"question": "How does 'select_related' optimize queries?", "options": ["By caching results", "By performing a SQL JOIN and reducing hits", "By compressing the DB", "By using a separate thread"], "answer": 1},
                {"question": "What is the N+1 problem in Django?", "options": ["A math error", "Making N additional queries for related objects in a loop", "A security vulnerability", "A memory leak"], "answer": 1},
                {"question": "Which DRF component converts model instances to JSON?", "options": ["Viewset", "Router", "Serializer", "Renderer"], "answer": 2},
                {"question": "What does 'prefetch_related' do differently than 'select_related'?", "options": ["It is slower", "It performs a separate query and joins in Python (for M2M)", "It only works with PostgreSQL", "It deletes old data"], "answer": 1},
                {"question": "How do you create a custom Django Middleware?", "options": ["By inheriting from 'BaseMiddleware'", "Defining a class with '__call__' that accepts 'get_response'", "Adding a line to urls.py", "In the admin panel"], "answer": 1},
                {"question": "What is a Django Signal?", "options": ["A way to send emails", "A mechanism that allows senders to notify receivers of actions", "A type of URL", "A hardware alert"], "answer": 1},
                {"question": "Which decorator is used to make a function an API view in DRF?", "options": ["@api_view", "@rest_view", "@json_only", "@viewset"], "answer": 0},
                {"question": "What is 'django-debug-toolbar' used for?", "options": ["Editing code", "Analyzing SQL queries and performance in development", "Deployment", "Testing front-end"], "answer": 1},
                {"question": "How do you perform a raw SQL query in Django?", "options": ["MyModel.objects.sql()", "MyModel.objects.raw('SELECT...')", "db.execute()", "Using os.system"], "answer": 1},
                {"question": "What is the purpose of 'F expressions'?", "options": ["To format strings", "To perform atomic database operations without loading into memory", "To filter data", "To file reports"], "answer": 1},
                {"question": "What does '@transaction.atomic' do?", "options": ["Speeds up code", "Ensures a block of code is handled as a single DB transaction", "Deletes variables", "Generates random numbers"], "answer": 1},
                {"question": "Which DRF class handles both GET (list) and POST (create) automatically?", "options": ["ModelViewSet", "APIView", "GenericAPIView", "DataView"], "answer": 0},
                {"question": "What is the 'Q' object used for?", "options": ["Quantity tracking", "Complex database queries (OR, NOT, AND)", "Quoting text", "Queuing tasks"], "answer": 1},
                {"question": "How do you add a custom method to a Model Manager?", "options": ["In views.py", "By creating a class inheriting from 'models.Manager'", "In templates", "Using JavaScript"], "answer": 1},
                {"question": "What is the benefit of using 'db_index=True' on a model field?", "options": ["Saves disk space", "Speeds up lookups on that field", "Makes the field private", "Validates emails"], "answer": 1},
                {"question": "Which signal is fired AFTER a model is saved?", "options": ["pre_save", "post_save", "on_commit", "save_done"], "answer": 1},
                {"question": "What is 'Token Authentication' in DRF?", "options": ["Using a password", "A simple auth scheme using a unique string token", "Using a physical key", "No authentication"], "answer": 1},
                {"question": "How do you implement caching for a single view?", "options": ["@cache_page(timeout)", "@store_data", "@save", "In settings.py"], "answer": 0},
                {"question": "What is 'aggregate' used for in QuerySets?", "options": ["Filtering data", "Calculating values like Sum, Avg, Count over a QuerySet", "Combining strings", "Sorting"], "answer": 1},
                {"question": "Which method is used to return only specific fields from a QuerySet as dictionaries?", "options": ["only()", "values()", "defer()", "pick()"], "answer": 1}
            ]
        }
    },
    "aws": {
        "beginner": {
            "title": "AWS: EC2, S3, IAM",
            "introduction": "Deploy virtual servers (EC2), manage cloud storage (S3), and implement granular access control with IAM policies.",
            "detailed_description": "Start your cloud journey with Amazon Web Services (AWS). This course introduces the core building blocks of the cloud: Compute (EC2), Storage (S3), and Security (IAM). You will learn how to launch and manage virtual servers, store and retrieve data securely, and manage user access permissions.",
            "key_topics": ["Cloud Computing Concepts", "EC2 Instances & Elasticity", "S3 Storage Classes & Security", "IAM Users, Groups, & Roles", "AWS Management Console"],
            "prerequisites": ["Basic understanding of IT infrastructure concepts."],
            "learning_outcomes": ["Understand the global infrastructure of AWS.", "Launch and configure EC2 instances.", "Host static websites on S3.", "Secure AWS resources using IAM policies."],
            "estimated_duration": "4 Weeks (3-5 hours/week)",
            "content": """
                <h5>1. What is Cloud Computing?</h5>
                <p>Cloud computing is the on-demand delivery of IT resources over the internet with pay-as-you-go pricing.</p>
                <ul>
                    <li><b>Agility:</b> Quickly switch resources as needed.</li>
                    <li><b>Elasticity:</b> Scale up or down automatically.</li>
                    <li><b>Cost Savings:</b> Trade capital expense for variable expense.</li>
                </ul>
                
                <h5>2. Core Compute & Storage</h5>
                <ul>
                    <li><b>EC2 (Elastic Compute Cloud):</b> Rentable virtual servers to run applications.</li>
                    <li><b>S3 (Simple Storage Service):</b> Object storage used to store and protect any amount of data.</li>
                </ul>
                
                <h5>3. Global Infrastructure & IAM</h5>
                <ul>
                    <li><b>Regions & AZs:</b> AWS is hosted in multiple locations worldwide (Regions) which contain isolated data centers (Availability Zones).</li>
                    <li><b>IAM (Identity & Access Management):</b> Securely manage access to AWS services (Users, Groups, Roles, Policies).</li>
                </ul>
            """,
            "quiz": [
                {"question": "What does 'S3' stand for?", "options": ["Storage System Service", "Simple Storage Service", "Secure Storage Solution", "Server Storage System"], "answer": 1},
                {"question": "What is an EC2 instance?", "options": ["A types of storage", "A virtual server in the cloud", "A network cable", "A database table"], "answer": 1},
                {"question": "Which AWS service is used for managing user permissions?", "options": ["S3", "IAM", "EC2", "RDS"], "answer": 1},
                {"question": "What is an Availability Zone (AZ)?", "options": ["A country", "One or more discrete data centers with redundant power, networking, and connectivity", "A laptop", "A type of software"], "answer": 1},
                {"question": "What does 'Pay-as-you-go' pricing mean?", "options": ["Pay a fixed monthly fee", "Pay only for what you use", "Pay for the year upfront", "Pay per developer"], "answer": 1},
                {"question": "What is 'Elasticity' in cloud computing?", "options": ["The ability to stretch cables", "The ability to scale resources up or down naturally based on demand", "Making the UI flexible", "Connecting to multiple clouds"], "answer": 1},
                {"question": "Which S3 bucket name is valid?", "options": ["my bucket", "my_bucket", "my-bucket-unique-123", "MyBucket"], "answer": 2},
                {"question": "What is the purpose of an IAM Role?", "options": ["To give a user a title", "To grant temporary permissions to services or users", "To delete accounts", "To set up a VPN"], "answer": 1},
                {"question": "What is 'Cloud Computing'?", "options": ["Computing in a rainy day", "On-demand delivery of IT resources via the internet", "A type of weather forecast", "Downloading files"], "answer": 1},
                {"question": "What is an AWS Region?", "options": ["A single data center", "A physical location in the world where AWS has multiple Availability Zones", "A government office", "A continent"], "answer": 1},
                {"question": "Which of these is a global service (not region-specific)?", "options": ["EC2", "S3", "IAM", "Lambda"], "answer": 2},
                {"question": "How do you access the AWS Management Console?", "options": ["Via a mobile app only", "Via a web browser", "Via a physical terminal at Amazon", "Via SSH only"], "answer": 1},
                {"question": "What is an IAM Policy?", "options": ["A legal document", "A JSON document that defines permissions", "A user's password", "A type of insurance"], "answer": 1},
                {"question": "What is the benefit of S3 durability?", "options": ["Files are deleted automatically", "It is designed for 99.999999999% (11 9's) of durability to prevent data loss", "It is very cheap", "It is very fast"], "answer": 1},
                {"question": "Which command-line tool is used to interact with AWS services?", "options": ["aws-cli", "bash", "git", "npm"], "answer": 0},
                {"question": "What is 'Shared Responsibility Model'?", "options": ["Amazon does everything", "Amazon is responsible for security OF the cloud; customers are responsible for security IN the cloud", "Customers do everything", "Nobody is responsible"], "answer": 1},
                {"question": "What is a 'Root User'?", "options": ["A person who likes trees", "The single user identity with complete access to all AWS services and resources in an account", "A low-level user", "A developer"], "answer": 1},
                {"question": "Which service is best for block storage for EC2?", "options": ["S3", "EBS (Elastic Block Store)", "Glacier", "IAM"], "answer": 1},
                {"question": "What is 'Agility' in the cloud?", "options": ["Running fast", "Reduced time to deliver new applications", "Using many servers", "Moving data often"], "answer": 1},
                {"question": "What is the purpose of a Security Group?", "options": ["To hire guards", "A virtual firewall for your EC2 instances to control incoming and outgoing traffic", "To encrypt files", "To manage user logins"], "answer": 1}
            ]
        },
        "intermediate": {
            "title": "AWS: Lambda & DynamoDB",
            "introduction": "Build event-driven serverless applications with AWS Lambda and integrate with highly scalable NoSQL DynamoDB tables.",
            "detailed_description": "Explore the power of serverless computing with AWS Lambda and fully managed databases like DynamoDB and RDS. This course focuses on building scalable, event-driven applications without managing servers. You will also learn about networking fundamentals within the VPC.",
            "key_topics": ["AWS Lambda & Serverless Functions", "DynamoDB (NoSQL) Basics", "RDS (Relational Database Service)", "VPC Networking (Subnets, Gateways)", "CloudWatch Monitoring"],
            "prerequisites": ["Basic AWS knowledge (EC2, S3, IAM)."],
            "learning_outcomes": ["Create and deploy Lambda functions.", "Design and query DynamoDB tables.", "Set up a secure VPC environment.", "Monitor application performance using CloudWatch."],
            "estimated_duration": "5 Weeks (4-6 hours/week)",
            "content": """
                <h5>1. VPC (Virtual Private Cloud)</h5>
                <p>Provision a logically isolated section of the AWS Cloud where you can launch AWS resources in a virtual network that you define.</p>
                <ul>
                    <li><b>Subnets:</b> Segments of the VPC's IP address range.</li>
                    <li><b>Public vs Private:</b> Public subnets have a route to the Internet Gateway.</li>
                </ul>
                
                <h5>2. RDS & Databases</h5>
                <p>Managed relational databases (SQL) that handle patching, backups, and scaling.</p>
                <ul>
                    <li><b>RDS (Relational Database Service):</b> Supports MySQL, PostgreSQL, SQL Server, and Aurora.</li>
                    <li><b>ElastiCache:</b> In-memory cache for performance.</li>
                </ul>
                
                <h5>3. Networking Services</h5>
                <ul>
                    <li><b>Route 53:</b> A scalable Domain Name System (DNS) web service.</li>
                    <li><b>ELB (Elastic Load Balancing):</b> Automatically distributes incoming application traffic.</li>
                </ul>
            """,
            "quiz": [
                {"question": "What is a VPC?", "options": ["A types of server", "A private network in the cloud isolated from other networks", "A cloud storage bucket", "An AWS user"], "answer": 1},
                {"question": "What is the purpose of an Internet Gateway (IGW)?", "options": ["To store files", "To allow communication between instances in your VPC and the internet", "To manage users", "To speed up the CPU"], "answer": 1},
                {"question": "How do you make a subnet 'Public'?", "options": ["By giving it a name", "By attaching an Internet Gateway and adding it to the route table", "By making it free", "By sharing the login"], "answer": 1},
                {"question": "What is 'RDS' in AWS?", "options": ["Remote Disk Storage", "Relational Database Service", "Real Data Solution", "Rapid Deployment Service"], "answer": 1},
                {"question": "Which service is a scalable DNS web service?", "options": ["S3", "Route 53", "EC2", "VPC"], "answer": 1},
                {"question": "What does a Load Balancer do?", "options": ["Increases the power of one server", "Distributes incoming traffic across multiple targets, such as EC2 instances", "Backs up the data", "Deletes large files"], "answer": 1},
                {"question": "What is an 'Elastic IP'?", "options": ["An IP that changes every day", "A static IPv4 address designed for dynamic cloud computing", "A types of network cable", "A secure password"], "answer": 1},
                {"question": "What is 'Aurora' in AWS?", "options": ["A weather phenomenon", "A MySQL and PostgreSQL-compatible relational database built for the cloud", "An operating system", "A cloud storage type"], "answer": 1},
                {"question": "What is the purpose of AWS CloudWatch?", "options": ["To watch movies", "To monitor your AWS resources and applications in real-time", "To clock user hours", "To secure the network"], "answer": 1},
                {"question": "Which component of a VPC allows you to control traffic at the subnet level?", "options": ["Security Group", "Network ACL (Access Control List)", "Router", "Firewall"], "answer": 1},
                {"question": "What is 'ElastiCache' used for?", "options": ["Storing photos", "Improving application performance by letting you retrieve data from fast, managed, in-memory caches", "Encrypting files", "Managing users"], "answer": 1},
                {"question": "What is a 'Subnet'?", "options": ["A small computer", "A range of IP addresses in your VPC", "A types of cable", "A user group"], "answer": 1},
                {"question": "What is 'Multi-AZ Deployment' in RDS?", "options": ["Deploying in all countries", "Providing high availability and failover support for DB instances by using a standby instance in another AZ", "Using multiple computers", "Backing up to S3"], "answer": 1},
                {"question": "Which service provides a dedicated network connection from your premises to AWS?", "options": ["Direct Connect", "VPC Link", "CloudFront", "Route 53"], "answer": 0},
                {"question": "What is a 'Route Table'?", "options": ["A list of recipes", "A set of rules, called routes, that are used to determine where network traffic is directed", "A table in RDS", "A list of users"], "answer": 1},
                {"question": "What is 'Auto Scaling'?", "options": ["Changing the font size", "Automatically adjusting the number of EC2 instances in response to changing demand", "Measuring the server speed", "Updating the software"], "answer": 1},
                {"question": "What is the difference between a Security Group and a Network ACL?", "options": ["Security Groups are at the instance level; Network ACLs are at the subnet level", "They are the same", "Security Groups are for S3", "Network ACLs are for users"], "answer": 0},
                {"question": "What is 'CloudTrail' used for?", "options": ["To find files", "To record AWS API calls and user activity for your account", "To track the weather", "To speed up the internet"], "answer": 1},
                {"question": "Which RDS database engine is an Amazon-proprietary relational database?", "options": ["MySQL", "PostgreSQL", "Aurora", "SQL Server"], "answer": 2},
                {"question": "What is 'Latency' in the context of Route 53?", "options": ["The size of the data", "The time it takes for a request to travel across a network", "The cost of the domain", "The resolution of an image"], "answer": 1}
            ]
        },
        "advance": {
            "title": "AWS: CloudFormation & VPC",
            "introduction": "Automate infrastructure with Infrastructure-as-code (CloudFormation) and design secure VPC networking architectures.",
            "detailed_description": "Achieve operational excellence by automating your infrastructure using AWS CloudFormation. This advanced course also covers complex VPC architectures, content delivery with CloudFront, and securing your applications against attacks using WAF and Shield.",
            "key_topics": ["Infrastructure as Code (CloudFormation)", "Advanced VPC Networking", "CloudFront CDN & Edge Locations", "AWS WAF & Shield", "API Gateway"],
            "prerequisites": ["Intermediate AWS knowledge (Lambda, VPC, Databases)."],
            "learning_outcomes": ["Automate resource provisioning with CloudFormation.", "Design multi-tier, highly available network architectures.", "Accelerate content delivery globally.", "Protect web applications from common exploits."],
            "estimated_duration": "6 Weeks (5-8 hours/week)",
            "content": """
                <h5>1. Serverless Architecture</h5>
                <p>Build and run applications without thinking about servers. AWS handles the execution, scaling, and high availability.</p>
                <ul>
                    <li><b>AWS Lambda:</b> Run code in response to events. Pay only for compute time.</li>
                    <li><b>Amazon DynamoDB:</b> A key-value and document database that delivers single-digit millisecond performance at any scale.</li>
                </ul>
                
                <h5>2. Infrastructure as Code (IaC)</h5>
                <p>Model and provision all your cloud infrastructure resources using a simple text file.</p>
                <ul>
                    <li><b>CloudFormation:</b> Create templates to automate resource creation.</li>
                </ul>
                
                <h5>3. Content Delivery & Security</h5>
                <ul>
                    <li><b>CloudFront:</b> A fast content delivery network (CDN) service that securely delivers data, videos, and APIs to customers globally.</li>
                    <li><b>AWS Shield & WAF:</b> Protect applications against DDoS attacks and common web exploits.</li>
                </ul>
            """,
            "quiz": [
                {"question": "What is the primary benefit of AWS Lambda?", "options": ["It is very expensive", "It allows you to run code without managing servers (serverless)", "It only works with Java", "It is used for physical storage"], "answer": 1},
                {"question": "What kind of database is Amazon DynamoDB?", "options": ["Relational", "NoSQL (Key-Value and Document)", "Graph", "Ledger"], "answer": 1},
                {"question": "Which service is used for Infrastructure as Code in AWS?", "options": ["CloudFront", "CloudFormation", "CloudTrail", "CloudWatch"], "answer": 1},
                {"question": "What is CloudFront?", "options": ["A weather app", "A Content Delivery Network (CDN) service", "A code editor", "A database engine"], "answer": 1},
                {"question": "What does AWS WAF stand for?", "options": ["Web Access File", "Web Application Firewall", "Wide Area Frequency", "Wireless Action Frame"], "answer": 1},
                {"question": "In Lambda, what are you charged for?", "options": ["Number of lines of code", "The number of requests and the duration (compute time)", "The name of the function", "The size of the hard drive"], "answer": 1},
                {"question": "What is a 'Cold Start' in AWS Lambda?", "options": ["Starting the computer in winter", "The latency experienced when a function is triggered after being idle", "A security feature", "Deleting the code"], "answer": 1},
                {"question": "Which of these is a CloudFormation template format?", "options": ["JSON and YAML", "XML and HTML", "TXT and PDF", "EXE and DMG"], "answer": 0},
                {"question": "What is 'Amazon API Gateway' used for?", "options": ["Storing files", "Creating, publishing, maintaining, monitoring, and securing REST, HTTP, and WebSocket APIs", "Playing games", "Connecting to Wi-Fi"], "answer": 1},
                {"question": "Which service provides managed DDoS protection for applications?", "options": ["Shield", "Sword", "Armor", "S3"], "answer": 0},
                {"question": "What is 'Global Accelerator'?", "options": ["A types of fast car", "A service that improves the availability and performance of your applications with local users", "A tool for code minification", "A database engine"], "answer": 1},
                {"question": "What is the purpose of DynamoDB 'Indexes' (GSI/LSI)?", "options": ["To count items", "To allow for efficient querying on non-key attributes", "To rename the table", "To encrypt the data"], "answer": 1},
                {"question": "What is 'Serverless'?", "options": ["Computers don't exist", "A cloud-native development model that allows developers to build and run applications without having to manage servers", "Only using client-side JS", "Hosting on a local machine"], "answer": 1},
                {"question": "Which service is best for streaming data in real-time?", "options": ["S3", "Kinesis", "RDS", "EC2"], "answer": 1},
                {"question": "What is 'AWS Step Functions'?", "options": ["A gym app", "A serverless function orchestrator that makes it easy to sequence AWS Lambda functions", "A type of database", "A code documentation tool"], "answer": 1},
                {"question": "In CloudFormation, what is a 'Stack'?", "options": ["A pile of books", "A collection of AWS resources that you can manage as a single unit", "A user group", "A types of error"], "answer": 1},
                {"question": "What is 'Edge Location' in the context of CloudFront?", "options": ["The corner of a data center", "The site that CloudFront uses to cache copies of your content for faster delivery to users", "A physical office", "A country border"], "answer": 1},
                {"question": "Which AWS service is a managed message broker service for Apache ActiveMQ and RabbitMQ?", "options": ["SQS", "SNS", "Amazon MQ", "Lambda"], "answer": 2},
                {"question": "What is 'DynamoDB Streams'?", "options": ["A types of river", "A time-ordered sequence of item-level modifications in a DynamoDB table", "The speed of the database", "A backup system"], "answer": 1},
                {"question": "What does a 'Lambda Layer' allow you to do?", "options": ["Add images to code", "Pull in additional code and content in the form of layers", "Change the color of the UI", "Speed up the server"], "answer": 1}
            ]
        }
    },
    "javascript": {
        "beginner": {
            "title": "JavaScript: Core Logic",
            "introduction": "JavaScript is the scripting language of the web, enabling interactive user interfaces and complex web logic.",
            "detailed_description": "Master the language of the web. This course covers the core fundamentals of JavaScript, including variables, data types, DOM manipulation, and event handling. You will learn how to add interactivity to static HTML pages and build dynamic user experiences.",
            "key_topics": ["Variables, Hoisting & Scope", "Data Types & Coercion", "DOM Manipulation", "Event Listeners", "Basic Control Flow"],
            "prerequisites": ["Basic HTML and CSS knowledge."],
            "learning_outcomes": ["Understand JavaScript syntax and execution context.", "Manipulate HTML elements dynamically.", "Respond to user actions with event listeners.", "Write logic using conditions and loops."],
            "estimated_duration": "4 Weeks (4-6 hours/week)",
            "content": """
                <h5>1. Variables, Scoping & Hoisting</h5>
                <p>Understand how JavaScript stores data and manages visibility.</p>
                <ul>
                    <li><b>var:</b> Function-scoped, hoisted.</li>
                    <li><b>let / const:</b> Block-scoped, Temporal Dead Zone (ES6).</li>
                    <li><b>Hoisting:</b> Variable/function declarations are moved to the top of their scope.</li>
                </ul>
                
                <h5>2. Data Types & Basic Logic</h5>
                <p>JS is dynamically typed. Primitives include Number, String, Boolean, null, undefined, and Symbol.</p>
                <ul>
                    <li><b>Arrays:</b> <code>[1, 2, 3]</code></li>
                    <li><b>Objects:</b> <code>{ name: 'JS' }</code></li>
                    <li><b>Coercion:</b> JS automatically converts types (e.g., <code>5 + '5' = '55'</code>).</li>
                </ul>
                
                <h5>3. DOM Manipulation & Events</h5>
                <p>The Document Object Model (DOM) is an interface that allows JS to change the structure, style, and content of a web page.</p>
                <ul>
                    <li><b>Selectors:</b> <code>document.getElementById</code>, <code>querySelector</code>.</li>
                    <li><b>Events:</b> <code>addEventListener('click', callback)</code>.</li>
                </ul>
            """,
            "quiz": [
                {"question": "What is the scope of a variable declared with 'let'?", "options": ["Global scope", "Function scope", "Block scope", "No scope"], "answer": 2},
                {"question": "How do you select an element with ID 'my-btn' using querySelector?", "options": ["querySelector('my-btn')", "querySelector('#my-btn')", "querySelector('.my-btn')", "querySelector('@my-btn')"], "answer": 1},
                {"question": "What is the result of '5' + 5 in JavaScript?", "options": ["10", "55", "undefined", "Error"], "answer": 1},
                {"question": "Which method is used to add an event listener to an element?", "options": ["listen()", "onEvent()", "addEventListener()", "attach()"], "answer": 2},
                {"question": "What does 'NaN' stand for?", "options": ["Not a Number", "New and Next", "No available Node", "Name and Number"], "answer": 0},
                {"question": "How do you create a function in JavaScript?", "options": ["function myFunc()", "def myFunc()", "new func myFunc", "func = ()"], "answer": 0},
                {"question": "What is the correct way to write an array?", "options": ["(1, 2, 3)", "[1, 2, 3]", "{1, 2, 3}", "<1, 2, 3>"], "answer": 1},
                {"question": "Which keyword is used to declare a constant?", "options": ["static", "final", "const", "fixed"], "answer": 2},
                {"question": "How do you write a single-line comment in JS?", "options": ["// comment", "# comment", "/* comment */", "-- comment"], "answer": 0},
                {"question": "What does the 'typeof' operator do?", "options": ["Changes the type", "Checks the data type of a value", "Deletes a variable", "Returns the value"], "answer": 1},
                {"question": "Which of these is NOT a primitive data type?", "options": ["String", "Number", "Boolean", "Object"], "answer": 3},
                {"question": "What is the result of 10 === '10'?", "options": ["true", "false", "undefined", "Error"], "answer": 1},
                {"question": "How do you write an 'if' statement in JavaScript?", "options": ["if (i == 5)", "if i = 5", "if i == 5 then", "if (i == 5) then"], "answer": 0},
                {"question": "Which loop is used to iterate through properties of an object?", "options": ["for", "while", "for...in", "foreach"], "answer": 2},
                {"question": "How do you start a 'for' loop?", "options": ["for (i <= 5; i++)", "for (i = 0; i <= 5; i++)", "for i = 1 to 5", "for (i = 0; i <= 5)"], "answer": 1},
                {"question": "What is the purpose of 'innerHTML'?", "options": ["To change the CSS", "To get or set the HTML markup inside an element", "To create a yeni window", "To add a comment"], "answer": 1},
                {"question": "How do you round 7.25 to the nearest integer?", "options": ["Math.round(7.25)", "round(7.25)", "Math.rnd(7.25)", "Math.ceil(7.25)"], "answer": 0},
                {"question": "Which event occurs when a user clicks on an HTML element?", "options": ["onclick", "onmouseclick", "onchange", "onmouseover"], "answer": 0},
                {"question": "How do you find the number with the highest value of x and y?", "options": ["Math.max(x, y)", "Math.high(x, y)", "ceil(x, y)", "top(x, y)"], "answer": 0},
                {"question": "What is the default value of a variable that is declared but not initialized?", "options": ["null", "0", "undefined", "NaN"], "answer": 2}
            ]
        },
        "intermediate": {
            "title": "JavaScript: Async & APIs",
            "introduction": "Learn how to handle asynchronous operations and communicate with external services.",
            "detailed_description": "Unlock modern JavaScript power by mastering asynchronous programming and ES6+ features. Learn how to fetch data from APIs using Promises and Async/Await, and write cleaner code with arrow functions, destructuring, and modules.",
            "key_topics": ["Asynchronous JS (Promises, Async/Await)", "Fetch API & JSON", "ES6+ Features (Arrow Functions, Destructuring)", "Array Methods (map, filter, reduce)", "Modules (Import/Export)"],
            "prerequisites": ["Solid understanding of JS basics and DOM."],
            "learning_outcomes": ["Handle asynchronous operations gracefully.", "Consume external APIs using Fetch.", "Write modern, concise JavaScript code.", "Manipulate data efficiently using array methods."],
            "estimated_duration": "5 Weeks (5-7 hours/week)",
            "content": """
                <h5>1. Asynchronous JavaScript</h5>
                <p>JavaScript is single-threaded but can handle async operations through the Event Loop.</p>
                <ul>
                    <li><b>Callbacks:</b> Functions passed as arguments. Can lead to "callback hell" with nested async operations.</li>
                    <li><b>Promises:</b> Objects representing eventual completion or failure. States: pending, fulfilled, rejected.</li>
                    <li><b>Promise Chaining:</b> <code>.then().catch().finally()</code> for sequential async operations.</li>
                    <li><b>Async/Await:</b> Modern syntax making async code look synchronous. <code>async function getData() { const result = await fetch(url); }</code></li>
                    <li><b>Error Handling:</b> Use try/catch with async/await or .catch() with promises.</li>
                </ul>
                <p><b>Example:</b></p>
                <code>
                async function fetchUser(id) {<br>
                &nbsp;&nbsp;try {<br>
                &nbsp;&nbsp;&nbsp;&nbsp;const response = await fetch(`/api/users/${id}`);<br>
                &nbsp;&nbsp;&nbsp;&nbsp;const data = await response.json();<br>
                &nbsp;&nbsp;&nbsp;&nbsp;return data;<br>
                &nbsp;&nbsp;} catch (error) {<br>
                &nbsp;&nbsp;&nbsp;&nbsp;console.error('Failed to fetch user:', error);<br>
                &nbsp;&nbsp;}<br>
                }
                </code>
                
                <h5>2. Modern ES6+ Features</h5>
                <p>ECMAScript 2015 (ES6) and beyond introduced powerful new syntax and features.</p>
                <ul>
                    <li><b>Arrow Functions:</b> Concise syntax with lexical 'this'. <code>const add = (a, b) => a + b;</code></li>
                    <li><b>Destructuring:</b> Extract values from arrays/objects. <code>const {name, age} = user;</code></li>
                    <li><b>Spread Operator:</b> Expand arrays/objects. <code>[...arr1, ...arr2]</code> or <code>{...obj1, ...obj2}</code></li>
                    <li><b>Rest Parameters:</b> Collect remaining arguments. <code>function sum(...numbers) {}</code></li>
                    <li><b>Template Literals:</b> String interpolation. <code>`Hello ${name}!`</code></li>
                    <li><b>Modules:</b> <code>import { func } from './module.js'</code> and <code>export default MyClass;</code></li>
                    <li><b>Default Parameters:</b> <code>function greet(name = 'Guest') {}</code></li>
                </ul>
                
                <h5>3. Functional Programming & Array Methods</h5>
                <p>Higher-order functions that operate on arrays without mutating the original.</p>
                <ul>
                    <li><b>map():</b> Transform each element. <code>[1,2,3].map(x => x * 2)</code> → <code>[2,4,6]</code></li>
                    <li><b>filter():</b> Select elements meeting a condition. <code>arr.filter(x => x > 5)</code></li>
                    <li><b>reduce():</b> Reduce array to single value. <code>arr.reduce((sum, x) => sum + x, 0)</code></li>
                    <li><b>forEach():</b> Execute function for each element (no return value).</li>
                    <li><b>find() / findIndex():</b> Locate first matching element or its index.</li>
                    <li><b>some() / every():</b> Test if some/all elements pass a condition.</li>
                </ul>
                <p><b>Chaining Example:</b> <code>users.filter(u => u.active).map(u => u.name).sort()</code></p>
            """,
            "quiz": [
                {"question": "How do you handle a Promise rejection?", "options": [".then()", ".catch()", ".finally()", ".reject()"], "answer": 1},
                {"question": "What does a 'Promise.all' do?", "options": ["Runs the first promise that finishes", "Waits for all promises to resolve or any to reject", "Deletes all promises", "Stops the execution"], "answer": 1},
                {"question": "Which keyword is used to pause execution until a Promise resolves?", "options": ["wait", "await", "stop", "hold"], "answer": 1},
                {"question": "What is the purpose of the 'fetch' API?", "options": ["To manipulate the DOM", "To make network requests", "To store data locally", "To create a timer"], "answer": 1},
                {"question": "Which method creates a new array by applying a function to every element?", "options": ["filter()", "forEach()", "map()", "reduce()"], "answer": 2},
                {"question": "What is 'destructuring' in JavaScript?", "options": ["Deleting an object", "Extracting values from arrays/objects into variables", "Breaking a function", "A type of loop"], "answer": 1},
                {"question": "What does the spread operator (...) do?", "options": ["Adds numbers", "Expands an iterable into individual elements", "Merges files", "Deletes an array"], "answer": 1},
                {"question": "What is a 'Template Literal'?", "options": ["A way to write HTML in JS", "Strings that allow embedded expressions (${expr})", "A CSS class", "A type of variable"], "answer": 1},
                {"question": "Which method is used to remove specific elements from an array based on a condition?", "options": ["map()", "filter()", "reduce()", "pop()"], "answer": 1},
                {"question": "What is an 'Arrow Function'?", "options": ["A function that points to a target", "A shorter syntax for writing functions (=>)", "A recursive function", "A function that only works in Node.js"], "answer": 1},
                {"question": "What does 'async' at the start of a function signify?", "options": ["The function is fast", "The function always returns a Promise", "The function is private", "The function uses no arguments"], "answer": 1},
                {"question": "Which method converts a JSON string into a JavaScript object?", "options": ["JSON.stringify()", "JSON.parse()", "JSON.objectify()", "JSON.toJS()"], "answer": 1},
                {"question": "What is the result of [1, 2, 3].reduce((acc, curr) => acc + curr, 0)?", "options": ["6", "[1, 2, 3]", "undefined", "0"], "answer": 0},
                {"question": "What is 'Callback Hell'?", "options": ["An error in a loop", "Many nested callbacks that make code hard to read", "A security flaw", "A memory leak"], "answer": 1},
                {"question": "How do you export a function in ES6 modules?", "options": ["module.export", "export default function", "send function", "share function"], "answer": 1},
                {"question": "What is the 'Default Parameter' in a function?", "options": ["The first argument", "A value used if no argument is passed", "A required argument", "A type of constant"], "answer": 1},
                {"question": "Which of these is used for error handling in async code?", "options": ["try...catch", "if...else", "error...stop", "wait...catch"], "answer": 0},
                {"question": "What is a 'Rest Parameter'?", "options": ["A variable that rests", "An array that contains all remaining arguments", "A function timeout", "A type of comment"], "answer": 1},
                {"question": "What does 'Array.prototype.find()' do?", "options": ["Returns all matching elements", "Returns the first element that satisfies the condition", "Returns the index", "Sorts the array"], "answer": 1},
                {"question": "What is the difference between '==' and '==='?", "options": ["No difference", "=== checks both value and type", "== is faster", "=== is used for strings only"], "answer": 1}
            ]
        },
        "advance": {
            "title": "JavaScript: Advanced Patterns",
            "introduction": "Master professional patterns like Closures, Prototypes, and Functional Programming.",
            "detailed_description": "Deep dive into the internal workings of JavaScript. Understand how the Event Loop handles concurrency, how prototypal inheritance works, and how to use closures for data privacy. This course prepares you for advanced frameworks and complex application logic.",
            "key_topics": ["Event Loop & Concurrency", "Prototypal Inheritance & Classes", "Closures & Currying", "Functional Programming Concepts", "this Keyword & Context"],
            "prerequisites": ["Strong grasp of Async JS and ES6 features."],
            "learning_outcomes": ["Explain how JS code executes under the hood.", "Implement inheritance using prototypes.", "Use closures for encapsulation.", "Apply functional programming techniques."],
            "estimated_duration": "6 Weeks (5-8 hours/week)",
            "content": """
                <h5>1. Prototype Chain & Inheritance</h5>
                <p>JavaScript uses prototypal inheritance, where objects can inherit properties from other objects.</p>
                <ul>
                    <li><b>Prototypal Inheritance:</b> Objects have a secret link (<code>__proto__</code>) to their prototype.</li>
                    <li><b>Classes (ES6):</b> Syntactic sugar over the prototype system.</li>
                </ul>
                
                <h5>2. Closures & Lexical Scope</h5>
                <p>Functions nested within other functions can "remember" their outer scope.</p>
                <ul>
                    <li><b>Execution Context:</b> How JS parses and executes code.</li>
                    <li><b>Closures:</b> Used for privacy and factories.</li>
                </ul>
                
                <h5>3. The Event Loop</h5>
                <p>How JS manages concurrency despite being single-threaded.</p>
                <ul>
                    <li><b>Call Stack:</b> Where synchronous code runs.</li>
                    <li><b>Task Queue & Microtasks:</b> Promises (Microtasks) have higher priority than <code>setTimeout</code> (Macrotasks).</li>
                </ul>
            """,
            "quiz": [
                {"question": "What is the prototype of an object in JavaScript?", "options": ["Its parent class", "A reference to another object from which it inherits properties", "Its constructor function", "A copy of the object"], "answer": 1},
                {"question": "What is a Closure?", "options": ["A way to call a function later", "A function bundled with its lexical environment", "A method to delete an object", "A loop that never ends"], "answer": 1},
                {"question": "Which of these has the highest priority in the Event Loop?", "options": ["setTimeout", "setInterval", "Microtasks (Promises)", "IO tasks"], "answer": 2},
                {"question": "What does the 'this' keyword refer to in a regular function call (non-strict mode)?", "options": ["The function itself", "The global object (window)", "The first argument", "undefined"], "answer": 1},
                {"question": "What is 'Hoisting'?", "options": ["Moving elements in the DOM", "Moving declarations to the top of the scope during compilation", "Uploading files to a server", "Deleting old variables"], "answer": 1},
                {"question": "What is a 'Pure Function'?", "options": ["A function with no arguments", "A function that always returns the same output for same input and has no side effects", "A function that clears the console", "A built-in JS function"], "answer": 1},
                {"question": "What is the Purpose of 'Object.freeze()'?", "options": ["To speed up the object", "To make an object immutable (cannot add or change properties)", "To delete the object", "To save it to LocalStorage"], "answer": 1},
                {"question": "What is 'Functional Programming'?", "options": ["Writing many functions", "A paradigm using pure functions and avoiding shared state", "Programming with classes", "A way to debug functions"], "answer": 1},
                {"question": "What does 'Array.prototype.slice()' do?", "options": ["Modifies the original array", "Returns a shallow copy of a portion of an array", "Deletes the last element", "Joins two arrays"], "answer": 1},
                {"question": "What is the 'Temporal Dead Zone'?", "options": ["A time when the browser freezes", "The period between a variable's scope start and its declaration (let/const)", "A server timeout", "A type of error"], "answer": 1},
                {"question": "What is a 'Web Worker'?", "options": ["A tool for developers", "A background script that runs in a separate thread from the UI", "A type of server", "A CSS framework"], "answer": 1},
                {"question": "What is the 'Module Pattern' used for?", "options": ["To create loops", "To encapsulate private variables and methods", "To connect to a DB", "To style a page"], "answer": 1},
                {"question": "What does 'call()', 'apply()', and 'bind()' do?", "options": ["They help with CSS", "They allow you to set the 'this' context of a function", "They are used for loops", "They delete objects"], "answer": 1},
                {"question": "What is 'Currying' in JavaScript?", "options": ["Using spices in code", "Translating a function with multiple arguments into a sequence of functions with single arguments", "Sorting data", "A type of recursion"], "answer": 1},
                {"question": "What is 'Memoization'?", "options": ["Writing memos", "Caching the results of expensive function calls", "Managing memory manually", "A type of comment"], "answer": 1},
                {"question": "Which of these is a way to create a deep copy of an object?", "options": ["Object.assign()", "Spread operator (...)", "JSON.parse(JSON.stringify(obj))", "let copy = obj"], "answer": 2},
                {"question": "What is the 'Shadow DOM'?", "options": ["A black-and-white theme", "A way to encapsulate parts of the DOM for web components", "A hidden database", "A backup of the DOM"], "answer": 1},
                {"question": "What is a 'Singleton' pattern?", "options": ["A function that returns 1", "A pattern that restricts a class to a single instance", "A one-line script", "A type of array"], "answer": 1},
                {"question": "What does 'Object.keys()' return?", "options": ["A string of keys", "An array of an object's enumerable property names", "A number of keys", "The values of the object"], "answer": 1},
                {"question": "What is 'garbage collection' in JS?", "options": ["Deleting the recycle bin", "Automatic memory management that removes unused objects", "Cleaning up the code", "A performance tool"], "answer": 1}
            ]
        }
    },
    "react": {
        "beginner": {
            "title": "React: Components & JSX",
            "introduction": "Build interactive UIs with reusable components, understand the Virtual DOM, and master JSX syntax.",
            "detailed_description": "Start building modern, interactive user interfaces with React. This course introduces you to the concept of Component-Based Architecture, JSX utilizing XML-like syntax within JavaScript, and how to manage state and props to creating dynamic applications.",
            "key_topics": ["React Components (Functional & Class)", "JSX Syntax & Expressions", "Props & State Management", "Handling Events", "Conditional Rendering"],
            "prerequisites": ["Intermediate JavaScript (DOM, ES6+)."],
            "learning_outcomes": ["Build reusable UI components.", "Manage component data using State and Props.", "Handle user interactions efficiently.", "Understand the React rendering lifecycle."],
            "estimated_duration": "4 Weeks (4-6 hours/week)",
            "content": """
                <h5>1. Components & Props</h5>
                <p>React is built around components—self-contained modules that render UI.</p>
                <ul>
                    <li><b>Functional Components:</b> Modern way to write components using JS functions.</li>
                    <li><b>Props:</b> Short for "properties." Used to pass data from parent to child.</li>
                    <li><b>JSX:</b> A syntax extension for JS that looks like HTML.</li>
                </ul>
                
                <h5>2. State Management with useState</h5>
                <p>State allows components to manage their own data and re-render when it changes.</p>
                <ul>
                    <li><b>useState:</b> A Hook that adds state to functional components.</li>
                    <li><b>One-way Data Flow:</b> Data in React flows down from parents to children via props.</li>
                </ul>
                
                <h5>3. Handling Events</h5>
                <p>React events are named using camelCase, such as <code>onClick</code> instead of <code>onclick</code>.</p>
            """,
            "quiz": [
                {"question": "What is JSX?", "options": ["A type of database", "A syntax extension for JavaScript that looks like HTML", "A styling library", "A server-side language"], "answer": 1},
                {"question": "What are 'props' in React?", "options": ["Internal state of a component", "Inputs to a component passed from a parent", "Global variables", "A way to install packages"], "answer": 1},
                {"question": "How do you render a component named 'MyComponent'?", "options": ["render(MyComponent)", "<MyComponent />", "new MyComponent()", "MyComponent()"], "answer": 1},
                {"question": "Which hook is used to manage state in a functional component?", "options": ["useEffect", "useState", "useContext", "useRef"], "answer": 1},
                {"question": "What is the purpose of 'className' in JSX?", "options": ["To define a CSS class (instead of 'class')", "To name a component", "To create a link", "To store data"], "answer": 0},
                {"question": "What does the 'virtual DOM' help with?", "options": ["Storing files", "Improving performance by minimizing direct DOM manipulation", "Creating 3D graphics", "Connecting to a database"], "answer": 1},
                {"question": "How many elements can a React component return at its top level?", "options": ["As many as you want", "Exactly one (or a Fragment)", "None", "Five"], "answer": 1},
                {"question": "What is a 'Fragment' (<>...</>)?", "options": ["A broken component", "A way to group multiple elements without adding extra nodes to the DOM", "A type of loop", "A CSS selector"], "answer": 1},
                {"question": "How do you add a comment in JSX?", "options": ["// comment", "{/* comment */}", "<!-- comment -->", "/* comment */"], "answer": 1},
                {"question": "Which command is used to create a new React app?", "options": ["npm install react", "npx create-react-app", "react-new-project", "npm build react"], "answer": 1},
                {"question": "What is 'State' in React?", "options": ["A global variable", "An object that stores a component's dynamic data", "The URL path", "A type of CSS"], "answer": 1},
                {"question": "What is the correct way to update state using 'setCount'?", "options": ["count = 5", "setCount(5)", "this.count = 5", "update(count, 5)"], "answer": 1},
                {"question": "Which of these is a 'unidirectional' data flow?", "options": ["Data flows both ways", "Data flows only from parent to child", "Data flows only from child to parent", "Data stays in one component"], "answer": 1},
                {"question": "What is 'Babel' in the context of React?", "options": ["A database", "A JS compiler that converts JSX into regular JS", "A styling tool", "A testing framework"], "answer": 1},
                {"question": "What does 'npm start' do in a default React project?", "options": ["Builds the project for production", "Starts the development server", "Installs dependencies", "Tests the code"], "answer": 1},
                {"question": "How do you pass a prop named 'title' to a component?", "options": ["<Comp title='Hello' />", "<Comp prop='title:Hello' />", "<Comp {title: 'Hello'} />", "<Comp>title=Hello</Comp>"], "answer": 0},
                {"question": "What is the entry point of a standard React application?", "options": ["index.html", "App.js", "index.js", "main.css"], "answer": 2},
                {"question": "Which tool is commonly used to bundle React applications?", "options": ["npm", "Git", "Webpack", "PostgreSQL"], "answer": 2}
            ]
        },
        "intermediate": {
            "title": "React: Hooks & Router",
            "introduction": "Dive deeper into React with Hooks (useEffect, useContext) and client-side routing.",
            "detailed_description": "Unlock the power of functional components with React Hooks. Master side effects with useEffect, manage global state with Context API, and implement navigation in single-page applications using React Router v6. You will also learn best practices for form handling.",
            "key_topics": ["useEffect Hook & Lifecycle", "Context API & Prop Drilling", "React Router v6", "Form Handling", "Custom Hooks"],
            "prerequisites": ["Basic React components & state."],
            "learning_outcomes": ["Manage side effects in functional components.", "Avoid prop drilling using Context.", "Build multi-page apps with React Router.", "Handle complex forms and user input."],
            "estimated_duration": "4 Weeks (4-6 hours/week)",
            "content": """
                <h5>1. The useEffect Hook</h5>
                <p><code>useEffect</code> lets you perform side effects in functional components. It runs after render and can be controlled with dependencies.</p>
                <ul>
                    <li><b>Basic Syntax:</b> <code>useEffect(() => { /* effect code */ }, [dependencies])</code></li>
                    <li><b>Empty Dependency Array []:</b> Runs only once after initial render (like componentDidMount).</li>
                    <li><b>With Dependencies:</b> Runs when any dependency changes.</li>
                    <li><b>No Dependency Array:</b> Runs after every render.</li>
                    <li><b>Cleanup Function:</b> Return a function to clean up (unsubscribe, clear timers). Runs before next effect and on unmount.</li>
                </ul>
                <p><b>Example:</b></p>
                <code>
                useEffect(() => {<br>
                &nbsp;&nbsp;const timer = setInterval(() => console.log('Tick'), 1000);<br>
                &nbsp;&nbsp;return () => clearInterval(timer); // Cleanup<br>
                }, []); // Runs once
                </code>
                
                <h5>2. Context API & Avoiding Prop Drilling</h5>
                <p>Context provides a way to pass data through the component tree without manually passing props at every level.</p>
                <ul>
                    <li><b>Create Context:</b> <code>const MyContext = React.createContext(defaultValue);</code></li>
                    <li><b>Provider:</b> Wrap components with <code>&lt;MyContext.Provider value={data}&gt;</code></li>
                    <li><b>Consumer (useContext):</b> <code>const data = useContext(MyContext);</code></li>
                    <li><b>Use Cases:</b> Theme, authentication, language preferences, user data.</li>
                    <li><b>Best Practice:</b> Don't overuse - only for truly global data.</li>
                </ul>
                
                <h5>3. React Router (v6)</h5>
                <p>React Router enables client-side routing for single-page applications.</p>
                <ul>
                    <li><b>BrowserRouter:</b> Wraps your app to enable routing.</li>
                    <li><b>Routes & Route:</b> Define path-to-component mappings. <code>&lt;Route path="/about" element={&lt;About /&gt;} /&gt;</code></li>
                    <li><b>Link:</b> Navigate without page refresh. <code>&lt;Link to="/about"&gt;About&lt;/Link&gt;</code></li>
                    <li><b>useParams:</b> Access dynamic URL parameters. <code>const {id} = useParams();</code></li>
                    <li><b>useNavigate:</b> Programmatic navigation. <code>const navigate = useNavigate(); navigate('/home');</code></li>
                    <li><b>Nested Routes:</b> Create layouts with nested content.</li>
                </ul>
                
                <h5>4. Form Handling</h5>
                <p>Controlled components keep form data in React state.</p>
                <ul>
                    <li><b>Controlled Inputs:</b> <code>&lt;input value={state} onChange={(e) => setState(e.target.value)} /&gt;</code></li>
                    <li><b>Form Submission:</b> Use <code>onSubmit</code> handler with <code>e.preventDefault()</code></li>
                    <li><b>Multiple Inputs:</b> Use a single state object or separate states.</li>
                </ul>
            """,
            "quiz": [
                {"question": "When does 'useEffect' run if the dependency array is empty ([])?", "options": ["On every render", "Only once, after the initial render", "Whenever state changes", "Never"], "answer": 1},
                {"question": "What is 'prop drilling'?", "options": ["Fixing props", "Passing props through many levels of components to reach a deeply nested one", "A performance optimization", "A type of testing"], "answer": 1},
                {"question": "Which hook is used to consume a React Context?", "options": ["useState", "useContext", "useReducer", "useRef"], "answer": 1},
                {"question": "What happens if you don't provide a dependency array to 'useEffect'?", "options": ["It runs only once", "It runs after every render", "It never runs", "It throws an error"], "answer": 1},
                {"question": "Which component in React Router is used to link to different pages?", "options": ["<a>", "<Navigate>", "<Link>", "<Redirect>"], "answer": 2},
                {"question": "What is the purpose of the 'useParams' hook?", "options": ["To change the URL", "To retrieve dynamic dynamic values from the URL", "To set state", "To fetch data"], "answer": 1},
                {"question": "How do you navigate programmatically in React Router v6?", "options": ["useHistory()", "useNavigate()", "window.location", "Router.push()"], "answer": 1},
                {"question": "What does 'useReducer' do?", "options": ["Reduces the size of a component", "An alternative to useState for complex state logic", "Sorts an array", "Deletes data"], "answer": 1},
                {"question": "What is a 'controlled component' in React forms?", "options": ["A component that is hard to use", "A component where form data is handled by React state", "A component with no state", "A component that uses direct DOM access"], "answer": 1},
                {"question": "What is the 'cleanup function' in useEffect used for?", "options": ["To delete the component", "To unsubscribe from effects (like timers or events) before the component unmounts", "To clear the console", "To refresh the page"], "answer": 1},
                {"question": "Which hook would you use to reference a DOM element directly?", "options": ["useState", "useRef", "useEffect", "useMemo"], "answer": 1},
                {"question": "What is the primary role of a 'Provider' in Context API?", "options": ["To fetch data", "To make the context value available to all child components", "To style the app", "To handle routing"], "answer": 1},
                {"question": "Which hook is used to perform a side effect only when a specific variable 'count' changes?", "options": ["useEffect(() => {}, [])", "useEffect(() => {}, [count])", "useEffect(() => {})", "useMemo(() => {}, [count])"], "answer": 1},
                {"question": "What is 'lifting state up'?", "options": ["Moving state to a parent component so it can be shared between children", "Deleting state", "Using local state only", "Using Redux"], "answer": 0},
                {"question": "What does 'preventDefault()' do in a form submission handler?", "options": ["Deletes the form", "Stops the default browser behavior of refreshing the page", "Validates the data", "Sends the data to the server"], "answer": 1},
                {"question": "Which React Router component acts as a container for all your Route definitions?", "options": ["<Router>", "<Switch>", "<Routes>", "<RouteGroup>"], "answer": 2},
                {"question": "What is 'useMemo' used for?", "options": ["To store large files", "To memoize expensive calculations", "To manage state", "To create a component"], "answer": 1},
                {"question": "What is 'useCallback' used for?", "options": ["To call a function later", "To memoize a function definition to prevent unnecessary re-renders", "To fetch data", "To handle errors"], "answer": 1},
                {"question": "Which of these is a popular library for handling forms in React?", "options": ["React Router", "React Hook Form", "Redux", "Axios"], "answer": 1},
                {"question": "What is the default port for most React development servers?", "options": ["8000", "3000", "5000", "8080"], "answer": 1}
            ]
        },
        "advance": {
            "title": "React: State Management & Optimization",
            "introduction": "Master large-scale React applications using Redux/Context API and performance tuning.",
            "content": """
                <h5>1. Performance Optimization</h5>
                <p>Learn how to keep your React app fast by preventing unnecessary re-renders.</p>
                <ul>
                    <li><b>React.memo:</b> Memoizes a component to prevent re-renders when props haven't changed.</li>
                    <li><b>useMemo:</b> Caches the result of an expensive calculation.</li>
                    <li><b>useCallback:</b> Caches a function definition to maintain referential equality.</li>
                </ul>
                
                <h5>2. Custom Hooks & Design Patterns</h5>
                <p>Extract logic into custom hooks to keep your components clean and reusable.</p>
                <ul>
                    <li><b>Custom Hooks:</b> Functions starting with "use" that call other hooks.</li>
                    <li><b>Higher-Order Components (HOC):</b> A pattern where a function takes a component and returns a new one.</li>
                </ul>
                
                <h5>3. State Management & Testing</h5>
                <p>Move beyond local state for complex applications.</p>
                <ul>
                    <li><b>Zustand / Redux:</b> External libraries for global state.</li>
                    <li><b>Testing:</b> Use Jest and React Testing Library to ensure your UI works as expected.</li>
                </ul>
            """,
            "quiz": [
                {"question": "What does 'React.memo' do?", "options": ["Saves data to a database", "Prevents a component from re-rendering if its props haven't changed", "Clears the component state", "Speeds up network requests"], "answer": 1},
                {"question": "What is the primary use of 'useMemo'?", "options": ["To memoize a function definition", "To memoize the result of an expensive calculation", "To fetch data", "To handle form inputs"], "answer": 1},
                {"question": "How do you define a custom hook in React?", "options": ["By creating a class", "By creating a function whose name starts with 'use'", "By using 'new Hook()'", "By importing from 'react-custom'"], "answer": 1},
                {"question": "What is 'Code Splitting'?", "options": ["Dividing a file into two", "Loading only the code needed for the current page to improve performance", "Breaking the app's state", "A type of error handling"], "answer": 1},
                {"question": "Which component is used with 'React.lazy' to show a fallback UI?", "options": ["<Wait>", "<Loading>", "<Suspense>", "<Fallback>"], "answer": 2},
                {"question": "What is an 'HOC' (Higher-Order Component)?", "options": ["A component with high priority", "A function that takes a component and returns a new component", "A component that uses many hooks", "A type of global state"], "answer": 1},
                {"question": "Which hook is used to memoize a function definition?", "options": ["useMemo", "useCallback", "useEffect", "useRef"], "answer": 1},
                {"question": "What is 'Zustand'?", "options": ["A testing framework", "A small, fast, and scalable state-management library", "A CSS preprocessor", "A database engine"], "answer": 1},
                {"question": "Which library is the standard for testing React components?", "options": ["Mocha", "React Testing Library", "Selenium", "Cypress"], "answer": 1},
                {"question": "What does the 'useReducer' hook return?", "options": ["The current state and a dispatch function", "A single value", "A promise", "An array of all states"], "answer": 0},
                {"question": "What is a 'Portal' in React?", "options": ["A way to navigate to a new site", "A way to render children into a DOM node that exists outside the hierarchy of the parent component", "A gateway to a database", "A type of animation"], "answer": 1},
                {"question": "What is 'Short Circuiting' in JSX?", "options": ["An electrical error", "Using && to conditionally render elements", "A fast loop", "A way to stop execution"], "answer": 1},
                {"question": "How do you optimize a large list in React?", "options": ["By using many state variables", "By using list virtualization (e.g., react-window)", "By disabling the DOM", "By using smaller fonts"], "answer": 1},
                {"question": "What is 'Prop Types'?", "options": ["Professional types of props", "A way to document and validate the types of props passed to a component", "A new JS feature", "A type of CSS"], "answer": 1},
                {"question": "What is 'Hydration' in React?", "options": ["Drinking water while coding", "The process of attaching event listeners to static HTML rendered by the server", "Clearing the cache", "Resetting the state"], "answer": 1},
                {"question": "Which of these is a benefit of using 'Next.js'?", "options": ["Slower builds", "Built-in Server-Side Rendering (SSR) and routing", "It only works with Python", "It removes the need for JavaScript"], "answer": 1},
                {"question": "What is the 'Ref' object's 'current' property used for?", "options": ["To see the current time", "To access the actual DOM node or value stored in the ref", "To update the state", "To count renders"], "answer": 1},
                {"question": "What does 'Strict Mode' in React do?", "options": ["Prevents you from typing", "Highlights potential problems and deprecated APIs in the application", "Enforces a strict CSS style", "Makes the app run faster"], "answer": 1},
                {"question": "In Redux Toolkit, what is a 'Slice'?", "options": ["A part of the UI", "A collection of reducer logic and actions for a single feature", "A type of array", "A performance tool"], "answer": 1},
                {"question": "What is 'Shallow Rendering' in testing?", "options": ["Rendering without CSS", "Rendering a component without its children", "Rendering only the first line", "A type of error"], "answer": 1}
            ]
        }
    },
    "node.js": {
        "beginner": {
            "title": "Node.js: Runtime & Modules",
            "introduction": "Understand the event-driven architecture, work with the file system (fs), and build simple HTTP servers.",
            "detailed_description": "Step into backend development with Node.js. Understand its non-blocking, event-driven architecture and learn how to run JavaScript outside the browser. You will explore built-in modules like 'fs' and 'http' to build your first server-side applications.",
            "key_topics": ["Node.js Runtime & Architecture", "CommonJS vs ES Modules", "File System Module (fs)", "HTTP Module & Basic Server", "NPM & Package Management"],
            "prerequisites": ["Intermediate JavaScript knowledge."],
            "learning_outcomes": ["Understand how Node.js handles concurrency.", "Manage project dependencies with NPM.", "Read and write files asynchronously.", "Create a basic HTTP server."],
            "estimated_duration": "4 Weeks (4-6 hours/week)",
            "content": """
                <h5>1. Node.js Architecture & Event Loop</h5>
                <p>Node.js is a JavaScript runtime built on Chrome's V8 engine, designed for building scalable network applications.</p>
                <ul>
                    <li><b>V8 Engine:</b> Compiles JavaScript to machine code for fast execution.</li>
                    <li><b>Event Loop:</b> Handles asynchronous operations without blocking. Processes callbacks from the callback queue.</li>
                    <li><b>Libuv:</b> C library providing the event loop, thread pool, and async I/O.</li>
                    <li><b>Single-Threaded:</b> JavaScript runs on one thread, but I/O operations are delegated to the OS.</li>
                    <li><b>Non-Blocking I/O:</b> Operations like file reading don't block code execution.</li>
                </ul>
                <p><b>Why Node.js?</b> Perfect for I/O-intensive applications (APIs, real-time apps), not CPU-intensive tasks.</p>
                
                <h5>2. NPM & Module Systems</h5>
                <p>Node.js has a rich ecosystem managed by NPM (Node Package Manager).</p>
                <ul>
                    <li><b>NPM Commands:</b> <code>npm init</code>, <code>npm install package</code>, <code>npm start</code></li>
                    <li><b>package.json:</b> Defines project metadata, dependencies, scripts.</li>
                    <li><b>node_modules:</b> Folder where installed packages are stored.</li>
                    <li><b>CommonJS:</b> Traditional module system. <code>const fs = require('fs'); module.exports = myFunc;</code></li>
                    <li><b>ES Modules:</b> Modern syntax. <code>import fs from 'fs'; export default myFunc;</code> (requires <code>"type": "module"</code> in package.json)</li>
                </ul>
                
                <h5>3. Core Built-in Modules</h5>
                <p>Node.js provides powerful built-in modules that don't require installation.</p>
                <ul>
                    <li><b>fs (File System):</b> Read/write files. <code>fs.readFile(), fs.writeFile()</code></li>
                    <li><b>path:</b> Work with file paths. <code>path.join(), path.resolve()</code></li>
                    <li><b>http:</b> Create web servers. <code>http.createServer()</code></li>
                    <li><b>os:</b> Operating system information. <code>os.platform(), os.cpus()</code></li>
                    <li><b>events:</b> Event emitter pattern for custom events.</li>
                </ul>
                
                <h5>4. Creating a Simple Server</h5>
                <p>Basic HTTP server example:</p>
                <code>
                const http = require('http');<br>
                const server = http.createServer((req, res) => {<br>
                &nbsp;&nbsp;res.writeHead(200, {'Content-Type': 'text/plain'});<br>
                &nbsp;&nbsp;res.end('Hello World!');<br>
                });<br>
                server.listen(3000, () => console.log('Server running on port 3000'));
                </code>
            """,
            "quiz": [
                {"question": "What engine does Node.js use to execute JavaScript?", "options": ["SpiderMonkey", "V8", "Chakra", "JavaScriptCore"], "answer": 1},
                {"question": "How do you import a module in CommonJS?", "options": ["import lib from 'lib'", "require('lib')", "load('lib')", "fetch('lib')"], "answer": 1},
                {"question": "What is the purpose of 'package.json'?", "options": ["To store the database", "To define project metadata and dependencies", "To write CSS", "To store images"], "answer": 1},
                {"question": "Which module is used to work with the file system?", "options": ["path", "fs", "os", "http"], "answer": 1},
                {"question": "Is Node.js single-threaded or multi-threaded for JS execution?", "options": ["Multi-threaded", "Single-threaded", "It depends on the CPU", "None of the above"], "answer": 1},
                {"question": "What does 'REPL' stand for?", "options": ["Read-Eval-Print-Loop", "Real-time-Event-Process-Library", "Random-Extra-Program-Link", "Remote-Entry-Point-Loop"], "answer": 0},
                {"question": "How do you run a script called 'app.js'?", "options": ["run app.js", "node app.js", "javascript app.js", "npm app.js"], "answer": 1},
                {"question": "Which of these is NOT a built-in Node.js module?", "options": ["http", "path", "react", "crypto"], "answer": 2},
                {"question": "What is 'NPM'?", "options": ["Node Programming Model", "Node Package Manager", "New Process Method", "Network Protocol Module"], "answer": 1},
                {"question": "Which command initializes a new Node.js project?", "options": ["npm start", "npm init", "npm install", "node init"], "answer": 1},
                {"question": "What is the global object in Node.js (equivalent to 'window' in browsers)?", "options": ["window", "global", "parent", "root"], "answer": 1},
                {"question": "What does 'non-blocking I/O' mean?", "options": ["The program stops until I/O finishes", "The program continues other tasks while waiting for I/O", "I/O is never allowed", "The computer crashes"], "answer": 1},
                {"question": "Which module allows you to create a web server without external libraries?", "options": ["express", "http", "fs", "url"], "answer": 1},
                {"question": "How do you exit a Node.js process programmatically?", "options": ["exit()", "process.exit()", "stop()", "quit()"], "answer": 1},
                {"question": "What is the purpose of the 'path' module?", "options": ["To find files", "To work with file and directory paths", "To connect to URLs", "To draw paths"], "answer": 1},
                {"question": "What is 'Callback' in Node.js?", "options": ["A function passed as an argument to another function", "A phone call", "A loop feature", "An error code"], "answer": 0},
                {"question": "Which of these is a way to handle async code in modern Node.js?", "options": ["Labels", "goto", "Promises / Async-Await", "yield only"], "answer": 2},
                {"question": "What is 'Libuv'?", "options": ["A graphic library", "A multi-platform support library providing the event loop", "An encryption tool", "A CSS framework"], "answer": 1},
                {"question": "Where are NPM packages typically installed locally?", "options": ["packages/", "node_modules/", "bin/", "lib/"], "answer": 1},
                {"question": "What is the result of typeof __dirname in Node.js?", "options": ["object", "string", "undefined", "function"], "answer": 1}
            ]
        },
        "intermediate": {
            "title": "Node.js: Express & REST APIs",
            "introduction": "Build robust web servers using Express.js, handle routing, middleware, and connect to databases.",
            "detailed_description": "Streamline your backend development with Express.js, the most popular web framework for Node.js. Learn to build RESTful APIs, handle distinct routes, manage middleware for request processing, and connect your application to a database.",
            "key_topics": ["Express.js Basics & Routing", "REST API Design Principles", "Middleware Implementation", "Database Integration (MongoDB/SQL)", "Error Handling"],
            "prerequisites": ["Basic Node.js and HTTP understanding."],
            "learning_outcomes": ["Build scalable web applications with Express.", "Design and implement RESTful APIs.", "Connect Node.js apps to a database.", "Implement robust error handling."],
            "estimated_duration": "5 Weeks (5-7 hours/week)",
            "content": """
                <h5>1. Express.js Framework</h5>
                <p>Express is a minimal and flexible Node.js web application framework that provides a robust set of features for web and mobile applications.</p>
                <ul>
                    <li><b>Middleware:</b> Functions that have access to the request object (req), the response object (res), and the next middleware function.</li>
                    <li><b>Routing:</b> Determining how an application responds to a client request to a particular endpoint.</li>
                </ul>
                
                <h5>2. Request & Response Cycle</h5>
                <p>Handling data from the client and sending back the appropriate status and data.</p>
                <ul>
                    <li><b>Request:</b> <code>req.params</code>, <code>req.query</code>, <code>req.body</code>.</li>
                    <li><b>Response:</b> <code>res.json()</code>, <code>res.send()</code>, <code>res.status()</code>.</li>
                </ul>
                
                <h5>3. Error Handling & Environment</h5>
                <p>Keep your app stable and secure.</p>
                <ul>
                    <li><b>Global Error Handler:</b> Middleware with four arguments <code>(err, req, res, next)</code>.</li>
                    <li><b>dotenv:</b> Manage configuration through environment variables.</li>
                </ul>
            """,
            "quiz": [
                {"question": "How do you install the Express framework using NPM?", "options": ["npm install express", "npm find express", "node install express", "express install"], "answer": 0},
                {"question": "What is 'middleware' in Express?", "options": ["A database", "A function that has access to the req and res objects", "A CSS file", "The main server file"], "answer": 1},
                {"question": "Which method is used to define a GET route in Express?", "options": ["app.fetch()", "app.get()", "app.post()", "app.receive()"], "answer": 1},
                {"question": "How do you access URL parameters like '/user/:id'?", "options": ["req.query", "req.params", "req.body", "req.url"], "answer": 1},
                {"question": "What does 'res.json()' do?", "options": ["Converts a JS object to JSON and sends it as the response", "Reads a JSON file", "Sets the status to 200", "Deletes a JSON object"], "answer": 0},
                {"question": "Which NPM package is commonly used to parse the request body?", "options": ["body-parser", "express-parser", "node-parser", "request-parser"], "answer": 0},
                {"question": "What is the purpose of 'next()' in middleware?", "options": ["To stop the execution", "To pass control to the next middleware function", "To send the response", "To restart the server"], "answer": 1},
                {"question": "How do you define an error-handling middleware?", "options": ["app.use((req, res) => {})", "app.use((err, req, res, next) => {})", "app.error(() => {})", "if (error) { ... }"], "answer": 1},
                {"question": "How do you serve static files (like images or CSS) in Express?", "options": ["app.static()", "app.use(express.static('public'))", "app.serveFiles()", "res.sendStatic()"], "answer": 1},
                {"question": "What does a 404 HTTP status code mean?", "options": ["Success", "Forbidden", "Not Found", "Internal Server Error"], "answer": 2},
                {"question": "Which method is used to send a specific HTTP status code?", "options": ["res.code()", "res.status()", "res.set()", "res.statusCode()"], "answer": 1},
                {"question": "What is 'CORS'?", "options": ["A types of database", "Cross-Origin Resource Sharing", "A routing method", "An encryption algorithm"], "answer": 1},
                {"question": "How do you read a query parameter like '?name=John'?", "options": ["req.params.name", "req.query.name", "req.body.name", "req.search.name"], "answer": 1},
                {"question": "What is the purpose of the 'dotenv' package?", "options": ["To style the app", "To load environment variables from a .env file", "To compress files", "To encrypt passwords"], "answer": 1},
                {"question": "Which HTTP method is typically used to update data?", "options": ["GET", "POST", "PUT", "DELETE"], "answer": 2},
                {"question": "How do you start an Express server on port 3000?", "options": ["app.start(3000)", "app.listen(3000)", "app.run(3000)", "server.go(3000)"], "answer": 1},
                {"question": "What is a 'Router' in Express?", "options": ["A hardware device", "A way to group related routes into a mini-app", "A type of loop", "A security feature"], "answer": 1},
                {"question": "What does 'req.headers' contain?", "options": ["The page title", "HTTP headers of the incoming request", "The user's password", "The server's version"], "answer": 1},
                {"question": "Which HTTP method is used for deleting a resource?", "options": ["REMOVE", "DELETE", "DROP", "UNSET"], "answer": 1},
                {"question": "What is the result of 'res.redirect('/home')'?", "options": ["It closes the server", "It sends the user's browser to the '/home' path", "It prints '/home' to the console", "It deletes the home page"], "answer": 1}
            ]
        },
        "advance": {
            "title": "Node.js: Microservices & Real-time",
            "introduction": "Architect scalable microservices, implement real-time communication with WebSockets (Socket.io), and secure your APIs.",
            "detailed_description": "Take your backend skills to the enterprise level. Learn how to break monolithic applications into microservices, implement real-time features using WebSockets, and secure your APIs with JWT authentication and rate limiting.",
            "key_topics": ["Microservices Architecture", "Real-time Communication (Socket.io)", "JWT Authentication & Security", "Performance Scaling & Clustering", "Redis Caching"],
            "prerequisites": ["Strong proficiency in Express.js and APIs."],
            "learning_outcomes": ["Design and deploy microservices.", "Build real-time chat or notification systems.", "Secure APIs using industry best practices.", "Scale Node.js applications across multiple cores."],
            "estimated_duration": "6 Weeks (6-8 hours/week)",
            "content": """
                <h5>1. Streams & Buffers</h5>
                <p>Handling large amounts of data efficiently without overwhelming the memory.</p>
                <ul>
                    <li><b>Streams:</b> Reading/writing data in chunks (Readable, Writable, Duplex, Transform).</li>
                    <li><b>Buffers:</b> Binary data storage in the V8 heap.</li>
                    <li><b>Pipe:</b> Connecting a readable stream to a writable stream.</li>
                </ul>
                
                <h5>2. Child Processes & Clustering</h5>
                <p>Node.js is single-threaded, but it can leverage multi-core systems.</p>
                <ul>
                    <li><b>Cluster Module:</b> Create multiple instances of Node.js to handle load.</li>
                    <li><b>Worker Threads:</b> Running CPU-intensive JS code in parallel threads.</li>
                </ul>
                
                <h5>3. Event Loop & Performance</h5>
                <p>Deep dive into the six phases of the event loop (timers, I/O, poll, check, etc.).</p>
            """,
            "quiz": [
                {"question": "Which stream type allows both reading and writing?", "options": ["Readable", "Writable", "Duplex", "Transform"], "answer": 2},
                {"question": "What is the primary purpose of the 'cluster' module?", "options": ["To group files", "To enable multi-core utilization by creating worker processes", "To install many packages", "To style the console"], "answer": 1},
                {"question": "How do you connect a readable stream to a writable stream?", "options": [".connect()", ".pipe()", ".link()", ".send()"], "answer": 1},
                {"question": "What is a 'Buffer' in Node.js?", "options": ["A type of error", "A way to store raw binary data outside the V8 heap", "A video player", "A database connector"], "answer": 1},
                {"question": "Which method is used to read data from a stream as it becomes available?", "options": [".on('data')", ".on('end')", ".read()", ".fetch()"], "answer": 0},
                {"question": "What is the 'Backpressure' problem in streams?", "options": ["A hardware failure", "When a readable stream produces data faster than a writable stream can consume it", "A network error", "A security leak"], "answer": 1},
                {"question": "What does 'process.nextTick()' do?", "options": ["Waits for 1 second", "Adds a callback to the 'next tick' of the event loop (before the next phase)", "Starts a timer", "Exits the process"], "answer": 1},
                {"question": "Which phase of the event loop handles 'setImmediate' callbacks?", "options": ["Timers", "Poll", "Check", "Close"], "answer": 2},
                {"question": "What is the difference between 'setImmediate' and 'setTimeout(fn, 0)'?", "options": ["No difference", "setImmediate is designed to execute after the current poll phase", "setTimeout is always faster", "setImmediate only works in browsers"], "answer": 1},
                {"question": "Which module allows running CPU-bound JS tasks in separate threads?", "options": ["cluster", "worker_threads", "fs", "child_process"], "answer": 1},
                {"question": "How do you catch unhandled promise rejections globally?", "options": ["process.on('unhandledRejection')", "process.on('error')", "window.onerror", "try...catch"], "answer": 0},
                {"question": "What is 'PM2'?", "options": ["A package manager", "A production process manager for Node.js", "A type of database", "A CSS pre-processor"], "answer": 1},
                {"question": "What is 'Memory Leak' in Node.js?", "options": ["Deleting files", "Unused memory that is not released by the garbage collector", "A fast computer", "A security feature"], "answer": 1},
                {"question": "Which method is used by a Transform stream to modify data?", "options": ["_read()", "_write()", "_transform()", "_pipe()"], "answer": 2},
                {"question": "What is 'Zero-downtime deployment'?", "options": ["Deploying without code", "Updating an app without stopping the service (using clusters/PM2)", "A 24/7 server", "A fast deployment"], "answer": 1},
                {"question": "What does the 'crypto' module provide?", "options": ["Coin mining", "Cryptographic functionality (hashes, HMAC, ciphers)", "File compression", "Graphing tools"], "answer": 1},
                {"question": "What is a 'Zombie Process'?", "options": ["A virus", "A completed process that still has an entry in the process table", "A slow computer", "A dead server"], "answer": 1},
                {"question": "How do you increase the default memory limit for Node.js?", "options": ["--max-old-space-size", "--memory-plus", "--limit-ram", "--v8-max"], "answer": 0},
                {"question": "What is the 'V8 Heap'?", "options": ["A type of sort", "The memory where Node.js stores objects and variables", "A stack of files", "A CSS property"], "answer": 1},
                {"question": "What is the purpose of 'stream.finished()'?", "options": ["To close the computer", "To signal when a stream is no longer readable or writable", "To delete the stream", "To print the data"], "answer": 1}
            ]
        }
    },
    "mongodb": {
        "beginner": {
            "title": "MongoDB: NoSQL Basics",
            "introduction": "MongoDB is a document-oriented NoSQL database that provides high performance and high availability.",
            "detailed_description": "Dive into the world of NoSQL databases with MongoDB. Understand how to store data in flexible, JSON-like documents, perform CRUD operations, and manage collections. This course is the starting point for building scalable, high-performance applications.",
            "key_topics": ["NoSQL Concepts", "BSON Document Structure", "CRUD Operations", "Collections & Databases", "Basic Queries"],
            "prerequisites": ["Basic understanding of JSON and Database concepts."],
            "learning_outcomes": ["Understand the difference between SQL and NoSQL.", "Design and create MongoDB documents and collections.", "Perform Create, Read, Update, and Delete operations.", "Write basic queries to retrieve data."],
            "estimated_duration": "3 Weeks (3-5 hours/week)",
            "content": """
                <h5>1. NoSQL & Document-Oriented Storage</h5>
                <p>MongoDB is a NoSQL database that stores data in flexible, JSON-like BSON documents.</p>
                <ul>
                    <li><b>Document Model:</b> Data is stored as documents (similar to JSON objects) rather than rows and columns.</li>
                    <li><b>BSON:</b> Binary JSON - MongoDB's data format that extends JSON with additional types (Date, ObjectId, Binary).</li>
                    <li><b>Collections:</b> Groups of documents (like tables in SQL, but schema-less).</li>
                    <li><b>Databases:</b> Container for collections.</li>
                    <li><b>Schema Flexibility:</b> Documents in the same collection can have different fields.</li>
                    <li><b>Why NoSQL?</b> Scalability, flexibility, performance for certain use cases (real-time apps, big data).</li>
                </ul>
                
                <h5>2. CRUD Operations</h5>
                <p>Create, Read, Update, and Delete - the fundamental database operations.</p>
                <ul>
                    <li><b>Create:</b> <code>db.collection.insertOne({name: "John", age: 30})</code> or <code>insertMany([...])</code></li>
                    <li><b>Read:</b> <code>db.collection.find({age: {$gt: 25}})</code> - Query with filters. <code>findOne()</code> for single document.</li>
                    <li><b>Update:</b> <code>db.collection.updateOne({name: "John"}, {$set: {age: 31}})</code> - Modify existing documents.</li>
                    <li><b>Delete:</b> <code>db.collection.deleteOne({name: "John"})</code> or <code>deleteMany({})</code></li>
                    <li><b>Query Operators:</b> <code>$gt</code>, <code>$lt</code>, <code>$in</code>, <code>$and</code>, <code>$or</code> for complex queries.</li>
                </ul>
                
                <h5>3. Data Modeling & Schema Design</h5>
                <p>How to structure your data in MongoDB for optimal performance.</p>
                <ul>
                    <li><b>Embedding:</b> Store related data in a single document (denormalization). Good for one-to-few relationships.</li>
                    <li><b>Referencing:</b> Store references to documents in other collections (like foreign keys). Good for one-to-many or many-to-many.</li>
                    <li><b>ObjectId:</b> Unique identifier automatically generated for each document (<code>_id</code> field).</li>
                    <li><b>Best Practice:</b> Design schema based on how you'll query the data, not just how it's structured.</li>
                </ul>
                
                <h5>4. Indexing for Performance</h5>
                <p>Indexes improve query performance by allowing MongoDB to quickly locate documents.</p>
                <ul>
                    <li><b>Create Index:</b> <code>db.collection.createIndex({name: 1})</code> - 1 for ascending, -1 for descending.</li>
                    <li><b>Compound Index:</b> Index on multiple fields. <code>createIndex({name: 1, age: -1})</code></li>
                    <li><b>Unique Index:</b> Ensures field values are unique across the collection.</li>
                    <li><b>Trade-off:</b> Indexes speed up reads but slow down writes.</li>
                </ul>
            """,
            "quiz": [
                {"question": "What does NoSQL stand for?", "options": ["No SQL at all", "Not only SQL", "Next-generation SQL", "None of the above"], "answer": 1},
                {"question": "How is data stored in MongoDB?", "options": ["Tables and Rows", "BSON Documents", "CSV Files", "XML"], "answer": 1},
                {"question": "Which command is used to insert a single document?", "options": ["add()", "insert()", "insertOne()", "create()"], "answer": 2},
                {"question": "What is a 'Collection' in MongoDB?", "options": ["A types of index", "A group of documents", "A database server", "A backup file"], "answer": 1},
                {"question": "What is the unique identifier automatically added to every document?", "options": ["_id", "uuid", "pk", "document_id"], "answer": 0},
                {"question": "Which operator is used for 'greater than' in queries?", "options": ["$more", "$gt", "$greater", "$high"], "answer": 1},
                {"question": "What does BSON stand for?", "options": ["Basic Serial Object Notation", "Binary JSON", "Big Storage Object Network", "Boolean String Object Name"], "answer": 1},
                {"question": "How do you find all documents in a collection named 'users'?", "options": ["db.users.all()", "db.users.find()", "db.users.get()", "db.users.list()"], "answer": 1},
                {"question": "Which method is used to remove a document?", "options": ["remove()", "drop()", "deleteOne()", "clear()"], "answer": 2},
                {"question": "How do you count the number of documents in a collection?", "options": ["count()", "size()", "countDocuments()", "length()"], "answer": 2},
                {"question": "What is the purpose of the '$set' operator in an update?", "options": ["To delete a field", "To replace or add a field with a value", "To sort the data", "To create a yeni database"], "answer": 1},
                {"question": "Which format is used for MongoDB query language?", "options": ["Plain Text", "JavaScript-like objects", "SQL strings", "Python lists"], "answer": 1},
                {"question": "How do you select only specific fields in a find() query?", "options": ["Filtering", "Projection", "Indexing", "Sorting"], "answer": 1},
                {"question": "Which operator is used to check if a value is in an array?", "options": ["$inside", "$exists", "$in", "$contains"], "answer": 2},
                {"question": "How do you sort results in ascending order by 'age'?", "options": ["sort({age: 1})", "sort({age: -1})", "orderBy('age')", "asc('age')"], "answer": 0},
                {"question": "What does a 1 in a projection signify?", "options": ["Exclude the field", "Include the field", "Sort descending", "Primary key"], "answer": 1},
                {"question": "How do you limit the number of results returned?", "options": ["top(n)", "limit(n)", "range(n)", "filter(n)"], "answer": 1},
                {"question": "What is the 'mongo' shell?", "options": ["A graphical UI", "An interactive JS interface to MongoDB", "A backup tool", "A security layer"], "answer": 1},
                {"question": "Which command deletes an entire collection?", "options": ["db.collection.delete()", "db.collection.drop()", "db.collection.remove()", "db.collection.clear()"], "answer": 1},
                {"question": "What is the default port for MongoDB?", "options": ["27017", "3306", "5432", "8080"], "answer": 0}
            ]
        },
        "intermediate": {
            "title": "MongoDB: Indexing & Performance",
            "introduction": "Optimize your MongoDB queries and ensure your database scales with your application.",
            "detailed_description": "Optimize your MongoDB performance with indexing and the aggregation framework. Learn how to design efficient schemas, handle relationships between documents, and perform complex data analysis using aggregation pipelines.",
            "key_topics": ["Aggregation Framework", "Indexing Strategies", "Schema Design (Embedding vs Referencing)", "Data Modeling", "Query Optimization"],
            "prerequisites": ["Basic MongoDB knowledge."],
            "learning_outcomes": ["Build complex data processing pipelines.", "Create and manage indexes for performance.", "Design effective data models.", "Analyze query performance."],
            "estimated_duration": "4 Weeks (4-6 hours/week)",
            "content": """
                <h5>1. Aggregation Framework</h5>
                <p>The aggregation framework processes documents and returns computed results. It’s used for data analysis, reporting, and transformation.</p>
                <ul>
                    <li><code>$match</code>: Filters documents (like WHERE in SQL).</li>
                    <li><code>$group</code>: Groups documents by a field and calculates aggregates (like SUM, AVG).</li>
                    <li><code>$project</code>: Reshapes documents (renaming, adding, or removing fields).</li>
                </ul>
                
                <h5>2. Indexing for Performance</h5>
                <p>Indexes make queries fast by avoiding full collection scans.</p>
                <ul>
                    <li><b>Single & Compound:</b> Indexing one or many fields.</li>
                    <li><b>Multikey:</b> Indexing arrays.</li>
                    <li><b>Covered Query:</b> When all requested fields are in the index.</li>
                </ul>
                
                <h5>3. Data Modeling</h5>
                <p>Understand when to <b>Embed</b> (nesting) vs <b>Reference</b> (linking) based on access patterns.</p>
            """,
            "quiz": [
                {"question": "What is the primary purpose of an index in MongoDB?", "options": ["To encrypt data", "To improve query performance", "To back up the database", "To delete old data"], "answer": 1},
                {"question": "Which aggregation stage is used to filter documents?", "options": ["$filter", "$match", "$group", "$where"], "answer": 1},
                {"question": "What does the '$group' stage do?", "options": ["Groups documents by a shared value and performs calculations", "Sorts the documents", "Deletes duplicates", "Renames the collection"], "answer": 0},
                {"question": "How do you create a single-field index on 'email'?", "options": ["db.users.index({email: 1})", "db.users.createIndex({email: 1})", "db.users.addIndex('email')", "db.users.setIndex({email: 1})"], "answer": 1},
                {"question": "What is a 'Compound Index'?", "options": ["An index that is hard to read", "An index on multiple fields", "An index on an array", "A private index"], "answer": 1},
                {"question": "Which stage is used to rename or remove fields in an aggregation?", "options": ["$rename", "$project", "$set", "$clean"], "answer": 1},
                {"question": "What does a TTL (Time-To-Live) index do?", "options": ["Speeds up queries", "Automatically deletes documents after a certain period", "Counts documents", "Secures the collection"], "answer": 1},
                {"question": "In data modeling, what is 'Embedding'?", "options": ["Linking to another document via ID", "Storing related data inside a single document", "Hiding data", "Encrypting data"], "answer": 1},
                {"question": "Which operator is used to 'flatten' an array in an aggregation pipeline?", "options": ["$flatten", "$unwind", "$expand", "$split"], "answer": 1},
                {"question": "What is the '$sum' operator used for in a '$group' stage?", "options": ["To count or add up values", "To find the average", "To find the highest value", "To sort data"], "answer": 0},
                {"question": "How do you see the execution plan of a query?", "options": [".plan()", ".explain()", ".debug()", ".show()"], "answer": 1},
                {"question": "What is the benefit of a 'Covered Query'?", "options": ["It is more secure", "The query can be satisfied entirely using an index without reading documents", "It uses less CPU", "It works only on small datasets"], "answer": 1},
                {"question": "Which aggregation stage allows you to sort results?", "options": ["$orderBy", "$sort", "$arrange", "$sequence"], "answer": 1},
                {"question": "What is a 'Text Index' used for?", "options": ["Storing long strings", "Searching for words within string content", "Formatting text", "Indexing numbers"], "answer": 1},
                {"question": "How do you perform a 'Left Outer Join' in MongoDB aggregation?", "options": ["$join", "$lookup", "$connect", "$merge"], "answer": 1},
                {"question": "What is the maximum size of a single MongoDB document?", "options": ["2MB", "16MB", "64MB", "No limit"], "answer": 1},
                {"question": "Which indexing strategy is best for sorted queries on multiple fields?", "options": ["Single index", "Compound index", "Hashed index", "Multikey index"], "answer": 1},
                {"question": "What does the '$limit' stage do in a pipeline?", "options": ["Restricts the number of documents passed to the next stage", "Speeds up the CPU", "Deletes fields", "Filters data"], "answer": 0},
                {"question": "Which of these is a valid way to reference data in another collection?", "options": ["Embedding", "DBRefs or Manual References (Manual ID linking)", "Using SQL", "Copying data"], "answer": 1},
                {"question": "What is 'Schema Validation' in MongoDB?", "options": ["Checking the size of the DB", "Enforcing rules on the structure of documents in a collection", "A security patch", "A type of index"], "answer": 1}
            ]
        },
        "advance": {
            "title": "MongoDB: Sharding & Replication",
            "introduction": "Build high-availability systems using Replica Sets and scale horizontally with Sharding.",
            "detailed_description": "Scale your MongoDB deployment with Sharding and Replication. Master the concepts of high availability, fault tolerance, and horizontal scaling. This course covers configuring Replica Sets, setting up Sharded Clusters, and ensuring data consistency with transactions.",
            "key_topics": ["Replica Sets & High Availability", "Sharding & Horizontal Scaling", "ACID Transactions", "Cluster Administration", "Security Best Practices"],
            "prerequisites": ["Intermediate MongoDB knowledge."],
            "learning_outcomes": ["Deploy and manage highly available Replica Sets.", "Scale databases horizontally using Sharding.", "Implement multi-document transactions.", "Administer and secure MongoDB clusters."],
            "estimated_duration": "5 Weeks (5-7 hours/week)",
            "content": """
                <h5>1. Replication & High Availability</h5>
                <p>MongoDB uses Replica Sets to provide redundancy and ensure data is always available, even if some nodes fail.</p>
                <ul>
                    <li><b>Election:</b> How the primary node is chosen among secondaries.</li>
                    <li><b>OpLog:</b> A capped collection that keeps a rolling history of all data changes.</li>
                </ul>
                
                <h5>2. Sharding & Horizontal Scaling</h5>
                <p>Sharding is the process of storing data records across multiple machines and is MongoDB’s approach to meeting the demands of data growth.</p>
                <ul>
                    <li><b>Shard Key:</b> Determines how data is distributed.</li>
                    <li><b>Chunks:</b> Subsets of sharded data managed by the balancer.</li>
                </ul>
                
                <h5>3. Transactions & Consistency</h5>
                <p>MongoDB supports multi-document ACID transactions, allowing you to perform complex operations with reliability.</p>
            """,
            "quiz": [
                {"question": "What is the primary role of a 'Replica Set'?", "options": ["To speed up writes", "To provide high availability and data redundancy", "To encrypt the database", "To store log files"], "answer": 1},
                {"question": "What is 'Sharding' in MongoDB?", "options": ["Deleting data", "Horizontal scaling by distributing data across multiple servers", "Vertical scaling by adding RAM", "A type of indexing"], "answer": 1},
                {"question": "Which node in a Replica Set handles all write operations by default?", "options": ["Secondary", "Primary", "Arbiter", "Hidden"], "answer": 1},
                {"question": "What is a 'Shard Key'?", "options": ["A password", "A field that determines how data is distributed across shards", "The primary key of a collection", "An encryption key"], "answer": 1},
                {"question": "What does ACID stand for in the context of transactions?", "options": ["Atomicity, Consistency, Isolation, Durability", "Access, Control, Input, Data", "Automated, Cloud, Integrated, Direct", "Accuracy, Complexity, Integrity, Design"], "answer": 0},
                {"question": "What is the 'Oplog' used for?", "options": ["Storing user login info", "Recording all operations that modify the database for replication", "Caching queries", "Storing system logs"], "answer": 1},
                {"question": "What is an 'Arbiter' in a Replica Set?", "options": ["A node that stores data", "A node that participates in elections but does not store data", "The node that handles writes", "A backup server"], "answer": 1},
                {"question": "What is 'Vertical Scaling'?", "options": ["Adding more servers", "Increasing the capacity (CPU/RAM) of a single server", "Indexing columns", "Sharding"], "answer": 1},
                {"question": "Which of these is a requirement for multi-document transactions in MongoDB?", "options": ["Must be a single-node setup", "Must be a Replica Set or Sharded Cluster", "Must use only one collection", "Must have no indexes"], "answer": 1},
                {"question": "What is 'GridFS' used for?", "options": ["Storing small JSON files", "Storing and retrieving files that exceed the BSON-document size limit of 16MB", "Managing users", "Generating reports"], "answer": 1},
                {"question": "What does a 'Read Preference' setting control?", "options": ["How the user reads the UI", "Which node in a replica set the client reads data from", "The speed of the disk", "The font of the queries"], "answer": 1},
                {"question": "What is the purpose of the 'Balancer' in a sharded cluster?", "options": ["To check passwords", "To ensure chunks are distributed evenly across shards", "To manage memory", "To backup data"], "answer": 1},
                {"question": "How do you start a transaction in MongoDB (using a driver)?", "options": ["session.startTransaction()", "db.begin()", "transaction.on()", "sql.begin()"], "answer": 0},
                {"question": "Which isolation level does MongoDB provide by default for single-document operations?", "options": ["Read Uncommitted", "Read Committed", "Serializable", "Repeatable Read"], "answer": 1},
                {"question": "What is the WiredTiger engine?", "options": ["A virus", "The default storage engine for MongoDB", "A web server", "A JS compiler"], "answer": 1},
                {"question": "What is 'Causal Consistency'?", "options": ["Random consistency", "Ensures that related operations are seen in the same order across the cluster", "Immediate writes", "No consistency"], "answer": 1},
                {"question": "What is a 'Delayed' member in a replica set?", "options": ["A slow server", "A member that maintains a copy of data but lags behind the primary by a fixed period", "A broken node", "A node waiting for an update"], "answer": 1},
                {"question": "What utility is used to monitor MongoDB performance in real-time?", "options": ["mongostat", "mongobackup", "mongosearch", "mongoedit"], "answer": 0},
                {"question": "What is 'Journaling' used for?", "options": ["Writing a blog", "Ensuring data recovery in case of a crash", "Profiling queries", "Indexing"], "answer": 1},
                {"question": "Which command is used to check the status of a replica set?", "options": ["rs.status()", "rs.check()", "db.status()", "replica.info()"], "answer": 0}
            ]
        }
    },
    "docker": {
        "beginner": {
            "title": "Docker: Images & Containers",
            "introduction": "Learn to containerize applications, write custom Dockerfiles, and manage image versions in registries.",
            "detailed_description": "Learn the fundamentals of containerization with Docker. Understand the difference between VMs and containers, write Dockerfiles to build custom images, and manage containers using the Docker CLI. This course is essential for modern DevOps practices.",
            "key_topics": ["Containerization vs Virtualization", "Dockerfiles & Image Building", "Docker CLI Commands", "Container Lifecycle", "Docker Hub"],
            "prerequisites": ["Basic command-line proficiency."],
            "learning_outcomes": ["Build and run Docker containers.", "Write Dockerfiles for various applications.", "Manage images and containers via CLI.", "Push and pull images from Docker Registry."],
            "estimated_duration": "3 Weeks (3-5 hours/week)",
            "content": """
                <h5>1. Virtualization vs Containerization</h5>
                <p>Virtualization creates a full OS instance, while Containerization shares the host OS kernel and packages only the application and its dependencies.</p>
                <ul>
                    <li><b>Containers:</b> Lightweight, standalone, and executable packages of software.</li>
                    <li><b>Images:</b> Read-only blueprints used to create containers.</li>
                </ul>
                
                <h5>2. Dockerfiles</h5>
                <p>A Dockerfile is a text document that contains all the commands a user could call on the command line to assemble an image.</p>
                <ul>
                    <li><code>FROM</code>: The base image.</li>
                    <li><code>COPY / ADD</code>: Bring files from host to image.</li>
                    <li><code>RUN</code>: Execute commands during build time.</li>
                    <li><code>CMD</code>: The default command to run when the container starts.</li>
                </ul>
                
                <h5>3. Basic CLI Commands</h5>
                <p>Interact with Docker using the terminal.</p>
                <ul>
                    <li><code>docker build</code>: Create an image from a Dockerfile.</li>
                    <li><code>docker run</code>: Start a container from an image.</li>
                    <li><code>docker ps</code>: List running containers.</li>
                </ul>
            """,
            "quiz": [
                {"question": "What is the primary difference between a VM and a container?", "options": ["VMs use more RAM", "Containers share the host OS kernel", "VMs are faster", "There is no difference"], "answer": 1},
                {"question": "Which file is used to define how a Docker image is built?", "options": ["docker-compose.yml", "Dockerfile", "package.json", "ImageFile"], "answer": 1},
                {"question": "Which command is used to create an image from a Dockerfile?", "options": ["docker create", "docker build", "docker run", "docker ship"], "answer": 1},
                {"question": "What does the 'FROM' instruction in a Dockerfile do?", "options": ["Specifies where the user is from", "Sets the base image for the build", "Copies files", "Sets the working directory"], "answer": 1},
                {"question": "Which command lists all running containers?", "options": ["docker list", "docker ps", "docker containers", "docker show"], "answer": 1},
                {"question": "What is an 'Image' in Docker?", "options": ["A photo of the app", "A read-only blueprint for containers", "A running process", "A type of network"], "answer": 1},
                {"question": "How do you stop a running container?", "options": ["docker kill", "docker stop", "docker end", "docker delete"], "answer": 1},
                {"question": "Which Dockerfile instruction specifies the command to run at startup?", "options": ["RUN", "CMD", "ENTRY", "START"], "answer": 1},
                {"question": "What is 'Docker Hub'?", "options": ["A hardware device", "A public registry for sharing Docker images", "The help center", "A type of container"], "answer": 1},
                {"question": "Which instruction is used to copy files from the host to the image?", "options": ["GET", "COPY", "PUSH", "SEND"], "answer": 1},
                {"question": "What does the 'EXPOSE' instruction do?", "options": ["Deletes a port", "Informs Docker that the container listens on the specified network ports at runtime", "Makes the image public", "Shows the code"], "answer": 1},
                {"question": "How do you remove a stopped container?", "options": ["docker rm", "docker rmi", "docker clear", "docker delete"], "answer": 0},
                {"question": "What is the benefit of 'Layering' in Docker images?", "options": ["It makes images prettier", "It enables caching and reduces build time", "It makes them harder to hack", "It increases file size"], "answer": 1},
                {"question": "Which command pulls an image from Docker Hub?", "options": ["docker get", "docker pull", "docker fetch", "docker download"], "answer": 1},
                {"question": "What is a 'Registry' in the context of Docker?", "options": ["A database of users", "A storage and distribution system for named Docker images", "A list of running apps", "A settings file"], "answer": 1},
                {"question": "Which flag is used to run a container in the background (detached mode)?", "options": ["-b", "-d", "-bg", "-hidden"], "answer": 1},
                {"question": "How do you check the logs of a container?", "options": ["docker see", "docker logs", "docker print", "docker history"], "answer": 1},
                {"question": "What is the purpose of the '.dockerignore' file?", "options": ["To ignore Docker commands", "To exclude files and directories from the build context", "To speed up the internet", "To hide errors"], "answer": 1},
                {"question": "Which command removes a Docker image?", "options": ["docker rm", "docker rmi", "docker delete-img", "docker destroy"], "answer": 1},
                {"question": "What is a 'Tag' in Docker images?", "options": ["A social media feature", "A label used to specify different versions of an image", "A type of comment", "A security key"], "answer": 1}
            ]
        },
        "intermediate": {
            "title": "Docker: Docker Compose",
            "introduction": "Orchestrate multi-container applications (DB, API, Web) using Docker Compose and manage shared network/volumes.",
            "detailed_description": "Orchestrate multi-container applications using Docker Compose. Learn to manage networking between containers, persist data with volumes, and streamline your development workflow. This course takes you beyond single containers to complex application stacks.",
            "key_topics": ["Docker Compose", "Multi-Container Orchestration", "Networking (Bridge, Host)", "Volumes & Data Persistence", "Environment Variables"],
            "prerequisites": ["Basic Docker knowledge."],
            "learning_outcomes": ["Define and run multi-container apps with Docker Compose.", "Manage persistent data using Volumes.", "Configure container networking.", "Optimize development workflows with Compose."],
            "estimated_duration": "4 Weeks (4-6 hours/week)",
            "content": """
                <h5>1. Docker Compose</h5>
                <p>Docker Compose is a tool for defining and running multi-container Docker applications. You use a YAML file to configure your application’s services.</p>
                <ul>
                    <li><code>services</code>: Defines the containers (e.g., web, db).</li>
                    <li><code>networks</code>: Connects containers for internal communication.</li>
                    <li><code>volumes</code>: Persists data across container restarts.</li>
                </ul>
                
                <h5>2. Volumes & Persistent Data</h5>
                <p>Data in a container is lost when the container is deleted. Volumes are the preferred mechanism for persisting data.</p>
                <ul>
                    <li><b>Volumes:</b> Managed by Docker, stored on the host.</li>
                    <li><b>Bind Mounts:</b> Link a specific host path to a container path.</li>
                </ul>
                
                <h5>3. Container Networking</h5>
                <p>Learn how containers communicate with each other and the outside world.</p>
                <ul>
                    <li><b>Bridge:</b> The default network type for standalone containers.</li>
                    <li><b>Host:</b> The container shares the host’s networking namespace.</li>
                </ul>
            """,
            "quiz": [
                {"question": "Which tool is used to run multi-container Docker applications?", "options": ["Docker Build", "Docker Compose", "Docker Hub", "Docker Swarm"], "answer": 1},
                {"question": "What is the default file name for Docker Compose?", "options": ["docker.yml", "docker-compose.yml", "compose.docker", "services.yml"], "answer": 1},
                {"question": "How do you start all services defined in a compose file?", "options": ["docker-compose start", "docker-compose up", "docker-compose run", "docker-compose launch"], "answer": 1},
                {"question": "In Docker Compose, what does 'services' define?", "options": ["The help menu", "The individual containers and their configurations", "The network speed", "The computer's name"], "answer": 1},
                {"question": "What happens to data inside a container when the container is removed?", "options": ["It is saved to the desktop", "It is deleted unless stored in a volume/mount", "It is moved to the cloud", "It stays there"], "answer": 1},
                {"question": "What is a 'Volume' in Docker?", "options": ["A measure of sound", "A mechanism for persisting data generated by and used by Docker containers", "A type of image", "A code editor"], "answer": 1},
                {"question": "What is the command to stop and remove all resources created by 'docker-compose up'?", "options": ["docker-compose stop", "docker-compose down", "docker-compose delete", "docker-compose remove"], "answer": 1},
                {"question": "Which instruction connects a host folder to a container folder?", "options": ["Links", "Volumes (Bind Mounts)", "Bridges", "Ports"], "answer": 1},
                {"question": "What is the difference between a Volume and a Bind Mount?", "options": ["Volumes are managed by Docker; Bind Mounts depend on host directory structure", "No difference", "Bind Mounts are faster", "Volumes are only for databases"], "answer": 0},
                {"question": "Which command checks the status of services in a Docker Compose project?", "options": ["docker-compose stats", "docker-compose ps", "docker-compose list", "docker-compose check"], "answer": 1},
                {"question": "What is the purpose of the 'networks' key in docker-compose.yml?", "options": ["To set up the internet", "To define how containers communicate with each other", "To limit bandwidth", "To encrypt traffic"], "answer": 1},
                {"question": "What does 'depends_on' do in Docker Compose?", "options": ["Sets the app's price", "Defines the order in which services are started", "Installs dependencies", "Links to GitHub"], "answer": 1},
                {"question": "Which Docker network type is used for a single-host container to use the host's IP directly?", "options": ["Bridge", "Host", "None", "Overlay"], "answer": 1},
                {"question": "What is a 'Bridge Network'?", "options": ["A physical cable", "The default private network created by Docker for containers on the same host", "A type of VPN", "A cloud network"], "answer": 1},
                {"question": "Which flag is used with 'docker-compose up' to build images before starting?", "options": ["--force", "--build", "--new", "--update"], "answer": 1},
                {"question": "How do you access the environment variables of a machine in Docker Compose?", "options": ["Using the 'env' key", "Using the 'environment' key", "It happens automatically", "Using 'vars'"], "answer": 1},
                {"question": "What is 'Docker Compose V2'?", "options": ["The second version, integrated into the 'docker' command as 'docker compose'", "A separate paid tool", "An image editor", "A database"], "answer": 0},
                {"question": "Which command validates the docker-compose.yml file?", "options": ["docker-compose check", "docker-compose config", "docker-compose valid", "docker-compose test"], "answer": 1},
                {"question": "What does 'ports: - 8080:80' mean in Docker Compose?", "options": ["Delete port 80", "Map host port 8080 to container port 80", "Use port 8080 for both", "Disable port 80"], "answer": 1},
                {"question": "How do you scale a service to 3 instances using Docker Compose?", "options": ["docker-compose up --scale web=3", "docker-compose build 3", "docker-compose add web=3", "docker-compose run web x3"], "answer": 0}
            ]
        },
        "advance": {
            "title": "Docker: K8s Orchestration",
            "introduction": "Scale containers globally, manage deployments with Kubernetes pods, and implement automated self-healing clusters.",
            "detailed_description": "Master container orchestration at scale. Explore advanced Docker features like multi-stage builds for smaller images, container security best practices, and an introduction to orchestration tools like Docker Swarm and Kubernetes.",
            "key_topics": ["Multi-stage Builds", "Container Security", "Docker Swarm", "Introduction to Kubernetes", "Image Optimization"],
            "prerequisites": ["Intermediate Docker knowledge."],
            "learning_outcomes": ["Optimize Docker images using multi-stage builds.", "Secure containerized applications.", "Understand container orchestration concepts.", "Deploy services using Docker Swarm."],
            "estimated_duration": "5 Weeks (5-7 hours/week)",
            "content": """
                <h5>1. Multi-stage Builds</h5>
                <p>Multi-stage builds allow you to use multiple <code>FROM</code> statements in a single Dockerfile, drastically reducing the final image size by leaving out unnecessary build tools.</p>
                <ul>
                    <li><b>Copy from stages:</b> Use <code>COPY --from=stageName</code> to transfer only the final artifacts.</li>
                </ul>
                
                <h5>2. Container Security</h5>
                <p>Run containers securely in production environments.</p>
                <ul>
                    <li><b>Non-root user:</b> Never run containers as the root user.</li>
                    <li><b>Docker Secrets:</b> Manage sensitive data like passwords and API keys securely.</li>
                </ul>
                
                <h5>3. Orchestration: Swarm & K8s</h5>
                <p>Orchestration tools manage clusters of containers across multiple hosts.</p>
                <ul>
                    <li><b>Docker Swarm:</b> The native orchestration tool for Docker.</li>
                    <li><b>Kubernetes (K8s):</b> An industry-standard system for automating deployment, scaling, and management of containerized apps.</li>
                </ul>
            """,
            "quiz": [
                {"question": "What is the primary benefit of multi-stage builds?", "options": ["To make the code faster", "To reduce the final image size by excluding build-time dependencies", "To use multiple languages", "To encrypt the Dockerfile"], "answer": 1},
                {"question": "What is the native orchestration tool for Docker?", "options": ["Kubernetes", "Docker Swarm", "Docker Compose", "Docker Hub"], "answer": 1},
                {"question": "Why should you avoid running containers as a root user?", "options": ["It is slower", "Security risk - if the container is compromised, the attacker has root access to the host", "It uses more disk space", "Docker doesn't allow it"], "answer": 1},
                {"question": "How do you copy a file from a previous stage in a multi-stage build?", "options": ["COPY", "COPY --from=<stage>", "GET --from=<stage>", "MOVE --stage=<stage>"], "answer": 1},
                {"question": "What is 'Docker Secret' used for?", "options": ["Hiding the code", "Securely storing sensitive information like passwords and API keys", "Encrypting the image", "A private chat for developers"], "answer": 1},
                {"question": "Which tool is commonly used to orchestrate thousands of containers at scale?", "options": ["Docker Desktop", "Kubernetes", "PM2", "Gunicorn"], "answer": 1},
                {"question": "What is a 'Resource Limit' in Docker?", "options": ["The price of the app", "Setting constraints on CPU and memory usage for a container", "Limiting the number of users", "Restricting the number of files"], "answer": 1},
                {"question": "What does the 'HEALTHCHECK' instruction do in a Dockerfile?", "options": ["Checks the computer's temperature", "Tells Docker how to test if the container is still working", "Checks for updates", "Prints 'OK' to the console"], "answer": 1},
                {"question": "What is 'Container Breakout'?", "options": ["A feature for fast exit", "A security vulnerability where an attacker escapes the container to the host", "A type of load balancing", "Stopping a container"], "answer": 1},
                {"question": "Which of these is a container scanning tool to find vulnerabilities in images?", "options": ["Trivy", "Photoshop", "Notepad", "Wireshark"], "answer": 0},
                {"question": "What is 'Docker Content Trust' (DCT)?", "options": ["A paid feature", "A system for signing and verifying the integrity of Docker images", "A backup system", "A user review system"], "answer": 1},
                {"question": "What is the purpose of 'Docker Scan' command?", "options": ["To find images on the web", "To scan local images for security vulnerabilities", "To check the internet speed", "To scan QR codes"], "answer": 1},
                {"question": "In Kubernetes, what is the smallest deployable unit?", "options": ["Container", "Pod", "Service", "Node"], "answer": 1},
                {"question": "What is 'Self-healing' in orchestration?", "options": ["Fixing the code automatically", "Automatically restarting or replacing failed containers", "Reinstalling the OS", "Deleting corrupted data"], "answer": 1},
                {"question": "What is 'Blue-Green Deployment'?", "options": ["Changing the UI colors", "A deployment strategy with two identical environments for zero-downtime updates", "A type of database", "Deploying to the cloud"], "answer": 1},
                {"question": "What is 'Horizontal Pod Autoscaling' (HPA)?", "options": ["Increasing pod size", "Increasing or decreasing the number of pods based on CPU/memory usage", "Moving pods to different servers", "Backing up pods"], "answer": 1},
                {"question": "What is the purpose of a 'Sidecar' container?", "options": ["A backup container", "A container that runs alongside the main app container in a pod to provide extra functionality", "A container for the driver", "A small container"], "answer": 1},
                {"question": "What is 'Ingress' in Kubernetes?", "options": ["A type of disk", "An API object that manages external access to the services in a cluster (typically HTTP)", "The exit command", "A database connector"], "answer": 1},
                {"question": "What does 'kubectl' do?", "options": ["Compiles code", "The command-line tool for interacting with a Kubernetes cluster", "Starts a web server", "Installs Docker"], "answer": 1},
                {"question": "Which of these is a way to reduce image size?", "options": ["Use a larger base image", "Use multi-stage builds and alpine-based images", "Add more libraries", "Include the source code"], "answer": 1}
            ]
        }
    },
    "typescript": {
        "beginner": {
            "title": "Typescript: Static Types & Interfaces",
            "introduction": "Add type safety to your JS code, define structured data with Interfaces, and work with Enums for cleaner logic.",
            "detailed_description": "Enhance your JavaScript development with TypeScript. Learn how to add static typing to your code, catch errors early, and define clear contracts using Interfaces and Types. this course is perfect for JS developers wanting to write more robust code.",
            "key_topics": ["Static Typing Basics", "Interfaces & Type Aliases", "Enums & Tuples", "TypeScript Compiler (tsc)", "Type Inference"],
            "prerequisites": ["Solid JavaScript knowledge."],
            "learning_outcomes": ["Write type-safe JavaScript code.", "Define and use Interfaces for object structures.", "Configure the TypeScript compiler.", "Migrate JS projects to TS."],
            "estimated_duration": "3 Weeks (3-5 hours/week)",
            "content": """
                <h5>1. Static Typing</h5>
                <p>TypeScript adds optional static typing to JavaScript. This helps catch errors during development rather than at runtime.</p>
                <ul>
                    <li><b>Primitive Types:</b> <code>string</code>, <code>number</code>, <code>boolean</code>.</li>
                    <li><b>Arrays & Tuples:</b> Typed collections and fixed-length arrays.</li>
                    <li><b>Any & Unknown:</b> Handling dynamic content safely.</li>
                </ul>
                
                <h5>2. Interfaces & Types</h5>
                <p>Define the 'shape' of an object to ensure consistency across your application.</p>
                <ul>
                    <li><b>Interfaces:</b> Best for defining object structures.</li>
                    <li><b>Enums:</b> A way to define a set of named constants.</li>
                </ul>
                
                <h5>3. Compiling TypeScript</h5>
                <p>Browsers cannot run TypeScript directly. You must use the TypeScript Compiler (<code>tsc</code>) to transpile it into JavaScript.</p>
            """,
            "quiz": [
                {"question": "What is the main benefit of TypeScript over JavaScript?", "options": ["It runs faster in the browser", "It adds static type checking to catch errors early", "It uses less memory", "It doesn't require a compiler"], "answer": 1},
                {"question": "Which tool is used to convert TypeScript into JavaScript?", "options": ["node", "tsc", "npm", "gcc"], "answer": 1},
                {"question": "How do you define a variable 'age' as a number in TypeScript?", "options": ["let age = number", "let age: number", "number age", "let age := number"], "answer": 1},
                {"question": "What does 'Static Typing' mean?", "options": ["Types are checked during execution", "Types are checked at compile-time", "Types never change", "Types are only for strings"], "answer": 1},
                {"question": "Which keyword is used to define the shape of an object?", "options": ["shape", "interface", "struct", "object"], "answer": 1},
                {"question": "What is a 'Tuple' in TypeScript?", "options": ["A types of loop", "An array with a fixed number of elements whose types are known", "A large database", "A private variable"], "answer": 1},
                {"question": "What is the purpose of the 'any' type?", "options": ["To make the code more secure", "To opt-out of type checking for a variable", "To define a string", "To create a loop"], "answer": 1},
                {"question": "Which of these is the correct way to define an enum?", "options": ["enum Colors { Red, Green }", "let Colors = enum(Red, Green)", "const Colors = ['Red', 'Green']", "type Colors = Enum"], "answer": 0},
                {"question": "What does 'transpilation' mean?", "options": ["Deleting code", "Converting source code from one high-level language to another (e.g., TS to JS)", "Running code in a VM", "Uploading code to a server"], "answer": 1},
                {"question": "What is 'tsconfig.json' used for?", "options": ["To store user passwords", "To specify the root files and the compiler options for a project", "To style the UI", "To manage NPM packages"], "answer": 1},
                {"question": "Which type allows a variable to be either a string or a number?", "options": ["StringNumber", "string | number", "string & number", "mixed"], "answer": 1},
                {"question": "What is an 'Interface' in TypeScript?", "options": ["A graphical UI", "A syntactical contract that defines the structure of an object", "A type of class", "A database connection"], "answer": 1},
                {"question": "How do you mark a property as optional in an interface?", "options": ["Using the 'optional' keyword", "Using a question mark (?) after the property name", "Setting it to null", "Using a '!' mark"], "answer": 1},
                {"question": "What is the result of 'tsc index.ts'?", "options": ["It runs the file", "It generates an index.js file", "It deletes the file", "It opens the browser"], "answer": 1},
                {"question": "Which type is used for a function that does not return a value?", "options": ["null", "void", "empty", "undefined"], "answer": 1},
                {"question": "What is 'Type Inference'?", "options": ["Guessing the user's name", "The compiler automatically determining the type of a variable", "A type of error", "A security breach"], "answer": 1},
                {"question": "What is the 'unknown' type?", "options": ["A type that doesn't exist", "A type-safe counterpart to 'any'", "A type for private data", "An error code"], "answer": 1},
                {"question": "How do you define a Readonly property in an interface?", "options": ["using 'const'", "using the 'readonly' prefix", "using 'final'", "it is not possible"], "answer": 1},
                {"question": "Which command initializes a new TypeScript configuration file?", "options": ["tsc start", "tsc --init", "npm init ts", "node init"], "answer": 1},
                {"question": "Is TypeScript a superset or a subset of JavaScript?", "options": ["Subset", "Superset", "It is an entirely different language", "None of the above"], "answer": 1}
            ]
        },
        "intermediate": {
            "title": "Typescript: Generics & Unions",
            "introduction": "Build reusable and flexible components using Generics and handle complex data types with Union and Intersection types.",
            "detailed_description": "Level up your TypeScript skills with Generics and advanced types. Learn how to build reusable components that work with a variety of data types, and master Union and Intersection types for modeling complex data structures.",
            "key_topics": ["Generics (Functions & Interfaces)", "Union & Intersection Types", "Type Guards & Narrowing", "Utility Types (Partial, Pick, Omit)", "Type Assertions"],
            "prerequisites": ["Basic TypeScript knowledge."],
            "learning_outcomes": ["Create flexible, reusable components with Generics.", "Handle complex data scenarios with Union/Intersection types.", "Use Utility Types to transform existing types.", "Implement Type Guards for runtime safety."],
            "estimated_duration": "4 Weeks (4-6 hours/week)",
            "content": """
                <h5>1. Generics</h5>
                <p>Generics allow you to create reusable components that work with a variety of types while still maintaining type safety.</p>
                <ul>
                    <li><b>Generic Functions:</b> <code>identity&lt;T&gt;(arg: T): T</code>.</li>
                    <li><b>Generic Interfaces:</b> Define structures with variable types.</li>
                </ul>
                
                <h5>2. Union & Intersection Types</h5>
                <p>Handle complex data requirements by combining simple types.</p>
                <ul>
                    <li><b>Union (<code>|</code>):</b> A value that can be one of several types.</li>
                    <li><b>Intersection (<code>&amp;</code>):</b> Combines multiple types into one.</li>
                    <li><b>Type Guards:</b> Functions that narrowing down the type of a variable.</li>
                </ul>
                
                <h5>3. Utility Types</h5>
                <p>TypeScript provides several utility types to facilitate common type transformations.</p>
                <ul>
                    <li><code>Partial&lt;T&gt;</code>: Makes all properties optional.</li>
                    <li><code>Pick&lt;T, K&gt;</code>: Selects a subset of properties.</li>
                    <li><code>Omit&lt;T, K&gt;</code>: Removes a subset of properties.</li>
                </ul>
            """,
            "quiz": [
                {"question": "What is the primary purpose of Generics in TypeScript?", "options": ["To make the code harder to read", "To create reusable components that work with a variety of types while maintaining type safety", "To speed up the computer", "To delete old types"], "answer": 1},
                {"question": "Which symbol is used to define a Union type?", "options": ["&", "|", "^", "$"], "answer": 1},
                {"question": "What does an Intersection type (&) do?", "options": ["It selects one of two types", "It combines multiple types into one", "It excludes a type", "It creates a loop"], "answer": 1},
                {"question": "What is the purpose of the 'Partial<T>' utility type?", "options": ["It deletes half of the properties", "It makes all properties of an interface optional", "It renames properties", "It makes all properties required"], "answer": 1},
                {"question": "Which utility type allows you to construct a type by picking a set of properties K from T?", "options": ["Select", "Pick", "Omit", "Partial"], "answer": 1},
                {"question": "What is a 'Type Guard' in TypeScript?", "options": ["A security firewall", "A special function or check that narrow down the type of an object within a specific scope", "A constant variable", "An error handler"], "answer": 1},
                {"question": "What is the syntax for a generic function named 'echo'?", "options": ["function echo(T arg)", "function echo<T>(arg: T)", "function echo[T](arg: T)", "function echo{T}(arg: T)"], "answer": 1},
                {"question": "Which utility type removes properties from a type?", "options": ["Delete", "Remove", "Omit", "Exclude"], "answer": 2},
                {"question": "What does 'Record<K, T>' do?", "options": ["Records audio", "Constructs an object type with property keys K and value type T", "Stores data in a database", "Prints the type to console"], "answer": 1},
                {"question": "What is the purpose of 'Readonly<T>'?", "options": ["To hide a type", "To make all properties of a type unchangeable (immutable)", "To speed up file reading", "To prevent the app from crashing"], "answer": 1},
                {"question": "How do you narrow a type using 'typeof'?", "options": ["if (typeof x === 'string')", "if (x is string)", "if (x.type === 'string')", "type check x"], "answer": 0},
                {"question": "What operator is used to check if a property exists in an object for type narrowing?", "options": ["exists", "has", "in", "check"], "answer": 2},
                {"question": "Can Generics be used with classes?", "options": ["No, only with functions", "Yes, to create type-safe flexible classes", "Yes, but they are deprecated", "Only in the advance level"], "answer": 1},
                {"question": "What is the result of applying 'Omit<Todo, \"description\">' to an interface?", "options": ["Adds description", "Returns a new type with all properties of Todo EXCEPT description", "Deletes the Todo interface", "Renames description"], "answer": 1},
                {"question": "What is 'Literal Type' in TypeScript?", "options": ["A type that is very long", "A type that represents a specific, exact value (e.g., \"success\" | \"error\")", "A type for literal text only", "A type for old JS code"], "answer": 1},
                {"question": "Which utility type constructs a type from T by excluding all properties that are assignable to U?", "options": ["Exclude", "Extract", "Omit", "Partial"], "answer": 0},
                {"question": "What is 'Type Aliasing'?", "options": ["Giving a type a different name", "Hiding a type", "Deleting a type", "A type of error"], "answer": 0},
                {"question": "How do you define an Intersection of two interfaces User and Admin?", "options": ["User | Admin", "User & Admin", "User + Admin", "User ^ Admin"], "answer": 1},
                {"question": "Which utility type extracts properties from T that are assignable to U?", "options": ["Extract", "Exclude", "Pick", "Omit"], "answer": 0},
                {"question": "What symbol is used for the 'keyof' operator?", "options": ["key", "keyof", "property", "list"], "answer": 1}
            ]
        },
        "advance": {
            "title": "Typescript: Utility Types & Config",
            "introduction": "Master advanced utility types like Pick/Partial, implement custom decorators, and optimize the TS compiler configuration.",
            "detailed_description": "Become a TypeScript expert by mastering advanced features. Explore Conditional Types, Mapped Types, and Decorators. Learn how to fine-tune your project configuration for maximum type safety and build cleaner, more maintainable large-scale applications.",
            "key_topics": ["Advanced Utility Types", "Conditional & Mapped Types", "Decorators", "Advanced tsconfig settings", "Ambient Declarations (.d.ts)"],
            "prerequisites": ["Intermediate TypeScript knowledge."],
            "learning_outcomes": ["Perform complex type transformations.", "Use Decorators for meta-programming.", "Optimize TypeScript configuration for large projects.", "Write type definitions for external libraries."],
            "estimated_duration": "5 Weeks (5-7 hours/week)",
            "content": """
                <h5>1. Advanced Type Transformations</h5>
                <p>Master the most powerful features of the TypeScript type system to create highly dynamic and safe codebases.</p>
                <ul>
                    <li><b>Conditional Types:</b> <code>T extends U ? X : Y</code> (logic inside types).</li>
                    <li><b>Mapped Types:</b> Transform an existing type into a new one by iterating over keys.</li>
                    <li><b>Template Literal Types:</b> Build string types using template literal syntax.</li>
                </ul>
                
                <h5>2. Decorators</h5>
                <p>Decorators provide a way to add both annotations and a meta-programming syntax for class declarations and members.</p>
                <ul>
                    <li><b>Class Decorators:</b> Observed or modified class definitions.</li>
                    <li><b>Method Decorators:</b> Intercept and modify method execution.</li>
                </ul>
                
                <h5>3. Advanced Configuration</h5>
                <p>Enforce the highest level of type safety using <code>strict</code> mode and custom compiler options.</p>
            """,
            "quiz": [
                {"question": "What is a 'Conditional Type' in TypeScript?", "options": ["A type that only works on Tuesdays", "A type that selects one of two possible types based on a condition expressed as an inheritance check", "A type for if-statements", "An error type"], "answer": 1},
                {"question": "How do you define a Decorator in TypeScript?", "options": ["Using the # symbol", "Using the @ symbol prefix", "Using the decorator keyword", "By inheriting from a Decorator class"], "answer": 1},
                {"question": "What is a 'Mapped Type'?", "options": ["A type for maps/dictionaries", "A type that creates a new type by transforming properties of an existing type", "A type for GPS data", "A type of array"], "answer": 1},
                {"question": "Which instruction in tsconfig.json enables all strict type-checking options?", "options": ["\"check\": true", "\"strict\": true", "\"safe\": true", "\"noErrors\": true"], "answer": 1},
                {"question": "What is 'Module Augmentation'?", "options": ["Buying more RAM", "A way to add members to an existing module's scope", "Deleting a module", "A type of import"], "answer": 1},
                {"question": "Which keyword is used within a conditional type to refer to a type that is being inferred?", "options": ["infer", "get", "find", "capture"], "answer": 0},
                {"question": "What is a 'Template Literal Type'?", "options": ["A types of HTML template", "A type that allows you to use string template syntax to build new string literal types", "A type for console.log", "A type for old JS code"], "answer": 1},
                {"question": "Which decorator type can be used to observe, modify, or replace a method definition?", "options": ["Class Decorator", "Property Decorator", "Method Decorator", "Parameter Decorator"], "answer": 2},
                {"question": "What is the 'Exclude<T, U>' utility type used for?", "options": ["To include U in T", "To construct a type by excluding from T all type members that are assignable to U", "To delete U", "To rename T"], "answer": 1},
                {"question": "What does 'ReturnType<T>' do?", "options": ["It sends a value back", "It constructs a type consisting of the return type of a function type T", "It closes a function", "It counts the items"], "answer": 1},
                {"question": "What is 'Discriminated Union'?", "options": ["A type for CSS", "A pattern where you use a common property with literal types to narrow down a union type", "A type of error", "A secret society"], "answer": 1},
                {"question": "How do you enable experimental support for decorators in tsconfig.json?", "options": ["\"decorators\": true", "\"experimentalDecorators\": true", "\"meta\": true", "\"useDecorators\": true"], "answer": 1},
                {"question": "What is 'NonNullable<T>'?", "options": ["A type that must be zero", "A type constructed by excluding null and undefined from T", "A type for numbers", "A type of loop"], "answer": 1},
                {"question": "What does 'InstanceType<T>' construct?", "options": ["A new class", "A type consisting of the instance type of a constructor function type T", "A random object", "A copy of a type"], "answer": 1},
                {"question": "What is 'Global Augmentation'?", "options": ["Global warming", "Adding declarations to the global scope from within a module", "A type of global variable", "A security risk"], "answer": 1},
                {"question": "Which operator is used for 'indexed access types' (e.g., T[K])?", "options": [".", "[]", "->", "::"], "answer": 1},
                {"question": "What is the purpose of 'never' type in conditional types?", "options": ["To mean it should always work", "To represent a branch that should be removed or is impossible", "To declare a string", "To restart the app"], "answer": 1},
                {"question": "What is 'Ambient Declaration'?", "options": ["A CSS property", "A declaration that describes the 'shape' of existing JS code (usually .d.ts files)", "A type of sound", "A local variable"], "answer": 1},
                {"question": "Which of these is a way to create a type that is a string, but only specific strings built from other types?", "options": ["Enums", "Interfaces", "Template Literal Types", "Classes"], "answer": 2},
                {"question": "What is 'Awaited<T>' used for?", "options": ["Waiting for a user", "Unwrapping a Promise type (getting the type it resolves to)", "Pausing the execution", "Catching errors"], "answer": 1}
            ]
        }
    },
    "machine learning": {
        "beginner": {
            "title": "ML: Regression & KNN",
            "introduction": "Introduction to Supervised Learning, mastering Linear Regression, and implementing the K-Nearest Neighbors classifier.",
            "detailed_description": "Start your journey into Machine Learning with fundamental algorithms. Understand the difference between Supervised and Unsupervised learning, master Linear Regression for predicting continuous values, and implement KNN for classification tasks.",
            "key_topics": ["Supervised vs Unsupervised Learning", "Linear Regression", "Cost Functions & Gradient Descent", "K-Nearest Neighbors (KNN)", "Model Evaluation Metrics"],
            "prerequisites": ["Basic Python & Mathematics (Linear Algebra/Calculus basics)."],
            "learning_outcomes": ["Understand core ML concepts.", "Build and evaluate Regression models.", "Implement KNN for classification.", "Preprocess data for machine learning."],
            "estimated_duration": "4 Weeks (5-7 hours/week)",
            "content": """
                <h5>1. What is Machine Learning?</h5>
                <p>Machine Learning is a field of artificial intelligence that uses statistical techniques to give computer systems the ability to 'learn' from data without being explicitly programmed.</p>
                <ul>
                    <li><b>Supervised:</b> Learning from labeled data (Regression for numbers, Classification for categories).</li>
                    <li><b>Unsupervised:</b> Finding patterns in unlabeled data (Clustering).</li>
                    <li><b>Reinforcement:</b> Learning through rewards and punishments.</li>
                </ul>
                
                <h5>2. Regression & Evaluation</h5>
                <p>Linear Regression predicts a continuous outcome based on input features.</p>
                <ul>
                    <li><b>MSE:</b> Mean Squared Error - averages the squares of the errors.</li>
                    <li><b>RMSE:</b> Root Mean Squared Error - the square root of MSE.</li>
                </ul>
                
                <h5>3. K-Nearest Neighbors (KNN)</h5>
                <p>A simple algorithm that stores all available cases and classifies new cases based on a similarity measure (e.g., distance functions).</p>
            """,
            "quiz": [
                {"question": "What is the primary goal of Machine Learning?", "options": ["To write better code", "To enable computers to learn from data to make predictions or decisions", "To speed up the internet", "To store more data"], "answer": 1},
                {"question": "What are the three main types of Machine Learning?", "options": ["Fast, Slow, Medium", "Supervised, Unsupervised, Reinforcement", "Front-end, Back-end, Full-stack", "Local, Regional, Global"], "answer": 1},
                {"question": "Which type of learning uses labeled data?", "options": ["Unsupervised", "Supervised", "Reinforcement", "Deep Learning"], "answer": 1},
                {"question": "What is 'Linear Regression' used for?", "options": ["Grouping similar items", "Predicting continuous numerical values", "Play games", "Sorting files"], "answer": 1},
                {"question": "In ML, what does 'Classification' predict?", "options": ["Continuous numbers", "Discrete categories or labels", "Weather patterns", "Future prices"], "answer": 1},
                {"question": "What is 'Unsupervised Learning' typically used for?", "options": ["Predicting the stock market", "Discovering hidden patterns or groupings in data", "Driving autonomous cars", "Winning chess"], "answer": 1},
                {"question": "Which evaluation metric measures the average of the squares of errors?", "options": ["MAE", "MSE", "Accuracy", "Recall"], "answer": 1},
                {"question": "What does a lower MSE value indicate?", "options": ["Better model performance (smaller errors)", "Worse model performance", "No change", "More data is needed"], "answer": 0},
                {"question": "What is the K in K-Nearest Neighbors (KNN)?", "options": ["Kilobytes", "The number of nearest neighbors to consider", "Keyboard", "Knowledge"], "answer": 1},
                {"question": "Which of these is a supervised learning algorithm?", "options": ["K-Means", "Linear Regression", "PCA", "Genetic Algorithms"], "answer": 1},
                {"question": "What is 'Feature' in Machine Learning?", "options": ["An individual measurable property or characteristic of a phenomenon being observed", "A bug in the code", "A new update", "The final result"], "answer": 0},
                {"question": "What is 'Label' in Supervised Learning?", "options": ["The name of the company", "The target output or result we want to predict", "A comment in the code", "A CSS class"], "answer": 1},
                {"question": "What is a 'Training Set'?", "options": ["A set of weights in a gym", "The subset of data used to train the model", "The final application", "The user's manual"], "answer": 1},
                {"question": "What is 'Overfitting' (basic concept)?", "options": ["When a model is too small", "When a model learns the training data too well, including its noise and outliers", "When the data is perfect", "When the model is fast"], "answer": 1},
                {"question": "Which algorithm is commonly used for basic classification tasks?", "options": ["Linear Regression", "K-Nearest Neighbors", "Bubble Sort", "Quick Sort"], "answer": 1},
                {"question": "What does 'Accuracy' measure?", "options": ["The speed of the model", "The ratio of correctly predicted observations to the total observations", "The file size", "The number of variables"], "answer": 1},
                {"question": "What is 'Mean Absolute Error' (MAE)?", "options": ["The absolute value of the sum", "The average of the absolute differences between predictions and actual values", "A type of database error", "A random number"], "answer": 1},
                {"question": "Which of these is an example of Unsupervised Learning?", "options": ["Spam Detection", "Customer Segmentation (Grouping similar customers)", "House Price Prediction", "Image Labeling"], "answer": 1},
                {"question": "What is a 'Decision Boundary'?", "options": ["A rule for deleting data", "A surface or line that separates different classes in a classification problem", "The end of the file", "A user agreement"], "answer": 1},
                {"question": "Why do we use separate training and testing sets?", "options": ["To double the data", "To evaluate how well the model generalizes to new, unseen data", "Because it is required by law", "To make it harder"], "answer": 1}
            ]
        },
        "intermediate": {
            "title": "ML: Random Forests & SVM",
            "introduction": "Build ensemble models with Random Forests, understand Support Vector Machines, and implement model cross-validation.",
            "detailed_description": "Advance your ML skills with powerful algorithms like Random Forests and SVMs. Learn about Ensemble methods to improve model accuracy and stability. Discover Unsupervised learning techniques like K-Means clustering and Dimensionality Reduction with PCA.",
            "key_topics": ["Support Vector Machines (SVM)", "Decision Trees & Random Forests", "Ensemble Methods", "K-Means Clustering", "Principal Component Analysis (PCA)"],
            "prerequisites": ["Basic ML algorithms."],
            "learning_outcomes": ["Build robust classification models with SVM and Random Forests.", "Group data using K-Means clustering.", "Reduce data dimensionality with PCA.", "Tune hyperparameters for better performance."],
            "estimated_duration": "5 Weeks (6-8 hours/week)",
            "content": """
                <h5>1. Classification & Ensembles</h5>
                <p>Advanced algorithms for predicting categories and improving model accuracy.</p>
                <ul>
                    <li><b>Logistic Regression:</b> Predicts the probability of a binary outcome.</li>
                    <li><b>SVM:</b> Finds the optimal hyperplane that separates data classes with the maximum margin.</li>
                    <li><b>Random Forest:</b> An ensemble of decision trees that improves prediction stability.</li>
                </ul>
                
                <h5>2. Unsupervised: Clustering & PCA</h5>
                <p>Discovering structure in data without predefined labels.</p>
                <ul>
                    <li><b>K-Means:</b> Partitions data into K distinct clusters.</li>
                    <li><b>PCA:</b> Principal Component Analysis - reduces the number of features while preserving variance.</li>
                </ul>
                
                <h5>3. Model Tuning</h5>
                <p>Avoiding common pitfalls like <b>Overfitting</b> (high variance) and <b>Underfitting</b> (high bias) using Cross-Validation.</p>
            """,
            "quiz": [
                {"question": "How does Logistic Regression differ from Linear Regression?", "options": ["Linear is faster", "Logistic is used for classification (binary outcomes), while Linear is for regression", "They are the same", "Logistic uses more memory"], "answer": 1},
                {"question": "What is the main idea behind a Support Vector Machine (SVM)?", "options": ["To average the data", "To find the hyperplane that maximizes the margin between classes", "To create a circle around the data", "To ignore outliers"], "answer": 1},
                {"question": "What is a 'Random Forest'?", "options": ["A file storage system", "An ensemble learning method that uses multiple decision trees", "A type of database", "A random number generator"], "answer": 1},
                {"question": "What is the purpose of K-Means clustering?", "options": ["To predict future prices", "To partition n observations into K clusters in which each observation belongs to the cluster with the nearest mean", "To sort the data alphabetically", "To delete duplicates"], "answer": 1},
                {"question": "What does PCA (Principal Component Analysis) help with?", "options": ["Adding more features", "Dimensionality reduction while keeping most of the data's variance", "Encrypting the data", "Correcting spelling errors"], "answer": 1},
                {"question": "What is 'Overfitting'?", "options": ["When a model is too simple", "When a model learns the training data and noise so well that it fails to generalize to new data", "When the model is under construction", "When the data is too large"], "answer": 1},
                {"question": "What is 'Bias' in the Bias-Variance tradeoff?", "options": ["The speed of the model", "Error due to overly simplistic assumptions in the learning algorithm", "A types of computer bug", "The name of the scientist"], "answer": 1},
                {"question": "What is 'Variance' in the Bias-Variance tradeoff?", "options": ["The total size of the data", "Error due to the model's sensitivity to small fluctuations in the training set", "The number of categories", "A type of network"], "answer": 1},
                {"question": "What is 'Ensemble Learning'?", "options": ["Learning in a group", "Combining multiple models to achieve better predictive performance than could be obtained from any of the constituent models alone", "A single large model", "Learning from music"], "answer": 1},
                {"question": "Which validation technique involves splitting data into k subsets and using one as the test set in rotation?", "options": ["Random Split", "k-Fold Cross-Validation", "Sequential testing", "Binary split"], "answer": 1},
                {"question": "In K-Means, how is the 'K' determined?", "options": ["It is always 10", "Using the Elbow Method or business requirements", "By checking the file size", "Automatically by the computer"], "answer": 1},
                {"question": "What is the 'Kernel Trick' in SVM?", "options": ["A way to hide code", "A method to project data into higher dimensions to make it linearly separable", "A sorting algorithm", "A type of compression"], "answer": 1},
                {"question": "Which of these is a Boosting algorithm?", "options": ["QuickBoost", "XGBoost", "PowerBoost", "MegaBoost"], "answer": 1},
                {"question": "What is a 'Confusion Matrix'?", "options": ["A matrix that is hard to read", "A table used to evaluate the performance of a classification model", "A type of error log", "A 3D image"], "answer": 1},
                {"question": "What does 'F1-Score' represent?", "options": ["The speed of the train", "A balance between Precision and Recall", "The total number of samples", "A type of error"], "answer": 1},
                {"question": "What is 'Hyperparameter Tuning'?", "options": ["Optimizing the internal weights", "Optimizing parameters that are set before the learning process begins (e.g., K in KNN)", "Buying a better GPU", "Cleaning the data"], "answer": 1},
                {"question": "What is 'Underfitting'?", "options": ["When the model is too complex", "When the model is too simple to capture the underlying pattern of the data", "When the data is too small", "When the training is too fast"], "answer": 1},
                {"question": "Which algorithm is iterative and used for clustering?", "options": ["Linear Regression", "K-Means", "Merge Sort", "Linked List"], "answer": 1},
                {"question": "What is 'Regularization' used for in ML?", "options": ["Making the model legal", "Preventing overfitting by adding a penalty for complexity", "Speeding up the training", "Formatting the text"], "answer": 1},
                {"question": "What is the difference between a bagging (e.g. Random Forest) and boosting (e.g. XGBoost)?", "options": ["Bagging builds models in parallel; Boosting builds them sequentially to correct previous errors", "They are the same", "Bagging is only for numbers", "Boosting is only for images"], "answer": 0}
            ]
        },
        "advance": {
            "title": "ML: Neural Networks",
            "introduction": "Deep dive into Deep Learning architectures, building neural networks with TensorFlow/PyTorch, and mastering Backpropagation.",
            "detailed_description": "Enter the world of Deep Learning. Understand the architecture of Artificial Neural Networks, how they learn via Backpropagation, and explore specialized architectures like CNNs for image processing. Build your first neural network using modern frameworks.",
            "key_topics": ["Artificial Neural Networks (ANN)", "Backpropagation & Activation Functions", "Convolutional Neural Networks (CNN)", "Deep Learning Frameworks (TensorFlow/PyTorch)", "Overfitting & Regularization"],
            "prerequisites": ["Strong understanding of ML algorithms."],
            "learning_outcomes": ["Design and train Neural Networks.", "Understand the mathematics behind Backpropagation.", "Build CNNs for image classification.", "Use TensorFlow or PyTorch for deep learning projects."],
            "estimated_duration": "6 Weeks (7-9 hours/week)",
            "content": """
                <h5>1. Deep Learning Foundations</h5>
                <p>Deep Learning is a subset of Machine Learning based on Artificial Neural Networks with representation learning.</p>
                <ul>
                    <li><b>ANN:</b> Artificial Neural Networks inspired by biological brains.</li>
                    <li><b>Activation Functions:</b> ReLU, Sigmoid, and Softmax add non-linearity to the network.</li>
                    <li><b>Backpropagation:</b> The algorithm used to calculate the gradient of the loss function.</li>
                </ul>
                
                <h5>2. Specialized Architectures</h5>
                <p>Learn about networks designed for specific data types.</p>
                <ul>
                    <li><b>CNN:</b> Convolutional Neural Networks - best for image processing.</li>
                    <li><b>RNN / LSTM:</b> Recurrent Neural Networks - used for sequential data like text or speech.</li>
                </ul>
                
                <h5>3. Advanced Deep Learning</h5>
                <p>Explore concepts like <b>Transfer Learning</b> (using pre-trained models) and <b>Generative Adversarial Networks (GANs)</b>.</p>
            """,
            "quiz": [
                {"question": "What are Artificial Neural Networks (ANN) inspired by?", "options": ["Financial markets", "The biological nervous system", "Fast food chains", "Ocean currents"], "answer": 1},
                {"question": "Which of these is a common activation function?", "options": ["ReLU", "Add", "Subtract", "Multiply"], "answer": 0},
                {"question": "What does CNN stand for?", "options": ["Computer Network Node", "Convolutional Neural Network", "Centralized Node Network", "Cloud Network Native"], "answer": 1},
                {"question": "Which architecture is best suited for sequential data like time series or natural language?", "options": ["Linear Regression", "RNN (Recurrent Neural Network)", "K-Means", "CNN"], "answer": 1},
                {"question": "What is 'Backpropagation'?", "options": ["Deleting the previous step", "The central mechanism by which neural networks learn (adjusting weights based on error)", "A way to print the code", "A backup system"], "answer": 1},
                {"question": "What is 'Transfer Learning'?", "options": ["Learning in a different school", "Taking a pre-trained model and fine-tuning it for a new, related task", "Moving data between servers", "Copying someone else's code"], "answer": 1},
                {"question": "What is the purpose of a 'Hidden Layer' in a neural network?", "options": ["To hide the data from hackers", "To perform intermediate computations and extract features", "To store the user's password", "To slow down the process"], "answer": 1},
                {"question": "What is 'Overfitting' in deep learning?", "options": ["When the model is too small", "When the model performs exceptionally well on training data but poorly on unseen data", "When the model is perfectly accurate", "When the training takes too long"], "answer": 1},
                {"question": "Which activation function is most commonly used in the hidden layers of deep networks?", "options": ["Sigmoid", "ReLU", "Step", "Linear"], "answer": 1},
                {"question": "What is a 'Layer' in a neural network?", "options": ["A types of cake", "A collection of neurons that process inputs and pass them to the next set of neurons", "A line of code", "A file directory"], "answer": 1},
                {"question": "What is 'Dropout' in neural networks?", "options": ["A student leaving school", "A regularization technique where randomly selected neurons are ignored during training", "A connection error", "Deleting data"], "answer": 1},
                {"question": "What does the 'Softmax' function do in the output layer of a classifier?", "options": ["Turns the output into a string", "Turns the outputs into a probability distribution that sums to 1", "Clears the memory", "Saves the file"], "answer": 1},
                {"question": "What is 'Learning Rate'?", "options": ["The speed of the user's internet", "A hyperparameter that controls how much to change the model in response to the estimated error each time the model weights are updated", "The time it takes to learn", "The number of users"], "answer": 1},
                {"question": "Which tool is commonly used to build deep learning models?", "options": ["Photoshop", "TensorFlow", "Excel", "Notepad"], "answer": 1},
                {"question": "What is an 'Epoch' in deep learning training?", "options": ["A long period of time", "One complete pass of the entire training dataset through the neural network", "A type of database", "A security key"], "answer": 1},
                {"question": "What is 'GAN' stand for in ML?", "options": ["General Area Network", "Generative Adversarial Network", "Global Action Node", "Generic App Name"], "answer": 1},
                {"question": "Which architecture uses 'Convolution' layers to extract features from images?", "options": ["RNN", "CNN", "LSTM", "SVM"], "answer": 1},
                {"question": "What is the 'Vanishing Gradient Problem'?", "options": ["When the internet is slow", "When gradients become so small that the weights are no longer updated effectively during training", "A type of UI bug", "When the data disappears"], "answer": 1},
                {"question": "What is 'Data Augmentation'?", "options": ["Buying more storage", "Artificially increasing the diversity of the training set by applying transformations like rotation or flipping", "Writing more code", "Using a calculator"], "answer": 1},
                {"question": "In NLP, what is a 'Transformer'?", "options": ["A robot", "A deep learning architecture that uses self-attention mechanisms to process sequential data in parallel", "An electrical device", "A file converter"], "answer": 1}
            ]
        }
    },
    "git": {
        "beginner": {
            "title": "Git: Version Control Basics",
            "introduction": "Learn the essentials of Git, the world's most popular version control system. Track changes, collaborate, and manage your code history.",
            "detailed_description": "Master the fundamentals of Git. In this course, you will learn how to initialize repositories, track file changes, commit your work, and view your project's history. These skills are essential for any developer working on software projects.",
            "key_topics": ["Git Initialization", "Staging & Committing", "Git Status & Log", "Ignoring Files (.gitignore)", "Undoing Changes"],
            "prerequisites": ["Basic command-line knowledge."],
            "learning_outcomes": ["Initialize and configure Git repositories.", "Track and commit changes to your code.", "View and understand commit history.", "Ignore unwanted files using .gitignore."],
            "estimated_duration": "2 Weeks (2-4 hours/week)",
            "content": """
                <h5>1. What is Version Control?</h5>
                <p>Version control systems (VCS) are tools that help track changes to source code over time.</p>
                <ul>
                    <li><b>Git:</b> A distributed version control system.</li>
                    <li><b>Repository (Repo):</b> A folder where your project and its history are stored.</li>
                </ul>

                <h5>2. Basic Commands</h5>
                <ul>
                    <li><code>git init</code>: Initialize a new Git repository.</li>
                    <li><code>git status</code>: Check the state of your working directory.</li>
                    <li><code>git add Isfilename></code>: Stage a file for the next commit.</li>
                    <li><code>git commit -m "message"</code>: Save your staged changes with a descriptive message.</li>
                    <li><code>git log</code>: View the commit history.</li>
                </ul>
            """,
            "quiz": [
                {"question": "What command initializes a new Git repository?", "options": ["git start", "git new", "git init", "git create"], "answer": 2},
                {"question": "How do you check the status of your files?", "options": ["git info", "git check", "git status", "git state"], "answer": 2},
                {"question": "Which command saves your changes to the history?", "options": ["git save", "git commit", "git store", "git record"], "answer": 1},
                {"question": "What is the staging area?", "options": ["A place to dance", "An intermediate area where changes are prepared before committing", "The final storage", "A backup folder"], "answer": 1},
                {"question": "How do you view the history of commits?", "options": ["git history", "git log", "git past", "git timeline"], "answer": 1}
            ]
        },
        "intermediate": {
            "title": "Git: Branching & Merging",
            "introduction": "Unlock the power of parallel development with branches and learn how to merge code changes effectively.",
            "detailed_description": "Learn how to work with branches to isolate new features or bug fixes. Understand the merging process, how to handle merge conflicts, and best practices for keeping your history clean.",
            "key_topics": ["Branching Strategies", "Merging & Fast-forward", "Resolving Conflicts", "Stashing Changes", "Tags"],
            "prerequisites": ["Git Basics"],
            "learning_outcomes": ["Create, switch, and delete branches.", "Merge branches and resolve conflicts.", "Use git stash to save incomplete work.", "Tag important points in history."],
            "estimated_duration": "2 Weeks (3-5 hours/week)",
            "content": """
                <h5>1. Branching</h5>
                <p>Branches allow you to diverge from the main line of development and continue to do work without messing with that main line.</p>
                <ul>
                    <li><code>git branch Isname></code>: Create a new branch.</li>
                    <li><code>git checkout Isname></code>: Switch to a branch.</li>
                    <li><code>git merge Isname></code>: Merge a branch into the current branch.</li>
                </ul>

                <h5>2. Resolving Conflicts</h5>
                <p>Conflicts occur when Git cannot automatically resolve differences in code between two commits.</p>
            """,
            "quiz": [
                {"question": "Which command creates a new branch?", "options": ["git new-branch", "git branch", "git checkout -b", "Both B and C"], "answer": 3},
                {"question": "How do you switch to an existing branch?", "options": ["git switch", "git checkout", "git move", "Both A and B"], "answer": 3},
                {"question": "What happens when you merge a branch?", "options": ["It deletes the branch", "It combines the history of that branch into the current one", "It overwrites everything", "It creates a zip file"], "answer": 1},
                {"question": "What is a merge conflict?", "options": ["A fight between developers", "When Git cannot automatically reconcile differences", "A server error", "A virus"], "answer": 1},
                {"question": "What does 'git stash' do?", "options": ["Deletes changes", "Temporarily shelves changes so you can work on something else", "Commits changes", "Pushes to remote"], "answer": 1}
            ]
        },
        "advance": {
            "title": "Git: GitHub & Collaboration",
            "introduction": "Collaborate with others using GitHub, manage remote repositories, and master Pull Requests.",
            "detailed_description": "Take your Git skills to the cloud. Learn how to work with remote repositories on GitHub, push and pull code, fork projects, and contribute via Pull Requests. We'll also cover advanced Git workflows.",
            "key_topics": ["Remote Repositories", "Push & Pull", "GitHub Flow", "Pull Requests & Code Review", "Forking"],
            "prerequisites": ["Git Branching"],
            "learning_outcomes": ["Connect local repos to GitHub.", "Push and pull code changes.", "Create and manage Pull Requests.", "Contribute to open source projects."],
            "estimated_duration": "3 Weeks (4-6 hours/week)",
            "content": """
                <h5>1. Remotes & GitHub</h5>
                <p>Remotes are versions of your project that are hosted on the internet or other network.</p>
                <ul>
                    <li><code>git remote add origin Isurl></code>: Add a remote.</li>
                    <li><code>git push origin main</code>: Upload changes.</li>
                    <li><code>git pull origin main</code>: Download and merge changes.</li>
                </ul>

                <h5>2. Workflows</h5>
                <p>Collaborating involves Pull Requests (PRs), code reviews, and forks.</p>
            """,
            "quiz": [
                {"question": "What is 'origin' in Git?", "options": ["The start of time", "The default name for your remote repository", "A special branch", "Your computer"], "answer": 1},
                {"question": "Which command uploads your changes to GitHub?", "options": ["git upload", "git push", "git send", "git sync"], "answer": 1},
                {"question": "What is a Pull Request?", "options": ["Taking code from others", "A request to merge your changes into a target branch", "Asking for help", "Downloading a file"], "answer": 1},
                {"question": "What does 'git clone' do?", "options": ["Copies a file", "Creates a local copy of a remote repository", "Duplicates a branch", "Backs up your PC"], "answer": 1},
                {"question": "What is 'Forking'?", "options": ["Eating code", "Creating a personal copy of someone else's project", "Splitting a branch", "Deleting a repo"], "answer": 1}
            ]
        }
    },
    "sql": {
        "beginner": {
            "title": "SQL: Fundamentals",
            "introduction": "Speak the language of data. Learn how to create databases and query data using SQL.",
            "detailed_description": "Structured Query Language (SQL) is the standard for relational databases. This course covers the basics of creating tables, inserting data, and writing simple queries to retrieve information.",
            "key_topics": ["Database & Tables", "SELECT Queries", "Filtering (WHERE)", "Sorting (ORDER BY)", "INSERT, UPDATE, DELETE"],
            "prerequisites": ["Basic computer literacy."],
            "learning_outcomes": ["Create and manage database tables.", "Write SELECT queries to fetch data.", "Filter and sort results.", "Perform basic data manipulation."],
            "estimated_duration": "2 Weeks (3-5 hours/week)",
            "content": """
                <h5>1. Introduction to SQL</h5>
                <p>SQL is used to communicate with a database.</p>
                
                <h5>2. Basic Queries</h5>
                <ul>
                    <li><code>SELECT * FROM users;</code>: Select all columns from 'users' table.</li>
                    <li><code>SELECT name, age FROM users WHERE age > 18;</code>: Select specific columns with a condition.</li>
                    <li><code>INSERT INTO users (name) VALUES ('Alice');</code>: Add a new row.</li>
                </ul>
            """,
            "quiz": [
                {"question": "What does SQL stand for?", "options": ["Structured Question List", "Structured Query Language", "Simple Query Logic", "System Quality Level"], "answer": 1},
                {"question": "Which statement is used to extract data from a database?", "options": ["GET", "OPEN", "SELECT", "PULL"], "answer": 2},
                {"question": "Which clause is used to filter records?", "options": ["FILTER", "WHERE", "WHEN", "IF"], "answer": 1},
                {"question": "How do you sort the result set?", "options": ["SORT BY", "ORDER BY", "GROUP BY", "ALIGN"], "answer": 1},
                {"question": "Which statement inserts new data?", "options": ["ADD", "INSERT INTO", "CREATE", "NEW"], "answer": 1}
            ]
        },
        "intermediate": {
            "title": "SQL: Relational Design & Joins",
            "introduction": "Master the art of joining tables and designing normalized database schemas.",
            "detailed_description": "Go beyond simple queries. Learn how to connect data across multiple tables using JOINs, understand Primary and Foreign Keys, and design efficient database schemas using Normalization.",
            "key_topics": ["INNER JOIN, LEFT JOIN", "Primary & Foreign Keys", "Normalization (1NF, 2NF, 3NF)", "Aggregation (GROUP BY)", "Aliases"],
            "prerequisites": ["SQL Fundamentals"],
            "learning_outcomes": ["Write complex queries using JOINs.", "Design relational database schemas.", "Normalize data to reduce redundancy.", "Aggregate data for reporting."],
            "estimated_duration": "3 Weeks (4-6 hours/week)",
            "content": """
                <h5>1. JOINS</h5>
                <p>Combine rows from two or more tables.</p>
                <ul>
                    <li><b>INNER JOIN:</b> Returns records that have matching values in both tables.</li>
                    <li><b>LEFT JOIN:</b> Returns all records from the left table, and the matched records from the right table.</li>
                </ul>

                <h5>2. Database Design</h5>
                <p><b>Normalization</b> is the process of organizing data to minimize redundancy.</p>
            """,
            "quiz": [
                {"question": "Which JOIN returns all records from the left table?", "options": ["INNER JOIN", "RIGHT JOIN", "LEFT JOIN", "FULL JOIN"], "answer": 2},
                {"question": "What is a Primary Key?", "options": ["A password", "A unique identifier for each record in a table", "The first column", "A specialized index"], "answer": 1},
                {"question": "What is a Foreign Key?", "options": ["A key from another country", "A field that links to the Primary Key of another table", "An encrypted key", "A backup key"], "answer": 1},
                {"question": "What does GROUP BY do?", "options": ["Sorts data", "Groups rows that have the same values into summary rows", "Deletes duplicates", "Hides columns"], "answer": 1},
                {"question": "what is Normalization?", "options": ["Making data normal", "Organizing data to reduce redundancy and improve integrity", "Deleting old data", "Backing up data"], "answer": 1}
            ]
        },
        "advance": {
            "title": "SQL: Advanced Performance",
            "introduction": "Optimize your queries, use Indexes for speed, and manage transactions.",
            "detailed_description": "Become a database expert. Learn about Indexing strategies for performance, subqueries, Stored Procedures, and ensuring data integrity with ACID Transactions.",
            "key_topics": ["Indexes & Performance", "Subqueries & CTEs", "Transactions (ACID)", "Stored Procedures", "Views"],
            "prerequisites": ["SQL Joins & Design"],
            "learning_outcomes": ["Optimize query performance with Indexes.", "Write complex logic using Subqueries.", "Manage data integrity with Transactions.", "Create Views for simplified data access."],
            "estimated_duration": "3 Weeks (5-7 hours/week)",
            "content": """
                <h5>1. Performance</h5>
                <p><b>Indexes</b> are special lookup tables that the database search engine can use to speed up data retrieval.</p>

                <h5>2. Transactions</h5>
                <p>A transaction is a unit of work that is performed against a database (ACID properties).</p>
            """,
            "quiz": [
                {"question": "What is an Index used for?", "options": ["To sort paper", "To speed up data retrieval", "To encrypt data", "To hide data"], "answer": 1},
                {"question": "What does ACID stand for?", "options": ["Atomicity, Consistency, Isolation, Durability", "All, Code, Is, Done", "Auto, Create, Insert, Delete", "None"], "answer": 0},
                {"question": "What is a Subquery?", "options": ["A query inside another query", "A backup query", "A slow query", "A delete command"], "answer": 0},
                {"question": "What is a View?", "options": ["A screen", "A virtual table based on the result-set of an SQL statement", "A printout", "A log file"], "answer": 1},
                {"question": "What command undoes a transaction?", "options": ["COMMIT", "ROLLBACK", "CANCEL", "UNDO"], "answer": 1}
            ]
        }
    }
}
