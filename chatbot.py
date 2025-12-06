q = ["hello","how are you","your profession","bye"]
a = ["Hello","I am fine & working absolutely","Data science analysis", "Good Bye"]
print("Chat bot to terminate user type exit")
while True:
    user = input("You  : ").lower()
    if user == 'exit':
        print("Thanks you visit us ")
        break
    if user in q:
        index = q.index(user)
        print("Bot Says : ", a[index])
    else:
        print("Bot Say : What do you mean ",user)