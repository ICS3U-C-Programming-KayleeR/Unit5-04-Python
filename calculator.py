#!/usr/bin/env python3
# Created By: Kaylee R
# Date: 10, 12, 2026
# This program uses a function to accept
# an operation and two number inputs from the user.
# It returns the result of doing the operation on the two
# numbers


def calculate(sign_char, first_num, second_num):
    if sign_char == "+":
        result_op = first_num + second_num
    elif sign_char == "-":
        result_op = first_num - second_num
    elif sign_char == "*":
        result_op = first_num * second_num
    elif sign_char == "/":
        result_op = first_num / second_num
    else:
        result_op = first_num % second_num

    return result_op


def main():
    # greet user
    print("Welcome!")

    # get the operation, first number and second number from user
    user_num1 = input("Enter the first number: ")
    user_num2 = input("Enter the second number: ")
    operation = input("Enter the operation you would like to perform (+, -, *, /, %): ")

    try:
        float_num1 = float(user_num1)
        float_num2 = float(user_num2)

        if (
            operation == "+"
            or operation == "-"
            or operation == "*"
            or operation == "/"
            or operation == "%"
        ):
            calc_res = calculate(operation, float_num1, float_num2)
            print(
                "{} {} {} = {:.2f}".format(float_num1, operation, float_num2, calc_res)
            )

        else:
            print("Please enter a new sign")

    except:
        print("Please enter a valid number")


if __name__ == "__main__":
    main()
