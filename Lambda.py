'''
Lambda Function :- Single Line Anonymous Function used to perfrom simple task 
lambda Keyword is used to create lambda function
Lambda able to accept multiple parameter but single expression
syntax
lambda paramaters : expression 
'''

print((lambda Num : Num**2)(10)) #Create & Call Lambda Function

Cube=(lambda Num:Num**3)(10) #Assign Return Value
print(Cube)

Add=lambda Num1,Num2:Num1+Num2  #Assign Function TO Variable
print(Add(10,20))