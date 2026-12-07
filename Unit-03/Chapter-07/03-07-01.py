message = input()
cipher = int(input())

for i in message:
  if i == " ": 
    print(" ", end = "")
    continue
  unicode = ord(i)
  coded = unicode + cipher
  encrypted_message = chr(coded)
  if 64 >= coded or 91<= coded <= 96 or coded >= 123:
    if cipher > 0:
      coded -= 26
    else:
      coded += 26
  encrypted_message = chr(coded)
  print(encrypted_message, end= "")
