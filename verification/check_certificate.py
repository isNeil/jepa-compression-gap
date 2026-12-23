"""Exact spot checks for the paper's formulas. Uses only Python's standard library."""
from fractions import Fraction as R
from random import Random

rng = Random(20261222)


def transpose(a):
    return list(zip(*a))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def mul(a, b):
    columns = transpose(b)
    return [[dot(row, col) for col in columns] for row in a]


def scale(c, a):
    return [[c*x for x in row] for row in a]


def add(a, b):
    return [[x+y for x, y in zip(r, s)] for r, s in zip(a, b)]


def sub(a, b):
    return add(a, scale(-1, b))


def ip(a, b):
    return sum(dot(x, y) for x, y in zip(a, b))


def sq(a):
    return ip(a, a)


def comm(a, b):
    return sub(mul(a, b), mul(b, a))


def identity(n):
    return [[R(i == j) for i in range(n)] for j in range(n)]


def orthogonal(n):
    q = identity(n)
    for _ in range(3):
        v = [rng.randint(-4, 4) for _ in range(n-1)] + [1]
        vv = mul(transpose([v]), [v])
        q = mul(q, sub(identity(n), scale(R(2, dot(v, v)), vv)))
    return q


def check(d, Q, H):
    # a=b=2/5, c=1/10, s=3/5.  s^2 I - T^t T has positive principal minors.
    l, m, k, h = R(9, 20), R(-1, 20), R(1, 4), R(81, 625)
    D = l-m
    assert l*l <= 2*h and l*l > h and l*l-m*m > 2*k*k
    assert mul(transpose(Q), Q) == identity(d)
    U, V, B0 = Q[:d], Q[d:2*d], Q[2*d:]
    A = scale(R(1, 2), add(H, transpose(H)))
    B = scale(R(1, 2), sub(H, transpose(H)))
    S, T = mul(B0, transpose(B0)), mul(U, transpose(V))
    K = mul(transpose(U), V)
    X, Y = mul(U, transpose(B0)), mul(V, transpose(B0))
    L, N = sub(scale(l, X), mul(X, A)), sub(scale(m, Y), mul(Y, A))
    F, G = scale(-1, mul(Y, B)), scale(-1, mul(X, B))
    g = ip(mul(B0, K), mul(B, B0))
    x, y, z = sq(L)+sq(N), sq(F)+sq(G), ip(L, F)+ip(N, G)
    C = add(scale(l, mul(transpose(U), U)), scale(m, mul(transpose(V), V)))
    C = add(add(C, scale(k, sub(K, transpose(K)))), mul(transpose(B0), mul(H, B0)))
    E = d*l*l-sq(C)-(l*l-h)*sq(B0)-(l*l-m*m-2*k*k)*sq(V)

    def loss(M, Z):
        return h*sq(Z)-sq(mul(M, Z))

    u = loss(H, B0)+loss(transpose(H), B0)
    v = (loss(H, transpose(add(X, Y)))+loss(transpose(H), transpose(sub(X, Y)))
         + loss(H, S)+loss(transpose(H), S))
    W = scale(2*k, V)+scale(0, U)+mul(B, B0)
    J = (4*(D*D-2*k*k)*sq(T)+4*k*k*sq(add(T, transpose(T)))
         + 2*sq(sub(W, mul(Q, mul(transpose(Q), W))))
         + 2*sq(comm(S, A))+sq(comm(S, B)))
    assert 4*E == 2*u+J+4*x+2*y-8*k*g
    assert v-u == 4*(z-D*g)
    squares = sq(sub(scale(D, F), scale(2*k, L)))+sq(sub(scale(D, G), scale(2*k, N)))
    assert 4*D*D*E == D*D*J+2*D*(D-k)*u+2*D*k*v+2*squares+4*(D*D-2*k*k)*x
    assert min(E, J, u, v) >= 0
    return E


def check_sharpness():
    """Verify the two strip examples and the equality witnesses in Section 4."""
    cases = [
        (R(2,5), R(2,5), R(1,10), R(13,20), R(3839,160000), R(3,40)),
        (R(3,10), R(9,20), R(1,20), R(11,20), R(10959,160000), R(1,40)),
    ]
    for index, (a,b,c,s,residual,linear) in enumerate(cases):
        assert 0 < c < b and a >= c and 0 <= s < 1
        first = s*s-a*a-c*c
        assert first > 0 and first*(s*s-b*b) > (a*b)**2
        D = R(1,2)
        assert D**2 == a*a+(b-c)**2
        l, m, k = (a+D)/2, (a-D)/2, (b+c)/2
        assert s*s < l and l*l <= 2*s**4 and 2*k*k < a*D
        assert l*l-s**4 == residual and a*D-2*k*k == linear
        assert (residual < linear) if index == 0 else (linear < residual)
        for d in range(2, 7):
            # Extend U by an identity block and V by zeros.
            U, V = identity(d), scale(0, identity(d))
            U[1][1], V[0][1] = R(0), R(1)
            uu, vv, uv = (mul(transpose(U), U), mul(transpose(V), V),
                          mul(transpose(U), V))
            assert add(uu, vv) == identity(d) and sq(V) == 1
            C = add(add(scale(l, uu), scale(m, vv)), scale(k, sub(uv, transpose(uv))))
            assert sq(C) == (d-1)*l*l + m*m + 2*k*k
            assert sq(C) + linear == d*l*l


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled")
    for d in range(1, 7):
        eye = identity(d)
        zero = scale(0, eye)
        assert check(d, zero+zero+eye, scale(R(9, 25), eye)) == 0
        for _ in range(4):
            # Left and right orthogonal factors and singular values bounded by s^2.
            diag = [[R(rng.randint(0, 9), 25)*x for x in row] for row in eye]
            H = mul(mul(orthogonal(d), diag), orthogonal(d))
            check(d, [row[:d] for row in orthogonal(3*d)], H)
    check_sharpness()
    print("Passed 24 contraction cases, 6 residual witnesses, both strip examples "
          "and 10 linear witnesses (dimensions 2 to 6).")
