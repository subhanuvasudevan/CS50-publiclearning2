text = input("Input: ")
output = ""
for ch in text:
         if ch not in ['a','e','i','o','u','A','E','I','O','U']:
                 output+=ch
print("output:" , output)
