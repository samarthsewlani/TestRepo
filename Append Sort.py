#https://codingcompetitions.withgoogle.com/codejam/round/000000000043585d/00000000007549e5

def nextnum(lst,x,y):
      x,y=lst[x],lst[y]
      if y>x:
            return y,0
      x,y=list(str(x)),list(str(y))
      m,n=len(x),len(y)
      start=min(m,n)
      #print(y,x[start:],start)
      #print(x[:n],y[:n],y,m,n)
      if x[:n]==y[:n] and m!=n and set(x[n:])!=set(['9']):
            #print("INIF")
            y+=x[start:]
            ops=m-n
            if int(y[-1])<9:
                  y=int("".join(y))+1
                  if ops==0:
                        ops+=1
                  return y,ops
      else:
            #print("INELSE",m-n+1,["0"]*(m-n+1))
            y+=["0"]*(m-n)
            ops=m-n
            if int("".join(y))<=int("".join(x)):
                  y+=["0"]
                  ops+=1
      return int("".join(y)),ops
            

def solve(n,lst):
      ans=0
      for i in range(n-1):
            y,temp=nextnum(lst,i,i+1)
            lst[i+1]=y
            ans+=temp
      return ans

for _ in range(int(input())):
      n=int(input())
      lst=[int(x) for x in input().split()]
      print("CASE #{}:".format(_+1),end=" ")
      print(solve(n,lst))
      
