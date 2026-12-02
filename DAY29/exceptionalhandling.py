'''
#for syntax error
try:
    z='x'+1
except TypeError:
    print("WE CAN'T ADD DIFF DATATYPE")
else:
    print("NO ERROR",z)
finally:
    print("THANK YOU FOR USING OUR PROGRAM")

    '''
'''
#multiple error
try:
    a=a+10
    l=[1,2,3]
    print(l[5])
    a=10/0
    k={1:2,2:2,3:3}
    print(k[5])
    c=int(input("enter a number:"))
    z='x'+1
except NameError:
    print("VARIABLE NOT DEFINED")
except KeyError:
    print("KEY NOT FOUND")
except ZeroDivisionError:
    print("CANNOT DIVIDE BY ZERO")
except IndexError:
    print("INDEX NOT FOUND")
except NameError:
    print("WE CAN'T ADD DIFF DATATYPE")
except ValueError:
    print("INVALID INPUT")
except TypeError:
    print("WE CAN'T ADD DIFF DATATYPE")
else:
    print("NO ERROR")
finally:
    print("THANK YOU FOR USING OUR PROGRAM")
'''

'''
#single line exception handling
try:
    a=a+10
    l=[1,2,3]
    print(l[5])
    a=10/0
    k={1:2,2:2,3:3}
    print(k[5])
    c=int(input("enter a number:"))
    z='x'+1
except (NameError,KeyError,ZeroDivisionError,IndexError,ValueError,TypeError) as e:
    print("ERROR occurred:",e)
else: 
    print("NO ERROR")
finally:
    print("THANK YOU FOR USING OUR PROGRAM")
'''
'''
#exception propagation
try:
    a = a+10
    l=[1,2,3]
    print(l[5])
    a=10/0
    k={1:2,2:2,3:3}
    print(k[5])
    c=int(input("enter a number:"))
    z='x'+1
except Exception as e:
    print("ERROR occurred:",e)
else: 
    print("NO ERROR")
finally:
    print("THANK YOU FOR USING OUR PROGRAM")

    '''
'''
#raising exception
try:
    a = int(input("enter a number:"))
    if a<0:
        raise Exception("Enter the proper amount")
except Exception as e:
    print("ERROR occurred:",e)
else:
    print("NO ERROR")
finally:print("THANK YOU FOR USING OUR PROGRAM")

'''