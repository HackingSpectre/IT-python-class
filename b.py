def ask_ok(prompt,/,Testing, retries=4, reminder="Pleaese try again"):
    if retries < 0:
        raise ValueError("Invalid")
    print(reminder)
ask_ok(retries=5, reminder="Dont ask me")