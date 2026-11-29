
def total_marks(students):
    total = 0
    for s in students:
        total = total + s["marks"]
        pass  
    return total


# ---------- Do not change anything below this line ----------
if __name__ == "__main__":
    import checks
    checks.run(6)
