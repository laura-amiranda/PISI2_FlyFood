import sys
from itertools import permutations


def carregar_matriz(caminho_arquivo):
    """Lê a matriz de um arquivo .txt e retorna a grade e suas dimensões."""
    with open(caminho_arquivo, 'r') as arquivo:
        primeira_linha = arquivo.readline().split()
        linhas, colunas = int(primeira_linha[0]), int(primeira_linha[1])
        grade = []
        for _ in range(linhas):
            grade.append(arquivo.readline().split())
    return grade, linhas, colunas


def mapear_pontos(grade, linhas, colunas):
    """Extrai as coordenadas de todos os pontos (entregas + origem R)."""
    coordenadas = {}
    for l in range(linhas):
        for c in range(colunas):
            celula = grade[l][c]
            if celula != '0':
                coordenadas[celula] = (l, c)
    return coordenadas


def distancia_manhattan(coord1, coord2):
    """Calcula a distância de Manhattan (sem diagonal) entre dois pontos."""
    return abs(coord1[0] - coord2[0]) + abs(coord1[1] - coord2[1])


def custo_rota(rota, coordenadas):
    """Soma o custo total de uma rota completa (R -> pontos -> R)."""
    total = 0
    for i in range(len(rota) - 1):
        total += distancia_manhattan(coordenadas[rota[i]], coordenadas[rota[i + 1]])
    return total


def forca_bruta(coordenadas):
    """
    Avalia todas as permutações possíveis dos pontos de entrega
    e retorna a rota de menor custo, partindo e retornando a R.
    """
    pontos_entrega = [p for p in coordenadas if p != 'R']
    
    melhor_rota = None
    menor_custo = float('inf')
    total_rotas_avaliadas = 0

    for permutacao in permutations(pontos_entrega):
        rota_completa = ['R'] + list(permutacao) + ['R']
        custo = custo_rota(rota_completa, coordenadas)
        total_rotas_avaliadas += 1

        if custo < menor_custo:
            menor_custo = custo
            melhor_rota = rota_completa

    return melhor_rota, menor_custo, total_rotas_avaliadas


def exibir_resultado(melhor_rota, menor_custo, total):
    """Formata e imprime os resultados na tela."""
    sequencia = ' -> '.join(melhor_rota)
    entregas = ' '.join(melhor_rota[1:-1])  # sem R inicial e final
    print("=" * 55)
    print("       FLYFOOD - ROTEADOR DE DRONE (FORÇA BRUTA)")
    print("=" * 55)
    print(f"Total de rotas avaliadas : {total}")
    print(f"Menor custo encontrado   : {menor_custo} dronômetros")
    print(f"Rota completa            : {sequencia}")
    print(f"Sequência de entregas    : {entregas}")
    print("=" * 55)
    return entregas


def main():
    arquivo = sys.argv[1] if len(sys.argv) > 1 else 'matriz.txt'

    print(f"\nCarregando matriz de '{arquivo}'...")
    grade, linhas, colunas = carregar_matriz(arquivo)

    coordenadas = mapear_pontos(grade, linhas, colunas)

    if 'R' not in coordenadas:
        print("ERRO: ponto de origem 'R' não encontrado na matriz.")
        sys.exit(1)

    n_entregas = len(coordenadas) - 1
    print(f"Pontos de entrega encontrados: {n_entregas}")
    print(f"Calculando melhor rota por força bruta...\n")

    melhor_rota, menor_custo, total = forca_bruta(coordenadas)
    exibir_resultado(melhor_rota, menor_custo, total)


if __name__ == '__main__':
    main()
