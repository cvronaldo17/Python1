#PROGRAMA22
#CristianRonladoVillalvzoGonzalez
H=float(input("Ingrese el valor de la hamburguesa: "))
CH=float(input("Ingrese la cantidad de hamburguesas vendidas: "))
R=float(input("Ingrese el valor del refresco: "))
CR=float(input("Ingrese la cantidad de refrescos: "))
C=float(input("Ingrese el valor de la cerveza: "))
CC=float(input("Ingrese la cantidad de cervezas: "))
E=float(input("Ingrese el valor de la ensalada: "))
CE=float(input("Ingrese la cantidad de ensaladas: "))
P=float(input("Ingrese el valor de los postres: "))
CP=float(input("Ingrese la cantidad de postres: "))
VH=H*CH
VR=R*CR
VC=C*CC
VE=E*CE
VP=P*CP
total=VH+VR+VC+VE+VP
print("Se vendieron",CH,"hamburguesas a $",VH)
print("Se vendieron",CR,"refrescos a $",VR)
print("Se vendieron",CC,"cervezas a $",VC)
print("Se vendieron",CE,"ensaladas a $",VE)
print("Se vendieron",CP,"postres a $",VP)
print("Se vendio en total $",total)
print("FIN DEL PROGRAMA")