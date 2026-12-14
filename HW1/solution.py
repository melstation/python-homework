digit_1 = 4
digit_2 = 8
digit_3 = 2
digit_4 = 7

weighted_sum = digit_1 * 4 + digit_2 * 3 + digit_3 * 2 + digit_4
remainder = weighted_sum % 10
check_digit = (10 - remainder) % 10

final_ticket = (
    str(digit_1)
    + str(digit_2)
    + str(digit_3)
    + str(digit_4)
    + str(check_digit)
)

print(final_ticket)

# Second test, expected 11110
digit_1 = 1
digit_2 = 1
digit_3 = 1
digit_4 = 1

weighted_sum = digit_1 * 4 + digit_2 * 3 + digit_3 * 2 + digit_4
remainder = weighted_sum % 10
check_digit = (10 - remainder) % 10

final_ticket = (
    str(digit_1)
    + str(digit_2)
    + str(digit_3)
    + str(digit_4)
    + str(check_digit)
)

print(final_ticket)
