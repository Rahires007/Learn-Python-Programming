#Dictionary program
'''
Access Data 
Syntax 
Dictionary['key]

Add Data 
Dictionary['Key]=Value

Update Data  (if Use key is duplicate then value will change not key change)
Dictionary['Key]=Value

Delete Data
Dictionary.pop(key)

'''
Students={'ID':'1032230559','Name':'Rahires'}
print(type(Students))
print(Students)
print(Students.values())
print(Students.keys())