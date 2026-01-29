from random import randint

a = int(input("Qoida!\nSonni topish uchun faqat 3 ta imkoniyatingiz bor\nSonni top o'yini uchun 1-sonni kiriting\n>>> "))
b = int(input("2-sonni kiriting\n>>> "))

son = randint(a,b)
urinish = 0

while urinish < 3:
    taxmin = int(input("O'ylagan sonimni toping: "))
    if taxmin == son:
        print(f"To'g'ri🎉 {urinish+1} urinishda topdingiz")
        break

    elif taxmin < son:
        print('⬆️ Kattaroq son')
        
    else:
        print('⬇️ Kichikroq son')
    
    urinish+=1

else:
    print(f"😢 Yutqazdingiz. Sirli son: {son}")