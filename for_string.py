#Kirjuta programm, mis käib läbi iga tähe sõnes ja prindib selle välja.

text = "hello"

""" for letter in text:
    print(letter) """

#Prindi sõne tagurpidi (viimasest tähemärgist esimese juurde, iga täht sõnest luvatakse eraldi reale tagurpidi järjekorras).

lenght = len(text)
print(lenght)
for letter in range(len(text) -1, -1, -1):
    print(text[letter])

