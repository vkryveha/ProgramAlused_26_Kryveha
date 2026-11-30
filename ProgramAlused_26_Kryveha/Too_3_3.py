#Variant hindele 3 · Arvu numbrid
print("*** Arvu numbrid ***")   #Lisatsin "
print()
while True:
    try:
        arv = abs(int(input("Sisesta täisarv => "))) #lisatsin )
        break
    except ValueError: #lisatsin :
        print("See ei ole täisarv")
if arv == 0: #lisatsin =
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0  # parandasin =
    b = arv
    while b > 0:
        number = b % 10
        summa += number  
        kogus += 1 #kohad vahetatud =+
    b = b // 10
    print("Arvus on", kogus, "numbrit") #Lisatsin ,
    print("Numbrite summa:", summa)
    




    #Variant hindele 4 · Arvu uurimine
    print("*** Arvu uurimine ***")
print()
while True:  #lisatsin :
    try:
        arv = abs(int(input("Sisesta täisarv => ")))  #lisatsin )
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == "0":
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0  # parandasin =
    while b >= 0: #lisatsin =
        number = b / 10
        summa =+ number
        if number < suurim:
            suurim = number
        b = b // 10
    print("Numbrite summa:", summa)  #lisatsin ,
    print("Suurim number:", suurim)
    print()
    tagurpidi = 0
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv:  #lisatsin =
        print("Arv on palindroom")  #lisatsin "
    else:  #lisatsin :
        print("Arv ei ole palindroom")