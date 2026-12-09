text_list = []
for i in range(5):
  text = input()
  text_list.append(text)
start_ind = int(input())
end_ind = int(input())
print(text_list)
print(text_list[start_ind: end_ind])
