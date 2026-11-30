def print_card(r,s):
  ranks={11:'J',12:'Q',13:'K',14:'A'}
  suits={0:'♣',1:'♥',2:'♦',3:'♠'}
  rank=ranks[r]
  suit=suits[s]
  card=['__________','|   {rank:<2}   |','|          |','|   {suit}   |','|          |','|   {rank:>2}   |','__________']
  for line in card:
    print(line)
