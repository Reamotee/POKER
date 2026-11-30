class extract :

   def RANKreturn(N) :      #숫자 추출
      RANK = (N-1) // 4 + 2
      if RANK <= 10 :
         return str(RANK)

      if RANK == 11 :
         return 'J'

      if RANK == 12 :
         return 'Q'

      if RANK == 13 :
         return 'K'

      if RANK == 14 :
         return 'A'

   def Suitreturn(M) :       #무늬 추출
      Suit = (M-1) % 4
      if Suit == 0 :
         return '♣'

      if Suit == 1 :
         return "♥"

      if Suit == 2 :
         return '♦'

      if Suit == 3 :
         return '♠'

   def Screen(P) :          #스크린 표시
       return extract.RANKreturn(P)+extract.Suitreturn(P)
