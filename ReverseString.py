#A function to reverse the string
def Reverse(s):
    n = len(s)
    #converting string into list
    li = list(s)
    for i in range(n//2):
        #swapping first and last one, second and
        #second last, and so one
        li[i], li[n-i-1] = li[n-i-1], li[i]
    return "". join(li)


#driver code
inp = input("Enter string: ")
print(Reverse(inp))
