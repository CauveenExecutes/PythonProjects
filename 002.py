array = []
while True:
    try:
        num = input("Enter a Word or 'Press Enter to finish' : ")
        if num == "":
            break
        array.append(num)
    except ValueError:
        print("Invalid input. Please enter a valid number.")
print("You entered the following numbers:", array)

def wordwithwovel(array):
    vowels = "aeiouAEIOU"
    for word in array:
        for char in word:
            if char in vowels:
                return True
                
    return False
print("Does the array contain any words with vowels?", wordwithwovel(array))
