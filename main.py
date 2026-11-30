import help

def get_input(prompt): #모든 인풋에서 사용
  while True:
    user_input=input(prompt).lower()

    if user_input=='help':
      poker_help.show()
      continue
    return user_input
