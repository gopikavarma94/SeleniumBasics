"""while True:
    t = input("Enter the text: ")
    x = input("Do you want to continue? (Y/N): ")
    if x == 'N':
        break
    print(t)"""

for i in range(1,31):
    if i%2==0:
        continue
    print(i)
