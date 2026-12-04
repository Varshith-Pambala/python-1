'''
#match function

import re


pattern = r'[a-z]'
text= "codegnan"

res=re.match(pattern,text)
#start function give the numbers value
#group function give the alphabet value of a pattern from text
print(res.group() if res else "pattern not found")
print(res.start() if res else "pattern not found")
'''
'''
#search function
import re


pattern = r'[a-z]'
text= "code15gnan"
#search will search the number or alphabets given by the patterns,the starting  value only
res=re.search(pattern,text)

print(res.group() if res else "pattern not found")
'''
'''
#fullmatch
import re


pattern = r'[0-9]{10}'
text= "98765430"
#fullmatch will match the only give value or valditation of give pattern for example if we give 10numbers in range we need to only give the 10 numbers only otherwise will get the pattern not found
#if we give less or more number more than patter valid we get error

res=re.fullmatch(pattern,text)

print(res.group() if res else "pattern not found")
'''
'''
#findall
import re


pattern = r'[a-z]{2}'
text= "mysql 678987 python 56 java 33 99"
#findall  will only find the range of give by the pattern of any aplbhets or numbers in range of value for example 2 or 3
#2 or 3 means in a word there will be 'man' if we give value of 2 it will only finf the 'ma' thats the findall do
res=re.findall(pattern,text)

print(res)
'''
'''
#finditer
import re


pattern = r'[a-z]{2}'
text= "mysql 678987 python 56 java 33 99"

res=re.finditer(pattern,text)
#findter will give a group where the aplh or number they will give their value in the text , like place which is in the 1,2,3,4, like this
#for example my 0, sq 2 py 12 
for i in res:
    print(i.group(),i.start())
    '''
'''
#split function
import re


pattern = r'[a-z]{2}'
text= "mysql 678987 python 56 java 33 99"

res=re.split(pattern,text)
#split function will spilt the give pattern and give the remaing value which is not define in the pattern 
#for example if there will given in numbers in a patter it will show aplbet like that


print(res)
'''
'''
#sub function
import re


pattern = r'[a-z]{2}'
text= "mysql 678987 python 56 java 33 99"

res=re.sub(pattern,'*',text)

print(res)
#sub will replace will be the stars, same like split from function but it will be replace with the stars, only by the given value of a pattern like 2 or 3 
#otherthan that will work the letters like alphabet and numbers
'''
'''

import re


pattern = r'h.t'
text= "hip hot hawt h2t hol hit hut hat happy ham hey hi"

res=re.findall(pattern,text)

print(res)
#dot means it will give the only value which is under placed bettween both h and t as we taken in the code
#only shows the vakued words which in h and t...
'''
'''
'^' function for starting
import re


pattern = r'^[a-z]'
text= "hip hot hawt h2t hol hit hut hat happy ham hey hi"

res=re.findall(pattern,text)

print(res)

#'^' it will check the starting with i mean a starting letter of pattern 
'''
'''
#'$' function for endswith
import re


pattern = r'^[a-z]$'
text= "hip hot hawt h2t hol hit hut hat happy ham hey"

res=re.findall(pattern,text)

print(res)
'''
'''
#'*' one or more accurancy to check the staring value, and next is optional
import re


pattern = r'ab*'
text= "a ab abb abbbb abb abd ac aca ac abc"

res=re.findall(pattern,text)

print(res)
'''
'''
#'+' one or more accurancy to check the staring value, and next is optional

import re


pattern = r'ab+'
text= "a ab abb abbbb abb abd ac aca ac abc"

res=re.findall(pattern,text)

print(res)
'''
'''
#'?' only for zero and one , and it will give only the value of zero and one
import re


pattern = r'ab?'
text= "a ab abb abbbb abb abd ac aca ac abc"

res=re.findall(pattern,text)

print(res)
'''
'''
#'|' it will only give the number with is in '|' option of that i mean a greater number will display
import re


pattern = r'0|5'
text= "12345 23456 765 23456787 34567 8765"

res=re.findall(pattern,text)

print(res)
'''
