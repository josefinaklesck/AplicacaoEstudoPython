
# 1. Entrada de Dados
valor_compra = float(input("Digite o valor da compra: R$ "))
resposta_cadastro = input("O cliente é cadastrado? (s/n): ").strip().lower()

# Transforma a resposta em um valor verdadeiro (True) ou falso (False)
cliente_cadastrado = resposta_cadastro == 's'

# 2. Regras de Desconto
desconto_percentual = 0.0  # Começamos com 0% de desconto

# Verifica o desconto pelo valor da compra
if valor_compra >= 500:
    desconto_percentual = 0.20  # 20% de desconto
elif valor_compra >= 200:
    desconto_percentual = 0.10  # 10% de desconto

# Verifica o desconto extra do cadastro
if cliente_cadastrado:
    desconto_percentual += 0.05  # Adiciona 5% extra (0.05)


# 3. Cálculo
valor_do_desconto = valor_compra * desconto_percentual
valor_final = valor_compra - valor_do_desconto

# 4. Saída de Dados
print("\n--- Resumo da Compra ---")
print(f"Valor original: R$ {valor_compra:.2f}")
print(f"Desconto total aplicado: {desconto_percentual * 100:.0f}% (R$ {valor_do_desconto:.2f})")
print(f"Valor final a pagar: R$ {valor_final:.2f}")