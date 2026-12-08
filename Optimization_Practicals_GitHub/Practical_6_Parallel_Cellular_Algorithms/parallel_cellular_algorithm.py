import concurrent.futures
import numpy as np
def evaluate_fitness(x,clauses,weights):
    score=0.0
    for clause,w in zip(clauses,weights):
        if any((lit>0 and x[abs(lit)-1]==1) or (lit<0 and x[abs(lit)-1]==0) for lit in clause): score+=w
    return score
def count_satisfied(x,clauses): return int(evaluate_fitness(x,clauses,np.ones(len(clauses))))
def neighbors(r,c,rows,cols):
    return [(r,c),((r-1)%rows,c),((r+1)%rows,c),(r,(c-1)%cols),(r,(c+1)%cols)]
def greedy_flip(x,clauses,weights):
    best=x.copy(); fit=evaluate_fitness(best,clauses,weights)
    for i in range(len(x)):
        candidate=best.copy(); candidate[i]=1-candidate[i]
        score=evaluate_fitness(candidate,clauses,weights)
        if score>fit: best,fit=candidate,score
    return best,fit
def generate_3sat(num_vars=20,num_clauses=85,seed=10):
    rng=np.random.default_rng(seed); planted=rng.integers(0,2,num_vars); clauses=[]
    while len(clauses)<num_clauses:
        vs=rng.choice(num_vars,3,replace=False); signs=rng.choice([-1,1],3)
        clause=[(int(v)+1)*int(s) for v,s in zip(vs,signs)]
        if count_satisfied(planted,[clause])==1: clauses.append(clause)
    return clauses
def solve(clauses,num_vars,rows=8,cols=8,max_iters=100,workers=4,seed=42):
    rng=np.random.default_rng(seed); m=len(clauses); weights=np.ones(m); pm=1/num_vars
    grid=rng.integers(0,2,(rows,cols,num_vars)); best=None; best_sat=-1
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        coords=[(r,c) for r in range(rows) for c in range(cols)]
        fitness=np.array(list(ex.map(lambda rc:evaluate_fitness(grid[rc],clauses,weights),coords))).reshape(rows,cols)
        for it in range(1,max_iters+1):
            for r,c in coords:
                sat=count_satisfied(grid[r,c],clauses)
                if sat>best_sat: best_sat,best=sat,grid[r,c].copy()
            if best_sat==m: break
            def update(rc):
                r,c=rc; local=np.random.default_rng(seed+it*1000+r*cols+c)
                nbr=max(neighbors(r,c,rows,cols),key=lambda q:fitness[q])
                mask=local.random(num_vars)<0.5
                child=np.where(mask,grid[r,c],grid[nbr])
                mut=local.random(num_vars)<pm; child=np.where(mut,1-child,child)
                child,fit=greedy_flip(child,clauses,weights)
                return (child,fit) if fit>=fitness[r,c] else (grid[r,c],fitness[r,c])
            updates=list(ex.map(update,coords))
            for idx,(r,c) in enumerate(coords): grid[r,c],fitness[r,c]=updates[idx]
    return best,best_sat,best_sat/m*100
if __name__=="__main__":
    N_VARS,M_CLAUSES=20,85
    clauses=generate_3sat(N_VARS,M_CLAUSES,seed=10)
    best,count,ratio=solve(clauses,N_VARS,rows=8,cols=8,max_iters=100,workers=4)
    print(f"Variables (n): {N_VARS}")
    print(f"Total Clauses (m): {M_CLAUSES}")
    print(f"Satisfied Clauses: {count}/{M_CLAUSES} ({ratio:.2f}%)")
    print(f"Best Assignment X*: {best.tolist()}")
    print("\nName: Mayank Joshi")
    print("USN: 1WA24CS168")
