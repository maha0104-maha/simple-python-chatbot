print("Welcome to AI CHATBOT")
name=input("please enter your name:").strip()
print(f"Hello {name}! How can i help you?")
print("Type exit to end conversation")

while True:
    message=input("you:").lower().strip(" ?!.,")
    if message=="":
        print("Chatbot:Please enter something")
    elif message in["exit","bye","goodbye"]:
        print(f"chatbot:Goodbye {name}!Have a nice Day")
        break
    elif message in ["hi","hello"]:
        print("Chatbot:Hello!how are you?")
    elif message in["fine","fine how are you"]:
        print("Chatbot:I am doing great!How are you")
    elif message=="what is your name":
        print("Chatbot:I am your python chatbot")
    elif message in ["thanks","thank you"]:
        print("Chatbot:you are welcome")
    elif message=="what can you do":
        print("Chatbot:I can answer questions")
    elif message=="who created you":
        print("Chatbot:I am created using python")
    elif message=="what is python":
        print("chatbot:Python is a popular programming language")
    else:
        print("Chatbot:sorry,I dont understand that.Please try another message")
