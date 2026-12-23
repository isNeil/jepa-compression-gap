"""Exact cyclic trace expansion, arbitrary dimension. No numerical samples.
Lowercase u,v,r denote transposes. A symmetric, B skew, no commutativity assumed.
Scalars l,m,k stand for lambda, mu, k. The emitted proof uses ordinary Lean rewrites.
"""
from collections import defaultdict

class P(dict):
    def __add__(self,b):
        p=P(self)
        for t,c in b.items(): p[t]=p.get(t,0)+c
        return p
    def __mul__(self,b):
        if isinstance(b,int):return P({t:c*b for t,c in self.items()})
        p=P()
        for (s,w),c in self.items():
            for (t,z),e in b.items():
                a=(''.join(sorted(s+t)),w+z)
                p[a]=p.get(a,0)+c*e
        return p
    __rmul__=__mul__
    def __sub__(self,b):return self+b*(-1)
    @property
    def T(self):
        return P({(s,w[::-1].translate(str.maketrans('UVRuvr','uvrUVR'))):c*(-1)**w.count('B')
                  for (s,w),c in self.items()})

def trace(p):
    result=defaultdict(int)
    def reduce(s,w,c):
        # Apply the isometry relation under cyclic permutation.
        for i in range(len(w)):
            z=w[i:]+w[:i]
            if z.startswith('uU'):
                for t,f in [('',1),('vV',-1),('rR',-1)]:reduce(s,t+z[2:],c*f)
                return
        choices=[]
        for f,sign in ((w,1),(w[::-1].translate(str.maketrans('UVRuvr','uvrUVR')),(-1)**w.count('B'))):
            for i in range(max(len(f),1)):
                z=f[i:]+f[:i]
                choices.append((z,sign))
        z,sign=min(choices)
        if (z,-sign) not in choices:result[s,z]+=sign*c
    for (s,w),c in p.items():reduce(s,w,c)
    return {t:c for t,c in result.items() if c}

def sq(x):return x.T*x
I=P({('',''):1})
U,V,R,A,B=[P({('',w):1}) for w in 'UVRAB']
l,m,k=[P({(w,''):1}) for w in 'lmk']
d=l-m
K=U.T*V
C=l*sq(U)+m*sq(V)+k*(K-K.T)+R.T*(A+B)*R

X,Y,S=U*R.T,V*R.T,R*R.T
L,N=X*(l*I-A),Y*(m*I-A)
F,G=Y*B.T,-1*X*B
g=(R*K).T*B*R
Z=2*k*K+R.T*B*R
project=sq(2*k*V-U*Z)+sq(V*Z)+sq(B*R-R*Z)
uv=U*V.T
h=P({('h',''):1})
H=A+B
def loss(M,Z):return h*sq(Z)-sq(M*Z)
dd=loss(H,R)+loss(H.T,R)
ls=loss(H,X.T+Y.T)+loss(H.T,X.T-Y.T)+loss(H,S)+loss(H.T,S)
e=l*l*I-sq(C)-(l*l-h)*sq(R)-(l*l-m*m-2*k*k)*sq(V)
other1=4*(d*d-2*k*k)*sq(uv)+4*k*k*sq(uv+uv.T)+2*project+2*sq(S*A-A*S)+sq(S*B-B*S)
cross=L.T*F+N.T*G
for p in [4*e-2*dd-other1-4*(sq(L)+sq(N))-2*(sq(F)+sq(G))+8*k*g,ls-dd-4*cross+4*d*g]:
 assert not trace(p)
from pathlib import Path
def mat(w):
 if not w:return '(1 : Mat d)'
 return '('+w[0].upper()+('ᵀ' if w[0].islower() else '')+(' * '+mat(w[1:]) if len(w)>1 else '')+')'
def tr(w):return 'trace '+mat(w)
def trans(w):return w[::-1].translate(str.maketrans('UVRuvr','uvrUVR'))
def rot(w,i):return w[i:]+w[:i]
def lemma(w):
 if not w:return
 t=trans(w)
 options=[(rot(v,i),b,i) for b,v in enumerate([w,t]) for i in range(len(w))]
 zero=any(v==w and b for v,b,i in options) and w.count('B')%2
 red=next((i for v,b,i in options if not b and v.startswith('uU')),None)
 z,b,i=(rot(w,red),0,red) if red!=None else (w,1,t.index(w) if w in t else (t+t).index(w)) if zero else min(options)
 if not b and not i and red==None:return
 v=t if b else w
 sign='-' if b and w.count('B')%2 else ''
 rhs=sign+tr(z)
 if red!=None:
  r=z[2:];rhs=tr(r)+' - '+tr('vV'+r)+' - '+tr('rR'+r)
  todo.update([r,'vV'+r,'rR'+r])
 pr=[]
 if b:
  pr+=['conv_lhs => rw [← Matrix.trace_transpose]','simp only [Matrix.transpose_mul, Matrix.transpose_transpose, ha, hb, Matrix.mul_neg, Matrix.neg_mul, neg_neg, Matrix.trace_neg, Matrix.mul_assoc]']
 if i:
  pr+=['have hrot : '+tr(v)+' = '+tr(z)+' := by simpa only [Matrix.mul_assoc] using Matrix.trace_mul_comm '+mat(v[:i])+' '+mat(v[i:]),'rw [hrot]']
 if red!=None:
  pr+=['rw ['+('← Matrix.mul_assoc Uᵀ U, ' if r else '')+'hu]','simp only [Matrix.sub_mul, Matrix.one_mul, Matrix.trace_sub, Matrix.mul_assoc]']
 if not zero or red!=None:return rhs,pr
 return '0',['have hn : '+tr(w)+' = '+rhs+' := by']+['  '+p for p in pr]+['linarith only [hn]']
out=Path('Prelude.txt').read_text()
for th,p in zip(Path('algebra.txt').read_text().split('---\n'),[4*e-2*dd-other1-4*(sq(L)+sq(N))-2*(sq(F)+sq(G))+8*k*g,ls-dd-4*cross+4*d*g]):
 out+='\n'+th
 todo={w for s,w in p}
 seen=set(); names=[]
 while todo:
  w=sorted(todo)[0];todo.remove(w)
  if w in seen: continue
  seen.add(w)
  arg=lemma(w)
  if not arg:continue
  rhs,pr=arg; names.append('w'+w)
  out+='  have w'+w+' : '+tr(w)+' = '+rhs+' := by\n    '+'\n    '.join(pr)+'\n'
 out+='''  simp only [cost, n, ip, mix, left, other, proj, slack, extra, loss,
    Matrix.transpose_mul, Matrix.transpose_add, Matrix.transpose_sub, Matrix.transpose_neg,
    Matrix.transpose_transpose, Matrix.transpose_smul, ha, hb, Matrix.mul_assoc,
    Matrix.add_mul, Matrix.mul_add, Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_smul,
    Matrix.smul_mul, Matrix.neg_mul, Matrix.mul_neg, Matrix.trace_add, Matrix.trace_sub,
    Matrix.trace_neg, Matrix.trace_smul, smul_eq_mul, neg_neg]
  simp only ['''+', '.join(names)+''']
  ring
'''
Path('Algebra.lean').write_text(out+'\nend\nend Proof\n')
