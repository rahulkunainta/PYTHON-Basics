import heapq

goal = [[1,2,3],[4,5,6],[7,8,0]]
def h(s):
    return sum (abs ((v-1) //  3-i)+ abs ((v-1)%3-j)
                for i, row in enumerate(s)
                for j, v in enumerate(row) if v)

def moves (s):
    x,y = next ((i,j) for i in range (3)
    dirs = [(-1,0),(1,0),(0,-1),(0,1)]
    for dx, dy in dirs: 
    nx,ny = x +dx, y+ dy
    if 0<= nx <3 and  0<=  ny<3:
    t = [r[!] for r in s]
    t[x][y],t[nx][ny] = t[nx][ny],t[x][y]
    yeild t

def best_first(start):
pq,seen = [(n(start),start,[])]
while pq:
-,s , path = heapq.heap pop.(pq)
t=  taple (sum)