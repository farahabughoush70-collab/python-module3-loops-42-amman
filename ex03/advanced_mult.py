#!/usr/bin/env python3

number = 0

while number <= 10:
    i = 0
    print("Table of", str(number) + ":", end=" ")

    while i <= 10:
        print(number * i, end=" ")
        i += 1

    print()
    number += 1
