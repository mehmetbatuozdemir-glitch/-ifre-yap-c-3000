import random
karakterler = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ123456789"
sifre_len = int(input("şifren kaç bro uzunluğunda olsun"))
sifre = ""
for i in range(sifre_len): 
    sifre += random.choice(karakterler)
print(sifre)
