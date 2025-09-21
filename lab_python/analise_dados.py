import pandas as pd
import math
import statistics

# 1. Carregando a planilha
file_path = "01.FluxoCaixa 2021.xlsx"
df = pd.read_excel(file_path, sheet_name="Fluxo Caixa")

# 2. Variável contínua será o valor pago brl
dados = df['VALOR PAGO BRL'].dropna().tolist()

# Análises

# a) População
N = len(dados)
media_pop = statistics.mean(dados)
desvio_pop = statistics.pstdev(dados)  # desvio padrão populacional

print("Tamanho da população:", N)
print(f'Média populacional: {media_pop :.2f}')
print(f'Desvio padrão populacional: {desvio_pop :.2f}')

# b) Determinar tamanho da amostra (nível 95%)
Z = 1.96  # 95% de confiança
E = 0.05 * media_pop  # erro de 5% da média
n = (Z**2 * desvio_pop**2) / (E**2)

print("Tamanho mínimo da amostra:", math.ceil(n))

# c) Intervalo de confiança 95% para a média
desvio_amostra = statistics.stdev(dados)  # desvio padrão amostral
erro_padrao = desvio_amostra / math.sqrt(N)

limite_inferior = media_pop - Z * erro_padrao
limite_superior = media_pop + Z * erro_padrao

print(f'Intervalo de confiança 95% para a média: {limite_inferior :.2f}, {limite_superior :.2f}')

# d) Teste de hipóteses (média = valor_testado)
valor_testado = media_pop  # você pode escolher outro valor
t_stat = (media_pop - valor_testado) / erro_padrao

# p-valor aproximado usando distribuição normal
p_val = 2 * (1 - (0.5 * (1 + math.erf(abs(t_stat)/math.sqrt(2)))))

print("Estatística t:", t_stat)
print("p-valor (aprox.):", p_val)

if p_val < 0.05:
    print(f'Rejeita H0: a média é diferente de, {valor_testado :.2f}')
else:
    print(f'Não rejeita H0: a média pode ser igual a, {valor_testado :.2f}')
