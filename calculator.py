# import functools
# import datetime

# #Filelock is okay for small scale applications. For larger scale applications, consider using a more robust logging system.

# def log_operation(func):
#     @functools.wraps(func)
#     def wrapper(self, *args, **kwargs):
#         result = func(self, *args, **kwargs)
#         operation = func.__name__
#         log_message = f"{datetime.datetime.now()}: {operation}({self.num1}, {self.num2}) = {result}"
#         print(log_message)
#         return result
#     return wrapper

# from filelock import FileLock

# class LogManager:
#     def __init__(self, filename):
#         self.filename = filename
#         self.file = None
#         self.lock = FileLock(f"{filename}.lock")   # Create a lock file

#     def __enter__(self):
#         self.lock.acquire()   # Wait until lock is acquired
#         self.file = open(self.filename, 'a')
#         return self
    
#     def log(self, message):
#         if self.file:
#             self.file.write(message + '\n')
#             self.file.flush()   # Ensure the message is written to the file
    
#     def __exit__(self, exc_type, exc_value, traceback):
#         if self.file:
#             self.file.close()        # Don't suppress exceptions (return False)
#         self.lock.release()  # unlock the file
#         return False

# class Calculator:
#     def __init__(self, logger):
#         self.num1 = 0
#         self.num2 = 0
#         self.logger = logger

#     def get_input(self):
#         """Take input from user"""
#         self.num1 = float(input("Enter first number: "))
#         self.num2 = float(input("Enter second number: "))

#     @log_operation
#     def add(self):
#         result = self.num1 + self.num2
#         self.logger.log(f"Add {self.num1} to {self.num2} = {result}")
#         return result

#     @log_operation
#     def subtract(self):
#         result = self.num1 - self.num2
#         self.logger.log(f"Subtract {self.num2} from {self.num1} = {result}")
#         return result   

#     @log_operation
#     def multiply(self):
#         result = self.num1 * self.num2
#         self.logger.log(f"Multiply {self.num1} with {self.num2} = {result}")
#         return result

#     @log_operation
#     def divide(self):
#         if self.num2 == 0:
#             return "Error! Division by zero."
#         result = self.num1 / self.num2
#         self.logger.log(f"Divide {self.num1} by {self.num2} = {result}")
#         return result

#     def run(self):
#         """Main calculator loop"""
#         self.get_input()
#         operation = input("Choose operation (+, -, *, /): ")

#         if operation == '+':
#             print("Result:", self.add())
#         elif operation == '-':
#             print("Result:", self.subtract())
#         elif operation == '*':
#             print("Result:", self.multiply())
#         elif operation == '/':
#             print("Result:", self.divide())
#         else:
#             print("Invalid operation!")
#             self.logger.log(f"Invalid operation: {operation}")


# # Run calculator
# with LogManager("calc.log") as fileLog:
#     calc = Calculator(fileLog)
#     calc.run()


import functools
import datetime

# Using uuids to store unique user data and try to create seperate log file
def log_operation(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        result = func(self, *args, **kwargs)
        operation = func.__name__
        log_message = f"{datetime.datetime.now()}: {operation}({self.num1}, {self.num2}) = {result}"
        print(log_message)
        return result
    return wrapper

import uuid

class LogManager:
    def __init__(self, filename):
        self.filename = filename
        self.file = None
       

    def __enter__(self):
        
        self.file = open(self.filename, 'a')
        return self
    
    def log(self, message):
        if self.file:
            self.file.write(message + '\n')
          
    
    def __exit__(self, exc_type, exc_value, traceback):
        if self.file:
            self.file.close()        # Don't suppress exceptions (return False)
      
        return False

class Calculator:
    def __init__(self, logger):
        self.num1 = 0
        self.num2 = 0
        self.logger = logger

    def get_input(self):
        """Take input from user"""
        self.num1 = float(input("Enter first number: "))
        self.num2 = float(input("Enter second number: "))

    @log_operation
    def add(self):
        result = self.num1 + self.num2
        self.logger.log(f"Add {self.num1} to {self.num2} = {result}")
        return result

    @log_operation
    def subtract(self):
        result = self.num1 - self.num2
        self.logger.log(f"Subtract {self.num2} from {self.num1} = {result}")
        return result   

    @log_operation
    def multiply(self):
        result = self.num1 * self.num2
        self.logger.log(f"Multiply {self.num1} with {self.num2} = {result}")
        return result

    @log_operation
    def divide(self):
        if self.num2 == 0:
            return "Error! Division by zero."
        result = self.num1 / self.num2
        self.logger.log(f"Divide {self.num1} by {self.num2} = {result}")
        return result

    def run(self):
        """Main calculator loop"""
        self.get_input()
        operation = input("Choose operation (+, -, *, /): ")

        if operation == '+':
            print("Result:", self.add())
        elif operation == '-':
            print("Result:", self.subtract())
        elif operation == '*':
            print("Result:", self.multiply())
        elif operation == '/':
            print("Result:", self.divide())
        else:
            print("Invalid operation!")
            self.logger.log(f"Invalid operation: {operation}")


# Run calculator
filename = f"calc_log_{uuid.uuid4().hex}.txt"
with LogManager(filename) as fileLog:
    fileLog.log(f"{filename},{datetime.datetime.now()}New User")
    calc = Calculator(fileLog)
    calc.run()
