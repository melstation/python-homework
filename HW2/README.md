# Taxi Fare Calculator

Write a Python program that estimates the cost of a taxi ride. Ask the user for the trip distance in miles, whether the trip happens during rush hour (yes/no), whether it happens late at night (yes/no), and the number of passengers.

The base fare is $3.00 and each mile adds $2.50. If the trip occurs during rush hour, add a $2.50 surcharge. If it occurs late at night, add a $1.00 surcharge. If there are more than four passengers, add a $5.00 large-group charge.

Your program must contain at least two functions. One function should calculate the fare and another should validate at least one type of user input. The distance must be greater than zero, and the number of passengers must be a positive integer. If the user gives invalid input, the program should ask again instead of crashing. Finally, print the total estimated fare in a clear format.

## Explanation

This problem is meant to assess a student's understanding of functions, conditional statements, user input, and input validation. Although the program begins as a simple arithmetic problem, the final price depends on several conditions, so the student has to translate real-world rules into Python logic.

I think the most challenging part will be handling different types of input correctly while keeping the program organized. Students need to distinguish between numerical input and yes/no input and make sure invalid values do not cause the program to crash. Completing the problem should help students understand how functions and conditionals can be combined to build a program that responds to different situations.

See solution.py.
