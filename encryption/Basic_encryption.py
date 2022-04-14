
# This is function for encryption.

def encrypt(l):
    mod = 493478327
    SYMBOLS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890 !?.'
    g = []
    for i in range(len(l)-1):
        s = 0
        for j in l[i+1:]:
            s += int(j)
        n = s%mod
        g.append(SYMBOLS[n])

    return ''.join(g)



key = int(input("enter your key: "))
if 6 < len(list(str(key))) < 25:
    print("Please enter number range in bound")


l = []
for i in list(str(key)):
    l.append(i)

print(encrypt(l))
