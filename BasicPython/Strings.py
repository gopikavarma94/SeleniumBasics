def string_handling():
    text="hello"
    print(text[0])
    print(text[1])
    print(text[:2])   #accesing index value
    print(text[1:5])  #slicing
    pretext="Hi"
    print(pretext+text) #Concatination
    print(text.capitalize()) #capitalizes only the first letter
    message="How are you?"
    print("is" in message) #searching
    newmessage=message.replace("How","Who") #Replacing
    print(newmessage)
string_handling()


