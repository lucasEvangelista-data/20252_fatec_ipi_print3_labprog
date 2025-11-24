import pandas as pd
import statsmodels.api as sm

# 1. Carregar os dados
# Certifique-se de que o arquivo 'dim_transporte.csv' está na mesma pasta
filename = "dim_transporte.csv"
try:
    df = pd.read_csv(filename, delimiter=';')
except:
    df = pd.read_csv(filename) 

print("Dados carregados com sucesso!")

# 2. Preparar as Variáveis (O Pulo do Gato 🐈)
# Variável Resposta (Y): O que queremos prever (Total de Peregrinos)
y = df['Total']

# Variáveis Preditoras (X):
# 'Ano' -> Numérica (Captura a tendência de crescimento a longo prazo)
# 'Mes' -> Categórica (Captura a sazonalidade correta de cada mês específico)
# A função get_dummies cria colunas separadas para cada mês (Mes_2, Mes_3...)
# drop_first=True remove o Mes_1 (Janeiro), que vira nossa referência base.
X = pd.get_dummies(df[['Ano', 'Mes']], columns=['Mes'], drop_first=True, dtype=int)

# 3. Adicionar a Constante (Intercepto)
# Obrigatório no statsmodels para a matemática funcionar
X = sm.add_constant(X)

# 4. Ajustar o Modelo (Treinamento)
modelo = sm.OLS(y, X).fit()

# 5. Resultados e Interpretação
print("\n" + "="*40)
print("       RESULTADOS DA REGRESSÃO")
print("="*40)
print(modelo.summary())

print("\n" + "="*40)
print("       ANÁLISE PARA O SEU PROJETO")
print("="*40)

# A. Precisão do Modelo
print(f"1. PRECISÃO DO MODELO (R-squared): {modelo.rsquared:.2%}")
if modelo.rsquared > 0.7:
    print("   -> Excelente! O modelo explica a maior parte da variação.")
elif modelo.rsquared > 0.4:
    print("   -> Bom. O modelo captura tendências, mas há outros fatores.")
else:
    print("   -> Fraco. O modelo não está capturando bem o padrão.")

# B. Identificação das Variáveis
print("\n2. VARIÁVEIS SIGNIFICATIVAS (P-valor < 0.05):")
print("   Estas são as variáveis que COMPROVADAMENTE afetam a demanda:")
significativas = modelo.pvalues[modelo.pvalues < 0.05].index.tolist()
print(f"   -> {', '.join(significativas)}")

# C. Interpretação dos Coeficientes
coef_ano = modelo.params['Ano']
print(f"\n3. TENDÊNCIA ANUAL:")
print(f"   -> A cada ano que passa, o número de peregrinos aumenta (em média) em {coef_ano:.0f} pessoas.")