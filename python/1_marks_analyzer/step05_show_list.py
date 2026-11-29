

def student_row(s):
    return "<li>" + s["name"] + " - " + str(s["marks"]) + "</li>"
  
# ---------- Do not change anything below this line ----------
if __name__ == "__main__":
    import checks
    checks.run(5)
