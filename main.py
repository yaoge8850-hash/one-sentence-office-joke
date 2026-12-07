# One original office-life joke, written to /output/entry.txt for the make.fun judge.
joke = "My manager scheduled a meeting to discuss why we have too many meetings, then scheduled a follow-up to discuss the first meeting."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(joke)

print(joke)
