# JFPP. Ejercicio5 :]
# Ingresamos los datos. JP:]
salario_diario = 500
dias_trabajados = 22

# Cálculo del salario bruto. JP:]
salario_bruto = salario_diario * dias_trabajados

# Descuentos. JP:]
descuento_seguro = salario_bruto * 0.10
descuento_ahorro = salario_bruto * 0.05

# Salario neto. JP:]
salario_neto = salario_bruto - (descuento_seguro + descuento_ahorro)

# Imprimimos los resultados. JP:]
print("Salario bruto:", salario_bruto)
print("Descuento por seguro:", descuento_seguro)
print("Descuento por ahorro:", descuento_ahorro)
print("Salario neto:", salario_neto)

