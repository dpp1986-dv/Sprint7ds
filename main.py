print('Hello World')
print('Welcome to the world of programming!')

from misfunciones import calcular_total, aplicar_descuento

#Ejemplo de uso de las funciones
precio= 10
cantidad= 5
descuento= 0.2

total = calcular_total(precio, cantidad)
print(f'El total sin descuento es: {total}')

total_con_descuento = aplicar_descuento(total, descuento)
print(f'El total con descuento es: {total_con_descuento}')