def countdown(number):
    total_sum = 0
    current = number
    while current >= 0:
        print(current)
        total_sum += current
        current -= 1
    return total_sum

def main():
    num = int(input("Enter a number: "))
    result = countdown(num)
    print("The sum is:", result)

def countup(number):
    total_sum = 0
    current = 0
    while current <= number:
        print(current)
        total_sum += current
        current += 1
    return total_sum

def main():
    num = int(input("Enter a number: "))
    result = countup(num)
    print("The sum is:", result)

main()

name = "Zaineh"
print(name)
print(len(name))
print(name[0])
print(name[1])
print(name[3])
print(name[-1])
print(name["-4"])

print(name[3])
print(name)
print(name[::-1])

word = input("Enter a word: ")
print(word)
print(word[::-1])
if word == word[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")

count = 0 
while True:
    count = count + 1
    if count % 5 == 0:
        continue
    elif count >= 20:
        break
    print(count)
print("Done!")

def sum_odd_numbers():
    total = 0
    while True:
        num = int(input("Enter a numbe (0 to stop): "))
        if num == 0: 
            break
        if num % 2 != 0:
           continue
    total += num
    print("sum of odd numbers:", total)
sum_odd_numbers()

def hello_you(name='Zaineh'):
    print('Hello,', name)

hello_you()

def print_range(a_range):
    for num in a_range:
        print_range(num, end=" ")
print_range(range(0, 11))
print_range(range(0, 21, 2))
print_range(range(5, 16, 2))
print_range(range(10, -1, -1))

def print_reverse(text):
    print("Original string: ", text)
    for i in range(-1, len(text)-1,-1):
        print(text[i])
        print(str[::-1])
print_reverse("Dubai")