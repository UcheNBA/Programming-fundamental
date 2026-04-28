name = 'charles'
# print('Hello ' + name)
# datatypes are classifications that  defines the kind of value a variable can hold and the operations that can be
# performed on it. we've the built-in datatypes: numeric type e.g. int,float,complex. sequence types: e.g. list,tuple,rang

# score = 45
# print(score)

# pi = 3.14
# print(pi)

# """ list are used to store multiple items in a single variable or it is a collection of data
# list items are ordered, changeable and allows duplicate value.
# list items are indexed"""
# guru_fellows = ['charles','uche','blessed']
# print(guru_fellows)
# print(guru_fellows[0])
# print(guru_fellows[1])
# guru_fellows[2] = 'michael'
# guru_fellows.append('bassey')
# print(guru_fellows)
""" tuple is a collection which is ordered and unchangeable. allows duplicate value. tuple items are indexed
there are used to store multiple items in a single variable. tuple is faster than list because of its immutability"""

# fruits = ('apple','banana','orange')
# print(fruits)
# print(len(fruits))

""" sets are used to store multiple items in a single variable. set is unordered, unchangeable and does not allow duplicate value. set items are unindexed
"""
# set = {'apple','banana','orange'}
# print(set)

""" dictionaries are used to store data values in key:value pairs. 
dictionary is ordered, changeable and does not allow duplicate value. 
dictionary items are indexed by keys"""
student = {
    'name': 'uche',
    'age': 25,
    'course': 'python'
}
print(student)
for key, value in student.items():
    print(key, value)