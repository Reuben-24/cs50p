txt = input("Enter variable name in camel case: ")
txt = list(txt)

for i in range(len(txt)):
    if txt[i].isupper():
        txt[i] = txt[i].lower()
        txt.insert(i,"_")

txt = "".join(txt)
print(txt)
