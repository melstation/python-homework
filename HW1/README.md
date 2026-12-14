# Ticket Check Digit

## Homework Question

A small movie theater labels each ticket with a four-digit ticket number and adds one check digit to help catch typing mistakes. You are given the four digits separately:

```python
digit_1 = 4
digit_2 = 8
digit_3 = 2
digit_4 = 7
```

Write a Python program that does all of the following:

1. Multiply `digit_1` by 4, `digit_2` by 3, `digit_3` by 2, and `digit_4` by 1.
2. Add the four products.
3. Find the remainder when this sum is divided by 10.
4. Set the check digit equal to `(10 - remainder) % 10`.
5. Print the original four digits followed by the check digit as one five-digit string.
6. Then change the four starting digits to a second test case of your choice and verify that your program still works.

Do not type the answer as one fixed string. The output must be built from the digit variables and the check digit calculated by the program.

## What This Question Is Meant to Assess

This question is meant to assess variable assignment, arithmetic expressions, the modulo operator, and converting numbers to strings for output. The part I found most challenging is understanding why modulo is useful instead of treating `%` as just another symbol. In this problem, the remainder has a clear purpose: it tells us how far the weighted sum is from the next multiple of 10.

The most difficult part for an average student may be translating the written rules into the correct order of Python calculations and then handling the case where the remainder is already 0. Using `(10 - remainder) % 10` solves that case cleanly. By finishing the problem, the student practices both basic Python syntax and a real use of modular arithmetic.

See solution.py.
