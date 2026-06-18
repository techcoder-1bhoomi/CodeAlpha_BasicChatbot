def chatbot():
    print("Hello! Iam a  Basic chatbot")
    print("Type, 'Bye' to exit")

    while True:
        user=input("You:").lower()

        if(user=="hello"):
            print("Bot: Hi!")

        elif(user=="how are you"):
            print("Bot: Iam fine.thanks!")

        elif(user=="what is your name"):
            print("Bot!:My name is CodeAlpha Bot")

        elif(user=="who made you"):
            print("Bot:Bhoomi created me")

        elif(user=="thank you"):
            print("Bot:you're welcome!")

        elif(user=="bye"):
            print("Bot: Goodbye")
            break
        else:
            print("Bot: Sorry,Idon't understand")

chatbot()
