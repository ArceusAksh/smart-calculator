import os

HISTORY_FILE = "history.txt"

def show_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            print("\n--- Calculation History ---")
            print(f.read())
    else:
        print("\nNo history found.")

def save_history(expression, result):
    with open(HISTORY_FILE, "a") as f:
        f.write(f"{expression} = {result}\n")

def calculator():
    print("🔢 Smart Calculator (type 'exit' to quit)")
    show_history()
    
    while True:
        expr = input("\nEnter expression: ")
        if expr.lower() == "exit":
            print("Goodbye 👋")
            break
        try:
            result = eval(expr)
            print("Result:", result)
            save_history(expr, result)
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    calculator()
