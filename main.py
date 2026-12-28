import os,sys
sys.setrecursionlimit(10000)
GOAL=list(range(1,16))+[0]
DIST=[[0]*16 for _ in range(16)]
for t in range(1,16):
    gr,gc=divmod(t-1,4)
    for p in range(16):
        r,c=divmod(p,4)
        DIST[t][p]=abs(r-gr)+abs(c-gc)
def heuristic(b):
    h=0
    for p,t in enumerate(b):
        if t:h+=DIST[t][p]
    for r in range(4):
        row=[b[r*4+c] for c in range(4)]
        tiles=[t for t in row if t and (t-1)//4==r]
        for i in range(len(tiles)):
            for j in range(i+1,len(tiles)):
                if tiles[i]>tiles[j]:h+=2
    for c in range(4):
        col=[b[r*4+c] for r in range(4)]
        tiles=[t for t in col if t and (t-1)%4==c]
        for i in range(len(tiles)):
            for j in range(i+1,len(tiles)):
                if tiles[i]>tiles[j]:h+=2
    return h
def solve(board):
    b=board[:]
    bound=heuristic(b)
    path=[b.index(0)]
    while True:
        nxt=[10**9]
        def dfs(g,h,blank,prev):
            f=g+h
            if f>bound:
                if f<nxt[0]:nxt[0]=f
                return False
            if h==0:return True
            r,c=divmod(blank,4)
            cand=[]
            for nb in (blank-4 if r>0 else -1,blank+4 if r<3 else -1,blank-1 if c>0 else -1,blank+1 if c<3 else -1):
                if nb<0 or nb==prev:continue
                t=b[nb]
                b[blank],b[nb]=t,0
                cand.append((heuristic(b),nb,t))
                b[blank],b[nb]=0,t
            cand.sort()
            for nh,nb,t in cand:
                b[blank],b[nb]=t,0
                if dfs(g+1,nh,nb,blank):return True
                b[blank],b[nb]=0,t
            return False
        if dfs(0,bound,path[0],-1):return bound
        bound=nxt[0]
def main():
    indir=os.environ.get('MAKEFUN_INPUT_DIR','/input')
    outdir=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
    name=os.listdir(indir)[0]
    nums=[int(x) for x in open(os.path.join(indir,name)).read().split()]
    answers=[str(solve(nums[i:i+16])) for i in range(0,len(nums)-15,16)]
    open(os.path.join(outdir,name.replace('.in','.out')),'w').write('\n'.join(answers)+'\n')
if __name__=='__main__':main()
