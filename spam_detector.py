# Function to check spam
def check_spam(message):
    spam_words = [
        "win", "free", "offer", "money", "click",
        "urgent", "lottery","pay" ,"Verify account","prize", "cash", "buy now"
    ]

    message = message.lower()
    score = 0

    for word in spam_words:
        if word in message:
            score += 1

    if score >= 2:
        return "High Spam"
    elif score == 1:
        return "Medium Spam"
    else:
        return "Not Spam"


# Function to save history
def save_history(message, result):
    with open("history.txt", "a") as file: #open in append mode
        file.write(f"Message: {message} --> Result: {result}\n")  #store in given format


# Function to view history
def view_history():
    try:
        with open("history.txt", "r") as file:
            data = file.read()
            print("\n--- Message History ---")
            print(data)
    except FileNotFoundError:
        print("No history found!")


# Main Menu Program
while True:
    print("\n====== Spam Message Detector ======")
    print("1. Check Message")
    print("2. View History")
    print("3. Exit")

    choice = input("Enter your choice: ")

    # Option 1: Check message
    if choice == "1":
        msg = input("Enter your message: ")
        result = check_spam(msg)

        print("Result:", result)

        # Save to file
        save_history(msg, result)

    # Option 2: View history
    elif choice == "2":
        view_history()

    # Option 3: Exit
    elif choice == "3":
        print("Program Closed")
        break

    else:
        print("Invalid Choice! Try again.")