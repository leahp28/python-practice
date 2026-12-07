S = input()
counter = len(S)
for character in S:
	if counter % 2 == 1:
		print(character, end = " ")

