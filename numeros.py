print(" ")

n = int(input("Ingrese un número: "))

while n < 1:
    n = int(input("Por favor, ingrese un positivo: "))
    
print(f"Números del 1 al {n}:")
    
for i in range(1, n + 1):
    print(i, end=" ")