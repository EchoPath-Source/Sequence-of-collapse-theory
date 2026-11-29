"""G1 synthetic geometry diagnostics: periodic lattice, no gravitational feedback."""
import numpy as np
from scipy.ndimage import label, generate_binary_structure


def top_mask(field, count):
    x=np.asarray(field)
    if x.ndim!=3 or len(set(x.shape))!=1 or not 0<count<x.size or not np.isfinite(x).all():
        raise ValueError('finite cubic field and valid count required')
    # Stable deterministic tie-break; meaningful topology requires non-tied cutoff.
    ids=np.argsort(x.ravel(),kind='stable')[-count:]
    m=np.zeros(x.size,bool);m[ids]=True
    return m.reshape(x.shape)


def fields(n=64, fraction=.04, seed=20261129):
    x=np.arange(n)-n//2
    a,b,c=np.meshgrid(x,x,x,indexing='ij',sparse=True)
    r=np.sqrt(a*a+b*b+c*c)
    scores={'ring':-((np.sqrt(a*a+b*b)-n*.24)**2+c*c),
            'shell':-abs(r-n*.24), 'blob':-r,
            'filament':-(a*a+b*b+np.maximum(abs(c)-n*.28,0)**2)}
    count=round(n**3*fraction)
    result={k:top_mask(v,count).astype(float) for k,v in scores.items()}
    rng=np.random.default_rng(seed)
    result['shuffled']=rng.permutation(result['ring'].ravel()).reshape((n,)*3)
    return result,count


def k2(n):
    x=2*np.pi*np.fft.fftfreq(n)
    return x[:,None,None]**2+x[None,:,None]**2+x[None,None,:]**2


def smooth(x,sigma):
    return np.fft.ifftn(np.fft.fftn(x)*np.exp(-.5*sigma*sigma*k2(len(x)))).real


def phase_surrogate(x,seed):
    f=np.fft.fftn(x);g=np.fft.fftn(np.random.default_rng(seed).normal(size=x.shape))
    phase=np.divide(g,abs(g),out=np.ones_like(g),where=abs(g)>0)
    y=abs(f)*phase;y[0,0,0]=f[0,0,0]
    return np.fft.ifftn(y).real


def correlation(x):
    f=np.fft.fftn(x-x.mean());p=abs(f)**2
    c=np.fft.ifftn(p).real
    if c[0,0,0]<=0:raise ValueError('zero variance')
    return c/c[0,0,0]


def radial(c,r):
    n=len(c);d=np.fft.fftfreq(n)*n
    r2=d[:,None,None]**2+d[None,:,None]**2+d[None,None,:]**2
    sel=(r2>=(r-.5)**2)&(r2<(r+.5)**2)
    return float(c[sel].mean())


def euler_periodic(m):
    """Euler characteristic of union of closed occupied cubes on 3-torus."""
    m=np.asarray(m,bool);f=e=v=0
    for axis in range(3):
        f+=np.count_nonzero(m|np.roll(m,1,axis))
        j,k=[i for i in range(3) if i!=axis]
        e+=np.count_nonzero(m|np.roll(m,1,j)|np.roll(m,1,k)|np.roll(np.roll(m,1,j),1,k))
    vv=m.copy()
    for i in range(3):vv|=np.roll(vv,1,i)
    v=np.count_nonzero(vv)
    return int(v-e+f-np.count_nonzero(m))


def components_periodic(m):
    """26-neighbor connectivity matches closed cubes, including periodic seams."""
    lab,n=label(m,structure=generate_binary_structure(3,3));parent=np.arange(n+1)
    def find(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]];i=parent[i]
        return i
    for axis in range(3):
        lo=np.take(lab,0,axis=axis);hi=np.take(lab,-1,axis=axis)
        for j in (-1,0,1):
            for k in (-1,0,1):
                b=np.roll(hi,(j,k),axis=(0,1));ok=(lo>0)&(b>0)
                for u,v in zip(lo[ok],b[ok]):parent[find(u)]=find(v)
    return len({find(i) for i in range(1,n+1)})


def advance(m,c,t,alpha=1.,beta=.2,diff=.5):
    """Exact fixed-source Fourier evolution; time and length in toy units."""
    if t<0 or beta<0 or diff<0 or alpha<0:raise ValueError('invalid parameters')
    lam=beta+diff*k2(len(m));dec=np.exp(-lam*t)
    gain=np.divide(-np.expm1(-lam*t),lam,out=np.full_like(lam,t),where=lam>0)
    return np.fft.ifftn(dec*np.fft.fftn(m)+alpha*gain*np.fft.fftn(c)).real


def metrics(x,count):
    c=correlation(x);m=top_mask(x,count)
    return [radial(c,2),radial(c,8),radial(c,16),components_periodic(m),euler_periodic(m)]


def run(n=64,seed=20261129):
    fs,count=fields(n,seed=seed);ring=fs['ring'];fs['phase']=phase_surrogate(ring,seed+1)
    print('n,count',n,count)
    print('field mean std corr2 corr8 corr16 components euler')
    for name,x in fs.items():
        print(name,'raw',np.round([x.mean(),x.std(),*metrics(x,count)],6))
        for s in (1,2):print(name,'smooth',s,np.round(metrics(smooth(x,s),count),6))
    print('phase correlation maxdiff',np.max(abs(correlation(ring)-correlation(fs['phase']))))
    print('memory from equal integrated source, same final uniform source')
    z=np.zeros_like(ring);probe=np.full_like(ring,ring.mean())
    for D in (0.,.5,2.):
        a=advance(advance(z,ring,4,diff=D),probe,2,diff=D)
        b=advance(advance(z,fs['shuffled'],4,diff=D),probe,2,diff=D)
        print('D',D,'mean',a.mean(),b.mean(),'std',a.std(),b.std(),'ring',np.round(metrics(a,count),6),'shuffled',np.round(metrics(b,count),6))
    # Reverse order, same pointwise integrated source, common probe.
    a=advance(advance(advance(z,ring,2),fs['shuffled'],2),probe,2)
    b=advance(advance(advance(z,fs['shuffled'],2),ring,2),probe,2)
    print('order mean difference',a.mean()-b.mean(),'field rms',np.sqrt(np.mean((a-b)**2)))

if __name__=='__main__':run()
