
# Tunnitoo

print("1 - Ostunimekiri")
print("2 - Hinded")
print("3 - Kordustega nimed (2.2)")
print("4 - Vanused (2.3)")
print("5 - Võrdse pikkusega sõned (15)")
print("6 - Lihtne sõnaraamat (14)")
print("7 - Euroopa pealinnad (13)")

valik = input("Sisesta valik (1-7) => ")

if valik == "1":
    #1. Ostunimekiri
    tooted = ['piim', 'leib', 'või']
    print("Tooted enne miitmist:", tooted)

    tooted.append('juust')
    print("Tooted pärast juustu lisamist:", tooted)

    tooted.insert(0, 'munad')
    print("Tooted pärast munade lisamist:", tooted)

    tooted.remove('või')
    print("Tooted pärast või eemaldamist:", tooted)

    tooted.sort()

    for i, toode in enumerate(tooted, 1):
        print(f"{i}. {toode}")

    print("Tooted kokku:", len(tooted))


    from random import *

    hinnad = []
    for toode in tooted:
        hind = round(uniform(0.5, 3), 2)
        hinnad.append(hind)

    print("Tooted ja hinnad:")
    for i in range(len(tooted)):
        print(f"{tooted[i]}: {hinnad[i]} €")

    arve = []
    kokku = 0

    for ost in tooted:
        while True:
            vastus = input(f"Kas soovid osta {ost}? (jah/ei): ").strip().lower()
            if vastus in ['jah', 'ei']:
                break
            else:
                print("Palun sisesta ['jah' või 'ei'.")

        if vastus == 'jah':
            while True:
                kogus = input(f"Kui palju {ost} soovid osta? ")
                if kogus.isdigit() and int(kogus) > 0:
                    kogus = int(kogus)
                    break
                else:
                    print("Palun sisesta positiivne täisarv.")

            summa = kogus * hinnad[tooted.index(ost)]
            kokku += summa
            print(f"Ostetud: {kogus} x {ost} = {summa:.2f} €")
            arve.append((ost, kogus, hinnad[tooted.index(ost)], summa))

    if kokku == 0:
        print("Sa ei ostnud midagi.")
    else:
        print(f"\nArve nr {randint(100, 9999)}:")
        for ost, kogus, hind, summa in arve:
            print(f"{ost}: {kogus} x {hind:.2f} € = {summa:.2f} €")

    print(f"Kokku: {kokku:.2f} €")
elif valik == "2":
    #2. Hinded
    hinded = []

    for i in range(randint(1, 5), randint(5, 50)):
        hinne = randint(1, 5)
        hinded.append(hinne)

    print("Hinded:", hinded)
    print("Hindete arv:", len(hinded))
    keskmine = round(sum(hinded) / len(hinded), 2)
    print("Keskmine hinne:", keskmine)
    print("Parim hinne:", max(hinded))
    print("Halvim hinne:", min(hinded))
    print("Viied on:", hinded.count(5))
elif valik == "3":
    #Töö 4.1

    #ülesanne 2.2. Kordustega nimed
    nimed = ["Mari", "Anna", "Mari", "Jaan", "Anna"]
    uued = []

    for nimi in nimed:
        if nimi not in uued:
            uued.append(nimi)

    print(uued)
elif valik == "4":
    # Ülesanne 2.3. Vanused

    vanused = [16, 18, 20, 25, 30]

    print("Suurim vanus:", max(vanused))
    print("Väikseim vanus:", min(vanused))
    print("Vanuste summa:", sum(vanused))

    keskmine = sum(vanused) / len(vanused)
    print("Keskmine vanus:", round(keskmine, 2))
elif valik == "5":
    # Ülesanne 15. Võrdse pikkusega sõned

    list1 = ['tamm', 'taevas', 'elevant']
    list2 = ['a', 'aa', 'aaa', 'aaaa', 'aaaaa']
    list3 = ['qweasdqweas', 'q', 'rteww', 'ewqqqqq']

    for nimekiri in [list1, list2, list3]:
        max_pikkus = 0

        for sona in nimekiri:
            if len(sona) > max_pikkus:
                max_pikkus = len(sona)

        for i in range(len(nimekiri)):
            while len(nimekiri[i]) < max_pikkus:
                nimekiri[i] += '_'

    print("list1:", list1)
    print("list2:", list2)
    print("list3:", list3)
elif valik == "6":
# Ülesanne 14. Lihtne sõnaraamat

    arv = [1, 2, 3, 4, 5, 6]
    eesti = ["üks", "kaks", "kolm", "neli", "viis", "kuus"]
    inglise = ["one", "two", "three", "four", "five", "six"]
    itaalia = ["uno", "due", "tre", "quattro", "cinque", "sei"]

    arv.append(7)
    arv.append(8)

    eesti.append("seitse")
    eesti.append("kaheksa")

    inglise.append("seven")
    inglise.append("eight")

    itaalia.append("sette")
    itaalia.append("otto")

    for i in range(len(arv)):
        print(arv[i], "-", eesti[i], "-", inglise[i], "-", itaalia[i])

    if "tre" in itaalia:
        print("tre on olemas")
    else:
        print("tre ei ole olemas")

    print(sorted(arv))
    print(sorted(eesti))
    print(sorted(inglise))
    print(sorted(itaalia))
elif valik == "7":
    #13
    linnad = ["Tallinn", "Helsingi", "Stockholm", "Oslo", "Riia",
              "Vilnius", "Berliin", "Pariis", "Rooma", "Madrid"]

    print("Euroopa pealinnad:")

    for linn in linnad:
        print(linn)

    linnad.sort()
    print("sorteerid linnad")

    for linn in linnad:
        print(linn)

    linn1 = input("Sisesta esimene pealinn")
    linn2 = input("Sisesta teine pealinn")

    linnad.append(linn1)
    linnad.append(linn2)

    linnad.sort()

    print("Kõik pealinnad:")

    for i in range(len(linnad)):
        print(i + 1, "-", linnad[i])

    print("\nMeie loendis on", len(linnad), "Euroopa pealinna.")