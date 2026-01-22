Python 3.12.8 (tags/v3.12.8:2dc476b, Dec  3 2024, 19:30:04) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#sets
'''set is unordered collection and it is semimutable and it doesn't allow duplicates and can hold any datatype'''
"set is unordered collection and it is semimutable and it doesn't allow duplicates and can hold any datatype"
a={3,5.6,"python",5+9j,True,False}
a
{False, True, (5+9j), 3, 5.6, 'python'}
type(a)
<class 'set'>
a=4,8,9,2,3,9,4}
SyntaxError: unmatched '}'
a={4,8,9,2,3,9,4}
a
{2, 3, 4, 8, 9}
#methods

#subset
'''part of mainset'''
'part of mainset'
a={1,2,3,4,5,6,7,8}
b={4,5,6}
b.issubset(a)
True
a.issubset(b)
False
b={4,5,6,8}
b.issubset(a)
True
b={4,5,6,9}
b.issubset(a)
False

#issuperset
a={1,2,3,4,5,6,7,8}b={4,5,6}
SyntaxError: invalid syntax
a={1,2,3,4,5,6,7,8}
b={4,5,6}
a.issuperset(b)
True
b.issuperset(a)
False

#union
'''merging of 2sets'''
'merging of 2sets'
a={7,8,9,10,11}
b={3,4,5,6,7,8,9}
a.union(b)
{3, 4, 5, 6, 7, 8, 9, 10, 11}
b.union(aq)
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    b.union(aq)
NameError: name 'aq' is not defined. Did you mean: 'a'?
b.union(a)
{3, 4, 5, 6, 7, 8, 9, 10, 11}

#intersection
a={2,3,4,5,6,7,8}
b={5,6,7,8,9,10}
a.intersection(b)
{8, 5, 6, 7}
b.intersection(a)
{8, 5, 6, 7}


a={2,3,4,5,6,2,4}
a
{2, 3, 4, 5, 6}


#difference
a={1,2,3,4,5,6,7,8}
b={3,4,5,6,7,8}
a.difference(b)
{1, 2}
b.difference(a)
set()
b={3,4,5,6,7,8,9}
b.difference(a)
{9}

#update
'''the set gets updated by deleting the old set value and prints the all the combined values'''
'the set gets updated by deleting the old set value and prints the all the combined values'
a={1,2,3,4,5}
b={6,7,8,9}
a.update(b)
a
{1, 2, 3, 4, 5, 6, 7, 8, 9}
a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9}
a
{1, 2, 3, 4, 5, 6, 7, 8, 9}
b.union(a)
{1, 2, 3, 4, 5, 6, 7, 8, 9}
a={1,2,3,4,5}
b={4,5,6,7,8}
a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8}
b.union(a)
{1, 2, 3, 4, 5, 6, 7, 8}
a
{1, 2, 3, 4, 5}
b
{4, 5, 6, 7, 8}
a.update(b)
a
{1, 2, 3, 4, 5, 6, 7, 8}
b
{4, 5, 6, 7, 8}
a
{1, 2, 3, 4, 5, 6, 7, 8}
b.update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8}

#symmetricdifference
'''deletes the common values and print the combined values of 2 sets'''
'deletes the common values and print the combined values of 2 sets'
a={10,200,30,40,50}
b={30,40,50,60,70}
a
{50, 40, 10, 30, 200}
b
{50, 70, 40, 60, 30}
a.symmetric_difference(b)
{70, 200, 10, 60}
b.symmetric_difference(b)
set()
b.symmetric_difference(a)
{70, 10, 60, 200}


#differenceupdate
''' finds the difference and updates the set completely'''
' finds the difference and updates the set completely'
a={4,5,6,7,8,9,10}
b={1,2,3,4,5,6,7,8}
a.difference_update(b)
b
{1, 2, 3, 4, 5, 6, 7, 8}
a
{9, 10}
b.difference(a)
{1, 2, 3, 4, 5, 6, 7, 8}
a={4,5,6,7,8,9,10}
b.difference_update(a)
b
{1, 2, 3}


