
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

