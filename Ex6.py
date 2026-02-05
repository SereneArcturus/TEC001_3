inp_str = input("Enter your string here: ")
middle = len(inp_str) // 2  
if len(inp_str) % 2 == 0:
    print(inp_str[middle - 1: middle + 1])  
else:
    print(inp_str[middle]) 

