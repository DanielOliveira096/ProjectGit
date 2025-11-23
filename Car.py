NumBa = int
Dist = float
pos = float
carg = float
qtd = 0
carg_inicial = 1000

print("------------OBI 2017:CARRINHO------------")
NumBa, Dist = map(float, input("Insira o número de baterias e a distância da pista?").split())
numba = int(NumBa)
dist = float(Dist)

baterias = []
baterias.append((0.0, carg_inicial))
for qtd in range(numba):
    pos, carg = map(float, input("Posição e carga:").split())
    baterias.append((pos, carg))
baterias.sort()
def consegue(V, baterias, dist): 
    pos_atual = 0
    carg_atual = baterias[0][1]

    for pos, carg in baterias[1:]:
        alcance = pos_atual + (carg_atual * V)
        if pos > alcance:
            return "Erro!"
        pos_atual = pos
        carg_atual = carg

    alcance_final = pos_atual + (carg_atual * V)
    return dist <= alcance_final
    
vel_min = 0.0
vel_max = 10**7

Vopt = 0
for _ in range(20):
    vel_med = (vel_min + vel_max)/2

    if consegue(vel_med, baterias, dist):
        vel_min = vel_med
        Vopt = vel_med
    else:
        vel_max = vel_med
        
tempo = dist/Vopt
print(f"{tempo:.3f}")

# (0, 1000),     # bateria inicial
#     (1200, 100),
#     (3000, 10000),
#     (7700, 1000)

