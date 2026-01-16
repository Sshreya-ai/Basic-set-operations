#1. Create a set of 5 colors and print it.
colors = {"red", "blue", "green", "yellow", "pink"}
print(colors)
#2. Create a set of numbers with duplicates and check how Python handles duplicates.
numbers = {1, 2, 3, 2, 4, 1, 5}
print(numbers)
 #Output will not show duplicates because sets store only unique values.
#3. Write a program to loop through a set and print each element.
fruits = {"apple", "banana", "mango", "orange"}
for item in fruits:
    print(item)
#4. Create a set and use .add() to insert a new element.
animals = {"dog", "cat", "cow"}
animals.add("horse")
print(animals)
#5. Remove an element using .remove() and observe what happens if element is not present.
animals = {"dog", "cat", "cow"}
animals.remove("cat")
print(animals)

# If element is not present
#animals.remove("lion")   # This will give an ERROR
# Note: .remove() gives error if element not found.
#6. Remove an element using .discard() and compare with .remove().
animals = {"dog", "cat", "cow"}
animals.discard("cat")
print(animals)

animals.discard("lion")  # No error even if element not present
print(animals)
# Difference:
#remove() → error if not found
#discard() → no error
#7. Use .pop() to remove a random element from a set
animals = {"dog", "cat", "cow", "horse"}
removed_item = animals.pop()

print("Removed item:", removed_item)
print("Remaining set:", animals)
#8. Create two sets and find their union.
A = {1, 2, 3, 4}
B = {3, 4, 5, 6 }

union_set = A | B
print("Union:", union_set)
#9. Create two sets and find their intersection.
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

intersection_set = A & B
print("Intersection:", intersection_set)
#10. Create two sets and find their difference (A - B).
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

difference_set = A - B
print("Difference (A - B):", difference_set)
#11. Use .copy() to create a copy of a set and modify the copy.
A = {1, 2, 3}
B = A.copy()

B.add(4)

print("Original set A:", A)
print("Copied set B:", B)
#12. Use .clear() to empty a set.
A = {1, 2, 3, 4}
A.clear()
print("After clear:", A)
#13. Convert a list with duplicates into a set to remove duplicates.
numbers = [1, 2, 2, 3, 4, 4, 5]

unique_numbers = set(numbers)
print("Unique numbers:", unique_numbers)
#14. Find all unique characters in a string using a set.
text = "programming"

unique_chars = set(text)
print("Unique characters:", unique_chars)
#15. Given two lists (cricket & football), find students who play both sports.
cricket = ["Amit", "Ravi", "Neha", "Sita"]
football = ["Neha", "Ravi", "John", "Anu"]

both = set(cricket) & set(football)
print("Students who play both:", both)
#16. Given two lists, find students who play only cricket.
cricket = ["Amit", "Ravi", "Neha", "Sita"]
football = ["Neha", "Ravi", "John", "Anu"]

only_cricket = set(cricket) - set(football)
print("Students who play only cricket:", only_cricket)
#17. Take a sentence as input and print all unique words using a set.
sentence = input("Enter a sentence: ")

words = sentence.split()
unique_words = set(words)

print("Unique words:", unique_words)
