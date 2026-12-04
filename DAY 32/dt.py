'''
#date time
from datetime import date,time,datetime,timedelta

today = date.today()

print(today)
print(today.day)
print(today.month)
print(today.year)
print(today.weekday())
'''
'''
year,month,day = tuple(map(int,input("enter the DOB:").split('-')))

print(date(year,month,day))
'''
'''
print(time(12,6,7))
'''
'''
from datetime import date,time,datetime,timedelta

now = datetime.now()

print(now)
print(now.day)
print(now.month)
print(now.year)
print(now.weekday())
print(now.hour)
print(now.minute)
print(now.second)
'''
'''
from datetime import date,time,datetime,timedelta

now = datetime.now()
#for normal
print(now.strftime('%d/%m/%y'))
#for full year
print(now.strftime('%d/%m/%Y'))
#for hours,mins,sec
print(now.strftime('%H:%M:%S %d/%m/%Y'))
#for am and pm
print(now.strftime(' %d/%m/%y %H:%M:%S %p'))
#only for 1,2,3 not for 13,14,15
print(now.strftime(' %d/%m/%Y %I:%M:%S %p'))
#for week
print(now.strftime('%a %d/%m/%Y %I:%M:%S %p'))
#for full week spelling
print(now.strftime('%A %d/%m/%Y %I:%M:%S %p'))
'''
from datetime import date, time, datetime, timedelta

now = datetime.now()
today = date.today()

d15 = now + timedelta(minutes=15)
h3 = now + timedelta(hours=3)
o7 = today + timedelta(days=7)

print(d15)
print(h3.strftime(' %d/%m/%y %I:%M:%S %p'))
print(o7)