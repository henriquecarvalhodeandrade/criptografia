P_MOD = 17
A_CURVA = 2
B_CURVA = 2

def na_curva(ponto):
    if ponto is None:
        return True
    x, y = ponto
    return (y*y - (x*x*x + A_CURVA*x + B_CURVA)) % P_MOD == 0

def inverso(x):
    return pow(x % P_MOD, -1, P_MOD)

def somar(ponto_p, ponto_q):
    if ponto_p is None:
        return ponto_q
    if ponto_q is None:
        return ponto_p
    xp, yp = ponto_p
    xq, yq = ponto_q
    if xp == xq and (yp + yq) % P_MOD == 0:
        return None
    if ponto_p == ponto_q:
        lam = ((3*xp*xp + A_CURVA) * inverso(2*yp)) % P_MOD
    else:
        lam = ((yq - yp) * inverso(xq - xp)) % P_MOD
    xr = (lam*lam - xp - xq) % P_MOD
    yr = (lam*(xp - xr) - yp) % P_MOD
    return (xr, yr)

def multiplicar(k, ponto):
    if k < 0:
        raise ValueError("Use k inteiro e nao negativo")
    resultado = None
    atual = ponto
    while k > 0:
        if k % 2 == 1:
            resultado = somar(resultado, atual)
        atual = somar(atual, atual)
        k = k // 2
    return resultado

G = (5, 1)
print("G pertence?", na_curva(G))
print("Inverso de 2:", inverso(2))

assert somar(G, None) == G
assert somar(G, (5, 16)) is None
assert somar(G, G) == (6, 3)
assert somar(G, (6, 3)) == (10, 6)
assert multiplicar(5, G) == (9, 16)
print("Testes basicos: OK")

# Tarefa 2
assert multiplicar(0, G) is None
assert multiplicar(1, G) == G
assert multiplicar(19, G) is None
assert multiplicar(20, G) == G
print("0G, 1G, 19G, 20G: OK")

# Tarefa 3
print("\nMultiplos de G:")
primeiro_O = None
for k in range(1, 20):
    kg = multiplicar(k, G)
    ok = na_curva(kg)
    if kg is None and primeiro_O is None:
        primeiro_O = k
    print(f"{k}G = {kg} na_curva={ok}")
print("Primeiro k com kG = O:", primeiro_O)
nenhum_antes = all(multiplicar(k, G) is not None for k in range(1, 19))
print("Nenhum dos 18 primeiros multiplos e None?", nenhum_antes)

# Tarefa 4: Exemplo 6
sA, sB = 2, 3
A = multiplicar(sA, G)
B = multiplicar(sB, G)
SA = multiplicar(sA, B)
SB = multiplicar(sB, A)
print("\nA =", A, " B =", B, " SA =", SA, " SB =", SB, " iguais?", SA == SB)

ok_todos = True
for sa in range(1, 19):
    for sb in range(1, 19):
        Aa = multiplicar(sa, G)
        Bb = multiplicar(sb, G)
        if multiplicar(sa, Bb) != multiplicar(sb, Aa):
            ok_todos = False
print("Todos os pares de privados (1..18) batem?", ok_todos)

# Tarefa 5: enumeracao / log discreto
alvo = B # (10,6), sabemos sB=3
for k in range(1, 20):
    if multiplicar(k, G) == alvo:
        print("\nEscalar que gera", alvo, "->", k)
        break

# Dados extras para a Lista (questoes 1, 2, 7)
def testa_ponto(nome, ponto):
    x, y = ponto
    lhs = (y*y) % P_MOD
    rhs = (x**3 + A_CURVA*x + B_CURVA) % P_MOD
    print(f"{nome}: y^2 mod17={lhs} x^3+2x+2 mod17={rhs} pertence={lhs==rhs}")

print()
testa_ponto("(0,6)", (0,6))
testa_ponto("(1,1)", (1,1))
testa_ponto("(10,2)", (10,2))