### changing tuple into list 
fruits = ('banana','mango','orange','lemon')
fruits = list(fruits)
print(fruits)
fruits = tuple(fruits)
print(fruits)

## checking items into tuple 
fruits = ('banana','mango','orange','lemon')
print('orange' in fruits)
print('avocado' in fruits)

## joining Tuples
## We can join two or more tuples using + operator
fruits = ('banana','mango','apple','orange')
vegetables = ('onion','tomato','potato','cabage')
fruit_and_vegetables = fruits + vegetables
print(fruit_and_vegetables)


