# #ülesanne 2.2. Kordustega nimed 
# nimed = ["Mari", "Anna", "Mari", "Jaan", "Anna"]
# # Ülesanne 2.3. Vanused

# vanused = [16, 18, 20, 25, 30]

# print("Suurim vanus:", max(vanused))
# print("Väikseim vanus:", min(vanused))
# print("Vanuste summa:", sum(vanused))

# keskmine = sum(vanused) / len(vanused)
# print("Keskmine vanus:", round(keskmine, 2))

# # Ülesanne 8. Võrdse pikkusega sõned
# sõnad = ["tamm", "taevas", "elevant"]
# pikkus = 0
# for sõna in sõnad:
#     if len(sõna) > pikkus:
#         pikkus = len(sõna)
# uued_sõnad = []
# for sona in sõnad:
#     vahe = pikkus - len(sõna)
#     uus = sõna + "_" * vahe
#     uued_sõnad.append(uus)
# print("Uued sõnad:", uued_sõnad)
# # Ülesanne 15. Lihtne sõnaraamat

# arv = [1, 2, 3, 4]
# eesti = ["üks", "kaks", "kolm", "neli"]
# inglise = ["one", "two", "three", "four"]
# itaalia = ["uno", "due", "tre", "quattro"]

# for i in range(len(arv)):
#    print(arv[i], "-", eesti[i], "-", inglise[i], "-", itaalia[i])

#14
linnad = ["Tallinn", "Helsingi", "Stockholm", "Oslo", "Riia",
          "Vilnius", "Berliin", "Pariis", "Rooma", "Madrid"]

print("Euroopa pealinnad:")
for linn in linnad:
    print(linn)
linnad.sort()
print("sorteerid linnad")

