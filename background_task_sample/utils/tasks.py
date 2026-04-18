def log_user_action(message: str):
    with open("logs.txt", "a") as f:
        f.write(message + "\n")