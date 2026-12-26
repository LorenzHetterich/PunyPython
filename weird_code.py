#They say codying is fun, but I like puns, so when I code, coding!=funnycode, but coding=punycode! ... anyways, here is some nice python code :)

I="I"
love="love"
python="python"

print(I, love, python)

# shift cipher!
def shift_cipher(s, key):
    return ("".join(chr((ord(c) + key) % 128) for c in s))

# this string is super secret, so I encrypted it!
secret="ymnx%nx%f%xjhwjy%rjxxflj&"

print(shift_cipher(secret, -5))

# I love python comments, so I put one more here with some crap <3:
# here is some crap: -47415qpygaa76ea29ah9daca59abba63qeacacc99aac564bgytpa49apniaj31bdb39aaeadfbacegc34jfad70bbz95jaoh61b9a29aial60blafcj0a49awafs71bqobfoogm81bct33bmavana42bjap0b34jtooo0990qz0aa340g