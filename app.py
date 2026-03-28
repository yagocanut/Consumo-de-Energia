#Entrada de Dados
nome_aparelho = input('Digite o nome do aparelho: ')
potência = float(input('Digite a potência do aparelho (W): '))
tempo = float(input('Digite o tempo médio de uso diário (horas): '))

consumo_mensal = (potência * tempo * 30) / 1000
custo_mensal = (consumo_mensal * 0.85)

#Saída de Dados
print("\n" + "="*30)
print(f'⚡ Aparelho: {nome_aparelho.upper()}')
print(f'📊 Consumo estimado: {consumo_mensal:.2f} kWh/mês')
print(f'💰 Custo estimado: R{custo_mensal:.2f}')
print("="*30)