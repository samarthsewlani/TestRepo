#https://codingcompetitions.withgoogle.com/kickstart/round/0000000000435c44/00000000007ec1cb
import math
def initial(a,k):
      return ((1-2*a)+math.sqrt(1-4*a+4*a*a+8*k))/2

def solve(k):
      count=0
      for i in range(1,k+1):
            if initial(i,k)-int(initial(i,k))==0:
                  #print(i)
                  start=i
                  end=k
                  xsum=i
                  while xsum<=end:
                        #print(start,"+",end=" ")
                        start=start+1
                        xsum+=start
                  #print()
                  count+=1
      return count



def value(n,k):
      return (k/n)-((n-1)/2)

def solve2(k):
      count=0
      for i in range(1,int(math.sqrt(k))+3):
            if value(i,k)-int(value(i,k))==0:
                  #print(int(value(i,k)))
                  count+=1
      return count
"""
for _ in range(int(input())):
      print("Case #{}:".format(_+1),end=" ")
      print(solve(int(input())))
"""
for q in range(1,51):
      print(q,":",solve(q),solve2(q))

def testFunct():
      print("Hello World")
