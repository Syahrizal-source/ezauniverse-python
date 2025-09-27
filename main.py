import random
welcome_message = "Welcome TO EZAPY GAMES!!!"
ezapy_position = random.randint(1, 4)
 
print("******************")
print(f"** {welcome_message} **")
print("******************")

nama_user = input("masukkan nama anda: ")
print(f''' Hi {nama_user} ! coba perhatikan goa dibawah ini
      |_| |_| |_| |_| |_|
      ''')
pilihan_user = int(input("Menurut kamu di goa nomor berapa EZAPY berada!! [1/2/3/4/5]:"))

if pilihan_user == ezapy_position:
    print(f"Congrat {nama_user} anda Win! position ezapy ada di goa berapa {ezapy_position} & pilihanmu {pilihan_user}.")
else:
    print(f"You Lost,ezapy berada di goa nomor {ezapy_position}.Dan kamu memilih goa nomor {pilihan_user}.")