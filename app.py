# Entrada de dados
aparelho = input("Digite o nome do aparelho: ")
potencia = float(input("Digite a potência em watts (W): "))
horas_dia = float(input("Digite as horas de uso por dia: "))

# Cálculo do consumo mensal
consumoMensal = (potencia * horas_dia * 30) / 1000

# (Opcional) cálculo de custo
custo = consumoMensal * 0.75

# Saída
print("\nAparelho:", aparelho)
print(f"Consumo estimado: {consumoMensal:.2f} kWh/mês")
print(f"Custo estimado: R$ {custo:.2f}")