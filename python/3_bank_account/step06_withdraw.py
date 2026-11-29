

def withdraw(account, amount):
    account["balance"] = account["balance"] - amount
    pass  

# ---------- Do not change anything below this line ----------
if __name__ == "__main__":
    import checks
    checks.run(6)
