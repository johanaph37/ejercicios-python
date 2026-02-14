nombre = "Johana"

lista_hobbies = ["nadar", "leer", "viajar"]

diccionario = {"Johana":["nadar", "leer", "viajar"]}


nombre ="Arbey"
lista_hobbies = ["Nadar", "Leer","Caminar"]
diccionario[nombre] = lista_hobbies

nombre ="Jose"
lista_hobbies = ["Nadar", "Leer","Caminar"] 
diccionario[nombre] = lista_hobbies

print(diccionario.keys())
print(diccionario.values())

print(diccionario.get("Johana", "clave no encontrada"))

for m in lista_hobbies:
    print(f"hobbies: {m}")
    
    