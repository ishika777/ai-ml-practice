# print("hello world")

# # variables are known as identifiers ----> identifiers should not start with digit
# # 
# # python is case-sensitive
# # 
# # data types - Integer, String, Float, Boolean, None
# # 
# # operator precedence
# # (), **, {*, /, %}, {+, -}, {==, !=, >, >=, <, <=}, nt, and, or
# # 
# # type conversion - implicit ----> eg: 5 + 10.0 = 15.9, 10/5 = 2.0
# # type casting - explicit ------> eg: int(4.5) = 4, int("123")

# print(type("str"))
# print(10/5)
# # print(int("123f"))

# color = "red"
# match color:
#     case "Green":
#         print("go")
#     case "yellow":
#         print("wait")
#     case "red":
#         print("stop")
#     case _:
#         print("wrong")

# sum = lambda a, b: a + b  #high order function
# print(sum(4, 5))

# # String formatting
# a = 5
# b = 10
# name = "ishika"

# # normal formatting
# print("language is {}".format("python"))
# print("sum of {} and {} is {}".format(a, b, a + b))

# # index based formatting
# print("sum of {1} and {0} is {2}".format(a, b, a + b))

# # value based formatting
# print("values of variable are {c} & {d}".format(c = 4, d = 7))

# # f strings
# print(f"hello {name}")
# print(f"avg is {(a + b)/2}")

# tuple_ex = (1,) # single value tuple
# set_ex = set() #empty set


# # List comprehension
# # [output for item in iterable if condition]

# print([i*i for i in range(0, 6) if i % 2 == 0])

# list = [-2, -4, 3, 5, 2, -1]
# print([0 if val < 0 else val for val in list])

# words = ["hello", "puthon", "apnaclg"]
# print([val.capitalize() for val in words])

import json

data = {
    "hello": "sdfsdf",
    "ssrs": "sdsdfaffa",
    "bool": "744hffnsdf"
}

# with open("data.json", "r") as f:
#     data = json.load(f)
#     print(data)


with open("data.json", "w") as f:
    # json.dump(data, f)
    # json.dump(data, f, indent=4)
    json.dump(data, f, indent=4, sort_keys=True)