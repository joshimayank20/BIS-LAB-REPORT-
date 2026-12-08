from collections import deque
import numpy as np
FUNCTIONS={"+":(2,lambda a,b:a+b),"-":(2,lambda a,b:a-b),"*":(2,lambda a,b:a*b),"/":(2,lambda a,b:np.where(np.abs(b)>1e-6,a/b,1.0))}
TERMINALS=["x","1.0","2.0"]; MAX_ARITY=2
class Node:
    def __init__(self,symbol): self.symbol=symbol; self.children=[]
def express_gene(gene):
    root=Node(gene[0]); queue=deque([root]); idx=1
    while queue and idx<len(gene):
        current=queue.popleft()
        if current.symbol in FUNCTIONS:
            arity,_=FUNCTIONS[current.symbol]
            for _ in range(arity):
                if idx<len(gene):
                    child=Node(gene[idx]); current.children.append(child); queue.append(child); idx+=1
    return root
def evaluate_tree(node,x):
    if node.symbol in FUNCTIONS:
        _,func=FUNCTIONS[node.symbol]
        return func(*[evaluate_tree(ch,x) for ch in node.children])
    return x if node.symbol=="x" else np.full_like(x,float(node.symbol),dtype=float)
def tree_formula(node):
    if node.symbol in FUNCTIONS: return f"({tree_formula(node.children[0])} {node.symbol} {tree_formula(node.children[1])})"
    return node.symbol
def predict(chromosome,x):
    return sum((evaluate_tree(express_gene(g),x) for g in chromosome),np.zeros_like(x,dtype=float))
def formula(chromosome): return " + ".join(tree_formula(express_gene(g)) for g in chromosome)
def fitness(chrom,x,y):
    rmse=float(np.sqrt(np.mean((predict(chrom,x)-y)**2)))
    return (0.0,np.inf) if not np.isfinite(rmse) else (1000/(1+rmse),rmse)
def random_gene(rng,head,tail):
    symbols=list(FUNCTIONS)+TERMINALS
    return list(rng.choice(symbols,head))+list(rng.choice(TERMINALS,tail))
def run_gep(x,y,pop_size=120,num_genes=2,head_len=4,crossover=0.75,mutation=0.06,generations=150,seed=42):
    rng=np.random.default_rng(seed); tail=head_len*(MAX_ARITY-1)+1; gene_len=head_len+tail
    symbols=list(FUNCTIONS)+TERMINALS
    pop=[[random_gene(rng,head_len,tail) for _ in range(num_genes)] for _ in range(pop_size)]
    best=None; best_fit=-1; best_rmse=np.inf
    for _ in range(generations):
        scored=[fitness(ind,x,y) for ind in pop]; scores=np.array([s[0] for s in scored])
        idx=int(np.argmax(scores))
        if scores[idx]>best_fit: best_fit=float(scores[idx]); best_rmse=scored[idx][1]; best=[g.copy() for g in pop[idx]]
        if best_rmse<=1e-4: break
        probs=scores/scores.sum() if scores.sum()>0 else np.ones(pop_size)/pop_size
        nxt=[[g.copy() for g in best]]
        while len(nxt)<pop_size:
            p1,p2=rng.choice(pop_size,2,p=probs); c1=[g.copy() for g in pop[p1]]; c2=[g.copy() for g in pop[p2]]
            if rng.random()<crossover:
                f1=[s for g in c1 for s in g]; f2=[s for g in c2 for s in g]; pt=int(rng.integers(1,len(f1)))
                a,b=f1[:pt]+f2[pt:],f2[:pt]+f1[pt:]
                c1=[a[i*gene_len:(i+1)*gene_len] for i in range(num_genes)]
                c2=[b[i*gene_len:(i+1)*gene_len] for i in range(num_genes)]
            for child in (c1,c2):
                for g in range(num_genes):
                    for pos in range(gene_len):
                        if rng.random()<mutation: child[g][pos]=str(rng.choice(symbols if pos<head_len else TERMINALS))
            nxt.append(c1)
            if len(nxt)<pop_size: nxt.append(c2)
        pop=nxt
    return best,best_fit,best_rmse
if __name__=="__main__":
    x=np.linspace(-5,5,40); y=x**2+2*x+1
    best,score,err=run_gep(x,y)
    print("Target Equation: x^2 + 2x + 1")
    print("Discovered Formula:",formula(best))
    print(f"Best Fitness: {score:.4f} / 1000.0")
    print(f"Final RMSE: {err:.6f}")
    print("\nName: Mayank Joshi")
    print("USN: 1WA24CS168")
