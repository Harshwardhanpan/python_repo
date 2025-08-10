## Adding Items to a Set
## Once a set is created we cannot change any items and
#  we can also add additional items.            
fruits = {'banana', 'orange', 'mango', 'lemon'}
fruits.add('lime')
print(fruits)

## Add multiple items using update 
# The update allows to add multiple items to a set. The update takes a list argument.
fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = ('tomato', 'potato', 'cabbage','onion', 'carrot')
fruits.update(vegetables)
print(fruits)

## Removing Items from a Set
## The pop methods remove a random item from a list and
#  it returns the removed item.
fruits = {'banana', 'orange', 'mango', 'lemon'}
fruits.pop()
print(fruits)

## if we are interested in the removed item.
fruits = {'banana', 'orange', 'mango', 'lemon'}
remove_items = fruits.pop()
print(remove_items)

## Clearing Items in a Set
## If we want to clear or empty the 
# set we use clear method.
fruits = {'banana','mango','orange','lemon'}
fruits.clear()
print(fruits)

## Deleting a Set
## If we want to delete the set itself we use del operator.
fruits = {'banana','mango','orange','lemon'}
del fruits

## Converting List to Set
fruits = {'banana','mango','orange','lemon'}
fruits = set(fruits)
print(fruits)

##Joining Sets
## We can join two sets using the union() or update() method.
fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = {'tomato', 'potato', 'cabbage','onion', 'carrot'}
print(fruits.union(vegetables))

## update ()
fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = {'tomato', 'potato', 'cabbage','onion', 'carrot'}
fruits.update(vegetables)
print(fruits)

## Finding Intersection Items
## Intersection returns a set of items which are in both the sets. 
# See the example
whole_number = {0,1,2,3,4,5,6,7,8,9}
even_number = {0,2,4,6,8}
print(whole_number.intersection(even_number))

python = {'p','y','t','h','o','n'}
dragon = {'d','r','a','g','o','n'}
print(python.intersection(dragon))

## Checking Subset and Super Set
## A set can be a subset or super set of other sets:
## Subset: issubset()
## Super set: issuperset
whole_number = {0,1,2,3,4,5,6,7,8,9,10}
even_number = {0,2,4,6,8,10}
print(whole_number.issubset(even_number))
print(whole_number.issuperset(even_number))

python = {'p','y','t','h','o','n'}
dragon = {'d','r','a','g','o','n'}
print(python.issubset(dragon))

## Checking the Difference Between Two Sets
## It returns the difference between two sets.
whole_number = {0,1,2,3,4,5,6,7,8,9,10}
even_number = {0,2,4,6,8,10}
print(whole_number.difference(even_number))

python = {'p','y','t','h','o','n'}
dragon = {'d','r','a','g','o','n'}
print(python.difference(dragon))
print(dragon.difference(python))

## Finding Symmetric Difference Between Two Sets
whole_number = {0,1,2,3,4,5,6,7,8,9,10}
some_number = {0,1,2,3,4,5}
print(whole_number.symmetric_difference(some_number))

## joining sets using disjoints sets :
even_numbers = {0, 2, 4 ,6, 8}
odd_numbers = {1, 3, 5, 7, 9}
print(even_number.isdisjoint(odd_numbers)) ## because they dont have same input

python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
print(python.isdisjoint(dragon)) ## because they have common inputn'on'

## creating set :
## getting sets length:
fruits = {'banana','mango','orange','lemon'}
print(len(fruits))

## checking an items :
fruits = {'banana','mango','orange','lemon'}
print('avocado' in fruits)
print('mango' in fruits)

## adding items to set :
fruits = {'banana', 'orange', 'mango', 'lemon'}
fruits.add('lime')
print(fruits)