#intersection_update
'''updates intersected values to the set completely'''
'updates intersected values to the set completely'
a={5,6,7,8,9}
b={2,3,4,5,6,7}
a
{5, 6, 7, 8, 9}
b
{2, 3, 4, 5, 6, 7}
a.intersection_update(b)
a
{5, 6, 7}
b
{2, 3, 4, 5, 6, 7}
b.intersection_update(a)
b
{5, 6, 7}


#symmetric_difference_update
'''deletes common elements and updates the set completely'''v
SyntaxError: invalid syntax
a={2,3,4,5,6}
b={1,2,3,4,5,6,7,8}
a
{2, 3, 4, 5, 6}
b
{1, 2, 3, 4, 5, 6, 7, 8}
a.symmetric_difference_update(b)
a
{1, 7, 8}
b
{1, 2, 3, 4, 5, 6, 7, 8}
b.symmetric_difference_update(a)
b
{2, 3, 4, 5, 6}

#pop $remove
'''pop deletes the firsr element and remove is udes to delete the particular element'''
'pop deletes the firsr element and remove is udes to delete the particular element'
a={6,7,8,9,10,11,12}
a.pop()
6
a.pop(1)
Traceback (most recent call last):
  File "<pyshell#134>", line 1, in <module>
    a.pop(1)
TypeError: set.pop() takes no arguments (1 given)
a.pop(10)
Traceback (most recent call last):
  File "<pyshell#135>", line 1, in <module>
    a.pop(10)
TypeError: set.pop() takes no arguments (1 given)
a.remove(10)
a
{7, 8, 9, 11, 12}
a.remove(1)
Traceback (most recent call last):
  File "<pyshell#138>", line 1, in <module>
    a.remove(1)
KeyError: 1
a
{7, 8, 9, 11, 12}

#copy
a.copy
<built-in method copy of set object at 0x000001F778EF1620>
a.copy()
{7, 8, 9, 11, 12}
b=a.copy()
a
{7, 8, 9, 11, 12}
b
{7, 8, 9, 11, 12}

#clear
'''completely clears the values in a set'''
'completely clears the values in a set'
a
{7, 8, 9, 11, 12}
a.clear()
a
set()
b
{7, 8, 9, 11, 12}
a.add(1)
a
{1}

b.add(12)
b
{7, 8, 9, 11, 12}
a
{1}

#len
a
{1}
b
{7, 8, 9, 11, 12}
len(b)
5
'''set doesnot support the methods count and index as it is unordered and no duplicate values are allowed'''
'set doesnot support the methods count and index as it is unordered and no duplicate values are allowed'
b.count(7)
Traceback (most recent call last):
  File "<pyshell#167>", line 1, in <module>
    b.count(7)
AttributeError: 'set' object has no attribute 'count'
>>> b.index(8)
Traceback (most recent call last):
  File "<pyshell#168>", line 1, in <module>
    b.index(8)
AttributeError: 'set' object has no attribute 'index'
>>> 
>>> 
>>> #discard
>>> '''removes last element'''
'removes last element'
>>> b
{7, 8, 9, 11, 12}
>>> b.discard()
Traceback (most recent call last):
  File "<pyshell#174>", line 1, in <module>
    b.discard()
TypeError: set.discard() takes exactly one argument (0 given)
>>> b.discard(6)
>>> b
{7, 8, 9, 11, 12}
>>> b.discard(11)
>>> b
{7, 8, 9, 12}
>>> 
>>> #disjoint
>>> a={7,8,9,10}
>>> b=1,2,3,4}
SyntaxError: unmatched '}'
>>> b={1,2,3,4}
>>> a
{8, 9, 10, 7}
>>> b
{1, 2, 3, 4}
>>> a.isdisjoint(b)
True
>>> b.isdisjoint(a)
True
>>> a={1234567}
>>> a={1,2,3,4,56,7,8,9}
>>> b={56,7,8,9}
>>> a.isdisjoint(b)
False
>>> 
