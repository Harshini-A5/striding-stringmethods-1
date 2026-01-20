Python 3.12.8 (tags/v3.12.8:2dc476b, Dec  3 2024, 19:30:04) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#string methods
#Length[len()]
a="python"
len(a)
6
b="Hello world"
len(b)
11
c=""
len(c)
0
d=" "
len(d)
1
e="!"
len(e)
1
f="hello world!"
len(f)
12
#Count[count()]
#Count[count()]
'''count is a method -gives the count of repeated characters or words'''
'count is a method -gives the count of repeated characters or words'
a="twinkle twinkle little star"
count(a)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count("twinkle")
2
a.count("t")
5
a.count("L")
0
a.count("l")
4
a.count(" ")
3
#find a string
'''finds the string position'''
'finds the string position'
a="codegnan"
a[2]
'd'
a.find("e")
3
a.find("n")
5
'''considers only the first position value if any repeated'''
'considers only the first position value if any repeated'
a="jhony jhony yes pappa"
a.find("yes")
12
a.find("jhony")
0
'''for the 2 repeated values we need to use indexing only here'''
'for the 2 repeated values we need to use indexing only here'
a[5]+a[7]
' h'
a="codegnan"
a[5]+[7]
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    a[5]+[7]
TypeError: can only concatenate str (not "list") to str
a[5]+a[7]
'nn'
#escape sequences
'''\n=new line
\t=tab space=4 to 8 characters'''
'\n=new line\n\t=tab space=4 to 8 characters'
a="name:\n mobileno:\nmail:\n city:")
SyntaxError: unmatched ')'
a=("name:\n mobileno:\nmail:\n city:")
print(a)
name:
 mobileno:
mail:
 city:
a="name:\t mobileno:\t mail:\t city:"
print(a)
name:	 mobileno:	 mail:	 city:
a=("name:harshini\n mobileno1234567891:\nmailharshini@13.com:\n city:mtm")
print(a)
name:harshini
 mobileno1234567891:
mailharshini@13.com:
 city:mtm
a=("name:harshini\nmobileno:1234567891\nmailharshini@13.com:\ncity:mtm")
print(a)
name:harshini
mobileno:1234567891
mailharshini@13.com:
city:mtm
a=("name: harshini\nmobileno: 1234567891\nmail: harshini@13.com\ncity: mtm\ncollege: gec")
print(a)
name: harshini
mobileno: 1234567891
mail: harshini@13.com
city: mtm
college: gec
#replace
a="wait until you succeed"
a.replace("wait","work")
'work until you succeed'
a.replace("wait","you")
'you until you succeed'
#uppercase
a="hello"
a.upper()
'HELLO'
b="HELLO"
b.lower()
'hello'
print(b)
HELLO
#lower()
b.lower()
'hello'
#captalize
'''only first letter captile in a word'''
'only first letter captile in a word'
a="hello"
a.capitalize()
'Hello'
#tittle
'''every word first letter capital in a sentence'''
'every word first letter capital in a sentence'
a="i am a codegnan student"
a.tittle()
Traceback (most recent call last):
  File "<pyshell#72>", line 1, in <module>
    a.tittle()
AttributeError: 'str' object has no attribute 'tittle'. Did you mean: 'title'?
a.title()
'I Am A Codegnan Student'
#startswith(),endswith(),isupper(),islower(),isdigit()
a="python"
a.startswith("p")
True
a.endswith("n")
True
a.isupper()
False
a.islower()
True
a.isdigit()
False
a=12334
a.isdigit()
Traceback (most recent call last):
  File "<pyshell#82>", line 1, in <module>
    a.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
a="1234"
a.isdigit()
True
#isalpha,isalnum
a="hello world"
a.isalpha()
False
a="helloworld"
a.isalpha()
True
'''space is not a alphabet'''
'space is not a alphabet'
a="harshini123"
a.isalnum()
True
a="123"
a.isalnum()
True
a="harshini"
a.isalnum()
True
#strip
'''removes the whitespace either starting or ending
1)lstrip()-removes leftspace
2)rstrip()-removes rightspace'''
'removes the whitespace either starting or ending\n1)lstrip()-removes leftspace\n2)rstrip()-removes rightspace'
a="     helloworld!         "
a.strip()
'helloworld!'
a.lstrip()
'helloworld!         '
a.rstrip()
'     helloworld!'
a="      hello    world      "
a.strip()
'hello    world'
a.lstrip()
'hello    world      '
a.rstrip()
'      hello    world'
#spllit
'''seperates string'''
'seperates string'
a="python java c c#"
a.split()
['python', 'java', 'c', 'c#']
a="i am learning python"
a.split()
['i', 'am', 'learning', 'python']
'''after returning it returns a list'''
'after returning it returns a list'
#join
a="python","java","ml"
>>> "".join(a)
'pythonjavaml'
>>> " ".join(a)
'python java ml'
>>> a="python java c c#"
>>> b=[]
>>> b.join(a)
Traceback (most recent call last):
  File "<pyshell#124>", line 1, in <module>
    b.join(a)
AttributeError: 'list' object has no attribute 'join'
>>> a.split()
['python', 'java', 'c', 'c#']
>>> a.join()
Traceback (most recent call last):
  File "<pyshell#126>", line 1, in <module>
    a.join()
TypeError: str.join() takes exactly one argument (0 given)
>>> " ".join(a)
'p y t h o n   j a v a   c   c #'
>>> "a".join(a)
'payatahaoana ajaaavaaa aca aca#'
>>> #concatenation
>>> a="code"
>>> b="gnan"
>>> print(a+b)
codegnan
>>> print(a+" "+b)
code gnan
>>> fname="vijaya"
>>> lname="harshini"
>>> print(fname+lname)
vijayaharshini
>>> print(fname+" "+lname)
vijaya harshini
>>> print(fname.captalize()+" "+lname.captalize())
Traceback (most recent call last):
  File "<pyshell#138>", line 1, in <module>
    print(fname.captalize()+" "+lname.captalize())
AttributeError: 'str' object has no attribute 'captalize'. Did you mean: 'capitalize'?
>>> print(fname.capitalize()+" "+lname.capitalize())
Vijaya Harshini
>>> print(fname.title()+" "+lname.title())
Vijaya Harshini
>>> print((fname+" "+lname).title())
Vijaya Harshini
