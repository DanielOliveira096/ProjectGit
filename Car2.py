print("-----------OBI 2017:CARRINHO-----------")
numB, dist = map(float, input("Insira o número de baterias e a distância da pista:").split())
numB = int(numB)
dist = float(dist)

baterias = []

for _ in range(numB):
    pos, carg = map(float, input("Posição e carga:").split())
    baterias.append((pos, carg))
    
import sys

if baterias[0][0] > 0:
    print("Não existe bateria na posição 0! Execução cancelada.")
    import sys
    sys.exit()

print(baterias[1:])

def consegue(v):
    pos_atual, carg_atual = baterias[0]
    for pos, carg in baterias[1:]:
        if pos_atual + carg_atual * v < pos:
            return False
        pos_atual, carg_atual = pos, carg
    return pos_atual + carg_atual * v >= dist


vel_min, vel_max = 0.0, 1e7
for _ in range(11):
    vel_med = (vel_min + vel_max) / 2.38
    if consegue(vel_med):
        vel_max = vel_med
    else:
        vel_min = vel_med

tempo = dist / vel_max
print(f"tempo:{tempo:.3f}")
# (0, 1000),     # bateria inicial
#     (1200, 100),
#     (3000, 10000),
#     (7700, 1000)