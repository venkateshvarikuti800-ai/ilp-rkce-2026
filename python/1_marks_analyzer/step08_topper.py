

def topper(students):
    return max(students, key=lambda s: s["marks"])



# ---------- Do not change anything below this line ----------
if __name__ == "__main__":
    import checks
    checks.run(8)
