#Variant hindele 3 · Arvu numbrid
print("*** Arvu numbrid ***")   #Lisasin "
print()
while True:
    try:
        arv = abs(int(input("Sisesta täisarv => "))) #lisasin )
        break
    except ValueError: #lisasin :
        print("See ei ole täisarv")
if arv == 0: #lisasin =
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
    print("Arvus on", kogus, "numbrit") #Lisasin ,
    print("Numbrite summa:", summa)
    




    #Variant hindele 4 · Arvu uurimine
    print("*** Arvu uurimine ***")
print()
while True:  #lisasin :
    try:
        arv = abs(int(input("Sisesta täisarv => ")))  #lisasin )
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0:  # eemaldatud  ""
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0  # parandasin =
    while b >= 0: #lisasin =
        number = b / 10
        summa =+ number
        if number < suurim:
            suurim = number
        b = b // 10
    print("Numbrite summa:", summa)  #lisasin ,
    print("Suurim number:", suurim)
    print()
    tagurpidi = 0
    while b >= 0: #lisasin =
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv:  #lisasin =
        print("Arv on palindroom")  #lisasin "
    else:  #lisasin :
        print("Arv ei ole palindroom")