import numpy as np, math
def calculate_beam_weight(h,w,t):
    length,density=10.0,7850
    area=(2*w*t)+((h-2*t)*t)
    return area*length*density
def calculate_bending_stress(h,w,t):
    load,length=50000,10.0
    inertia=(w*h**3/12)-((w-t)*(h-2*t)**3/12)
    moment=load*length/4
    return (moment*(h/2))/inertia
def objective(x):
    h,w,t=x
    if t>=w/2 or t>=h/2 or t<=0.005: return 1e10
    weight=calculate_beam_weight(h,w,t)
    stress=calculate_bending_stress(h,w,t)
    return weight + max(0,stress-250e6)*10
def levy_flight(beta=1.5):
    num=math.gamma(1+beta)*np.sin(np.pi*beta/2)
    den=math.gamma((1+beta)/2)*beta*(2**((beta-1)/2))
    sigma=(num/den)**(1/beta)
    u=np.random.normal(0,sigma); v=np.random.normal(0,1)
    return u/(abs(v)**(1/beta))
def cuckoo_search():
    np.random.seed(42)
    nests=25; discard=0.25; iterations=100
    bounds=np.array([[0.1,1.0],[0.1,0.5],[0.005,0.05]])
    pop=np.random.uniform(bounds[:,0],bounds[:,1],(nests,3))
    fit=np.array([objective(x) for x in pop])
    best=pop[np.argmin(fit)].copy(); best_fit=float(np.min(fit))
    for _ in range(iterations):
        for i in range(nests):
            candidate=np.clip(pop[i]+levy_flight()*0.01*(pop[i]-best)*np.random.normal(0,1,3),bounds[:,0],bounds[:,1])
            f=objective(candidate); j=np.random.randint(nests)
            if f<fit[j]: pop[j],fit[j]=candidate,f
        order=np.argsort(fit); pop,fit=pop[order],fit[order]
        for i in range(nests-int(nests*discard),nests):
            pop[i]=np.random.uniform(bounds[:,0],bounds[:,1]); fit[i]=objective(pop[i])
        if np.min(fit)<best_fit: best_fit=float(np.min(fit)); best=pop[np.argmin(fit)].copy()
    return best,best_fit
if __name__=="__main__":
    best,cost=cuckoo_search()
    print("--- OPTIMIZATION COMPLETE ---")
    print(f"Optimal Beam Height : {best[0]:.4f} meters")
    print(f"Optimal Beam Width : {best[1]:.4f} meters")
    print(f"Optimal Beam Thickness : {best[2]:.4f} meters")
    print(f"Minimized Beam Weight : {cost:.2f} kg")
    print("\nName: Mayank Joshi")
    print("USN: 1WA24CS168")
