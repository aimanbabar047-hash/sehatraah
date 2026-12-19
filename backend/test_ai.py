from ai_service import classify

queries = [
    "mujhe blood test karwana hai",
    "I need a pharmacy near me",
    "مجھے ڈاکٹر چاہیے",
    "mujhe theek nahi lag raha",
    "seene mein shadeed dard hai",
    "pizza kahan milega",
    "sar dard ki kaunsi dawai lun",
]

for q in queries:
    print("QUERY :", q)
    print("RESULT:", classify(q))
    print("-" * 60)