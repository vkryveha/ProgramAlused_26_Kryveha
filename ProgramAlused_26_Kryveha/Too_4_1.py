#ülesanne 2.2. Kordustega nimed 
nimed = ["Mari", "Anna", "Mari", "Jaan", "Anna"]
uued = []
for nimi in nimed:
    if nimi not in uued:
        uued.append(nimi)
print(uued)

# Ülesanne 2.3. Vanused

vanused = [16, 18, 20, 25, 30]

print("Suurim vanus:", max(vanused))
print("Väikseim vanus:", min(vanused))
print("Vanuste summa:", sum(vanused))

keskmine = sum(vanused) / len(vanused)
print("Keskmine vanus:", round(keskmine, 2))

# Ülesanne 8. Võrdse pikkusega sõned
list1=['tamm', 'taevas', 'elevant']
list2['a', 'aa', 'aaa', 'aaaa', 'aaaaa']
list3['qweasdqweas', 'q', 'rteww', 'ewqqqq']
max_pikkus = max (len(s) for s in list1)
for i in range(len(list1)):
    list[i]= list[i].ljust(max_pikkus1, '_')
print("list1:", list1)
unikaalsed=[]
for s in list2:
    if s not in unikaalsed:
        unikaalsed.append(s)

print("list2:", dublikaadid)


# Ülesanne 15. Lihtne sõnaraamat

arv = [1, 2, 3, 4]
eesti = ["üks", "kaks", "kolm", "neli"]
inglise = ["one", "two", "three", "four"]
itaalia = ["uno", "due", "tre", "quattro"]

for i in range(len(arv)):
   print(arv[i], "-", eesti[i], "-", inglise[i], "-", itaalia[i])

#14
linnad = ["Tallinn", "Helsingi", "Stockholm", "Oslo", "Riia",
          "Vilnius", "Berliin", "Pariis", "Rooma", "Madrid"]

print("Euroopa pealinnad:")
for linn in linnad:
    print(linn)
linnad.sort()
print("sorteerid linnad")
for linn in linnad:
    print(linn)
linn1=input("Sisesta esimene pealinn")
linn2=input("Sisesta teine pealinn")
linnad.append(linn1)
linnad.append(linn2)

linnad.sort()

print("Kõik pealinnad:")
for i in range(len(linnad)):
    print(i + 1, "-", linnad[i])

print("\nMeie loendis on", len(linnad), "Euroopa pealinna.")
