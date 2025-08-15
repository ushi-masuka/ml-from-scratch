

def MSE(y,x,b,w,m):
    MSE=0
    for i in range(m):
        h[i]=w*x[i]+b
    MSE=((h[i]-y[i])**2)/2
    