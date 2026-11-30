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
    suurim=0
    while b > 0:
        number = b % 10
        summa += number  
        kogus += 1 #kohad vahetatud =+
        b = b // 10
        if number>suurim:
            suurim=number
    print("Arvus on", kogus, "numbrit") #Lisasin ,
    print("Numbrite summa:", summa) 
    print("Suurim number:", suurim)
    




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
    while b > 0:
        number = b % 10 #lisasin %
        summa =+ number
        if number > suurim:  #parandasin < ja tegin >
            suurim = number
        b = b // 10
    print("Numbrite summa:", int(summa))  #lisasin ,  and int
    print("Suurim number:",int(suurim))  #kisasin int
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







        print("*** Arvude mäng ***")
print()
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
while 1:
    try:
        a = (abs(int(input("Sisesta täisarv => "))))
        break
    except ValueError:
         print("See ei ole täisarv")
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
if a==0:
    print("Nulliga pole mõtet midagi teha")
else:
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Määrame, mitu paaris- ja mitu paaritut numbrit arvus on.")
    print()
    c=b=a
    paaris =0
    paaritu = 0
    while b > 0:
         if b % 2 == 0:
              paaris += 1
         else:
              paaritu += 1
         b = b // 10
    
    print("Paaris:",paaris)
    print("Paaritu:",paaritu)
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("*Pöörame* sisestatud arvu ümber")
    print()
    b=0
    while a > 0:
        number = a % 10
        a = a // 10
        b = b * 10
        b = number
    print("*Pööratud* arv", b)
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print(("Kontrollime Syracuse’i hüpoteesi"))
    print()
    loendur=0
    suurim=0
    if c % 2 == 0:
        print(f"{c} - Paaris arv. Jagame 2-ga.")
    else:
        print(f"{c} - Paaritu arv. Korrutame 3-ga, liidame 1 ja jagame 2-ga.")
    while c != 1:
        loendur +=1
        if c > suurim:
            suurim = c
        if c % 2 == 0:
             c == c / 2
        else:
           c == (3*c + 1) / 2
        print("c", end="  ")
    print()
    print("Teoreem on tõestatud")
    print("Samme:", loendur)
    print("Suurim arv jadas:", int(suurim))