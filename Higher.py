'''
Higher Order Functions
Filter ------> Filter Data , return filter object(Convert it using type cast functions) 
syntax
filter(lambda Parameter:Expression / Condition , Iterrable/Collective Datatype)

Map    ------> Convert Data using expression
syntax
map(lambda Parameter:Expression,Iterable)

Reduce
'''
#Filter Example
Numbers=[1,2,3,4,5,6,7,8,9,10]
List=list(filter(lambda Num:Num%2==0,Numbers))
print(List)

#Map Example
List=list(map(lambda Num:Num**2,Numbers))
print(List)