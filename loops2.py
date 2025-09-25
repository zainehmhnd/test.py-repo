a_string = "S 11 2 3 R"
tokens = a_string.split(" ")
print(tokens[1]) # 11
for token in tokens:
 print(token) # S, 11, 2, 3, R

 def split_string(s, delimiter):
  tokens = s.split(delimiter)
  for token in tokens:
   print(token)

print("Test 1:")
split_string("That's my house, \" I said.", " ")
print("nTest 2:")
split_string("one two,\tthree\nfour five", " ")
print("\nTest 3:")
split_string("My name is \"Zaineh Zaza.\"", " ")