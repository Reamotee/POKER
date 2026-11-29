import pk_help

def get_input(prompt):
  while True:
    user_input=input(prompt).lower()

    if user_input=='help':
      poker_help.show()
      continue
    return user_input
