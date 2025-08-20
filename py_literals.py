# # 1. Numeric Literals
# a = 10        # Integer literal
# b = 3.14      # Float literal
# c = 5+3j      # Complex literal
# print(type(a))
# print(type(b))
# print(type(c))

# # 2. string literals ke liye
# name = "Priya Gour"
# msg = 'Hello'
# desc = """This is a multi line."""
# print("Name:", name)
# print("Message:", msg)
# print("Description:", desc)

# # 3. Boolean Literals 
# x = True
# y = False
# print(type(x))
# print(type(y))

# # 4. Special Literal
# x = None
# print(type(x))

# # 5. Collection Literals
# mylist = [10, 20, 30]               # List literal
# mytuple = (1, 2, 3)                 # Tuple literal
# mydict = {"name": "Priya", "age":21} # Dictionary literal
# myset = {1, 2, 3}

# print(mylist)
# print(type(mylist))

# print(mytuple)
# print(type(mytuple))

# print(mydict)
# print(type(mydict))

# print(myset)
# print(type(myset))

# Numeric:------
# Integer:---
my_int1 = 10
my_int2 = 10
print(id(my_int1),id(my_int2))    #That means immutable object
print(type(my_int1) , type(my_int2))

# Float:----
my_float1 = 10.5
my_float2 = 10.5
print(id(my_float1),id(my_float2))  #Immutable object
print(type(my_float1) , type(my_float2))

# Complex:---
my_comp1 = 10.5+3j
my_comp2 = 10.5+3j
print(id(my_comp1),id(my_comp2))  # Immutable object
print(type(my_comp1) , type(my_comp2))

# String:---
my_str1 = 'Neeraj'
my_str2 = 'Neeraj'
print(id(my_str1),id(my_str2))  #That means immutable object
print(type(my_str1) , type(my_str2))

# List:----
my_list1 = ['Neeraj','jai']
my_list2 = ['Neeraj','jai']
print(id(my_list1),id(my_list2))   #### (That means mutable object)
print(type(my_list1) , type(my_list2))

# Tuple:---
my_tup1 = ('Neeraj','jai')
my_tup2 = ('Neeraj','jai')
print(id(my_tup1),id(my_tup2))  #That means immutable object
print(type(my_tup1) , type(my_tup2))

# Dictionary:---
my_dict1 = {'name':'Neeraj','age':37}
my_dict2 = {'name':'Neeraj','age':37}
print(id(my_dict1),id(my_dict2))   ### (That means mutable object)
print(type(my_dict1) , type(my_dict2))

# Set: ---
my_set1 = {'name','Neeraj','age',37}
my_set2 = {'name','Neeraj','age',37}
print(id(my_set1),id(my_set2))   ##(That means mutable object)
print(type(my_set1) , type(my_set2))

# Frozenset:---
my_fset1 =frozenset({'name','Neeraj','age',37})
my_fset2 = frozenset({'name','Neeraj','age',37})
print(id(my_fset1),id(my_fset2))    ## Immutable object
print(type(my_fset1) , type(my_fset2))

# Boolean:----
my_bool1 = True
my_bool2 = True
print(id(my_bool1),id(my_bool2))   ## Immutable object
print(type(my_bool1) , type(my_bool2))

