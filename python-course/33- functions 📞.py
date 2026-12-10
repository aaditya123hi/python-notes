# function = A block of reusable code
            # place() after the function name invoke it

# def happy_brithday(Name, age):
#     print(f"Happy birthday to {Name}!")
#     print(f"you are {age} year old!")
#     print("Happy birthday to you")

# happy_brithday("BRO",20)

# def display_invioce(username, amount, dou_date):
#     print(f"Hello {username}!")
#     print(f"you bill is ${amount:.2f}, is dou {dou_date} !")

# display_invioce("aadi", 2500, 15 )


"""Return = statment to use end of function
            and send the result to Caller back to functions """


# def sum(x, y):
#     z = x + y
#     return z

# def subtract(x, y):
#     z = x - y
#     return z

# def multiply(x, y):
#     z = x * y
#     return z

# def divide(x, y):
#     z = x // y
#     return z

# print(sum(2, 3))
# print(subtract(2, 3))
# print(multiply(2, 3))
# print(divide(2, 3))


def create_Name(first, last):
    first = first.capitalize()
    last = last.capitalize()

    return first + " " + last

full_name = create_Name("bro", "code")
print(full_name)