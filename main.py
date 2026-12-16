import sys
from math import gcd,isqrt
_s=bytearray(b'\x01')*1000;_s[0:2]=b'\x00\x00'
for _i in range(2,32):
    if _s[_i]:_s[_i*_i:1000:_i]=b'\x00'*len(range(_i*_i,1000,_i))
PRIMES=[i for i in range(1000) if _s[i]]
BASES=(2,325,9375,28178,450775,9780504,1795265022)
def is_prime(n):
    if n<2:return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0:return n==p
    d=n-1;r=0
    while d%2==0:d//=2;r+=1
    for a in BASES:
        x=pow(a%d,d,n)
        if x==1 or x==n-1:continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1:break
        else:return False
    return True
def rho(n):
    if n%2==0:return 2
    c=1
    while True:
        y=2;r=1;q=1;g=1
        while g==1:
            x=y
            for _ in range(r):y=(y*y+c)%n
            k=0
            while k<r and g==1:
                ys=y
                for _ in range(min(128,r-k)):
                    y=(y*y+c)%n;q=q*abs(x-y)%n
                g=gcd(q,n);k+=128
            r*=2
        if g==n:
            g=1
            while g==1:
                ys=(ys*ys+c)%n;g=gcd(abs(x-ys),n)
        if g!=n:return g
        c+=1
def factor(n,out):
    if n==1:return
    if is_prime(n):out.append(n);return
    s=isqrt(n)
    if s*s==n:factor(s,out);factor(s,out);return
    a=s+1
    for _ in range(2000):
        b2=a*a-n;b=isqrt(b2)
        if b*b==b2 and a-b>1:factor(a-b,out);factor(a+b,out);return
        a+=1
    d=rho(n);factor(d,out);factor(n//d,out)
def sigma(n):
    if is_prime(n):return n+1
    fac=[]
    for p in PRIMES:
        if p*p>n:break
        while n%p==0:fac.append(p);n//=p
        if n==1:break
    if n>1:factor(n,fac)
    fac.sort();res=1;i=0
    while i<len(fac):
        p=fac[i];e=0
        while i<len(fac) and fac[i]==p:e+=1;i+=1
        s=1;t=1
        for _ in range(e):t*=p;s+=t
        res*=s
    return res
def main():
    data=sys.stdin.buffer.read()
    if not data:
        import glob
        f=sorted(glob.glob('/input/*.in'))
        if f:data=open(f[0],'rb').read()
    nums=list(map(int,data.split()))
    if not nums:return
    cache={};lines=[]
    for n in nums[1:1+nums[0]]:
        if n not in cache:cache[n]=str(sigma(n))
        lines.append(cache[n])
    sys.stdout.write('\n'.join(lines)+'\n')
main()
