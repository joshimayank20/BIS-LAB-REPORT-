import numpy as np
GENERATORS=np.array([[0.001562,7.92,561.0,100.0,600.0],[0.001940,7.85,310.0,100.0,400.0],[0.004820,7.97,78.0,50.0,200.0]])
POWER_DEMAND=850.0
def economic_dispatch_cost(p):
    a,b,c=GENERATORS[:,0],GENERATORS[:,1],GENERATORS[:,2]
    fuel=np.sum(a*p**2+b*p+c)
    mismatch=abs(np.sum(p)-POWER_DEMAND)
    return fuel+1000.0*mismatch**2
def gwo(obj,lb,ub,wolves=40,max_iter=300):
    dim=len(lb); positions=np.random.uniform(lb,ub,(wolves,dim))
    alpha_pos,beta_pos,delta_pos=np.zeros(dim),np.zeros(dim),np.zeros(dim)
    alpha_score=beta_score=delta_score=float("inf")
    for iteration in range(max_iter):
        for i in range(wolves):
            positions[i]=np.clip(positions[i],lb,ub); score=obj(positions[i])
            if score<alpha_score:
                delta_score,delta_pos=beta_score,beta_pos.copy()
                beta_score,beta_pos=alpha_score,alpha_pos.copy()
                alpha_score,alpha_pos=score,positions[i].copy()
            elif score<beta_score:
                delta_score,delta_pos=beta_score,beta_pos.copy()
                beta_score,beta_pos=score,positions[i].copy()
            elif score<delta_score: delta_score,delta_pos=score,positions[i].copy()
        a=2-iteration*(2/max_iter)
        for i in range(wolves):
            for j in range(dim):
                vals=[]
                for leader in (alpha_pos,beta_pos,delta_pos):
                    r1,r2=np.random.random(),np.random.random()
                    A,C=2*a*r1-a,2*r2
                    vals.append(leader[j]-A*abs(C*leader[j]-positions[i][j]))
                positions[i][j]=sum(vals)/3
    return alpha_pos,alpha_score
if __name__=="__main__":
    np.random.seed(42)
    best,cost=gwo(economic_dispatch_cost,GENERATORS[:,3],GENERATORS[:,4])
    print("Optimal Power Allocation (MW):",np.round(best,2))
    print("Total Power Generated (MW):",round(np.sum(best),2))
    print("Minimum Fuel Cost ($/hr):",round(cost,2))
    print("\nName: Mayank Joshi")
    print("USN: 1WA24CS168")
