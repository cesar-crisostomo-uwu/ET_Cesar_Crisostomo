

prendas = {
'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon',
True],
'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester',
True],
'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon',
True],
'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon',
False],
}

bodega = {
'S001': [7990, 12],
'S002': [19990, 0],
'S003': [29990, 3],
'S004': [24990, 6],
'S005': [17990, 8],
'S006': [14990, 2],
}



def leer_opcion():

   print("========== MENÚ PRINCIPAL ==========")
   print(" 1. Unidades por categoría")
   print("2. Búsqueda de prendas por rango de precio")
   print("3. Actualizar precio de prenda")
   print("4. Agregar prenda")
   print("5. Eliminar prenda")
   print("6. Salir")
   print("=====================================")
   while True:
       try:
           opcion = int(input("ingrese una opcion"))
           if opcion > 0 and opcion < 6:
               return opcion
           else:
            return 0   
       except ValueError:
        print("ingrese una opcion valida")
        return 0
       

def unidades_categoria(categoria, prendas , bodega):
   total= 0
   for codigo in prendas:
      precio = bodega [codigo[0]]
      unidades = bodega [codigo[1]]
      print("El total de unidades disponibles es:{total}")

def busqueda_precio (precio_min,precio_max, prendas , bodega):
   re
   

def valida_codigo(codigo):
   
def valida_texto(texto):
   return texto.strip() !=""

def valida_es_unisex(es_unisex):
   return es_unisex.strip().lower() in ('s','n')
   
   

def valida_precio(precio):
   try:
      return int(precio) > 0
   except ValueError:
      return False
   
def valida_unidades(unidades):
   try:
      return int(unidades) > 0
   except ValueError:
      return False
       
      

opcion = int(input("elija una opcion"))
    if opcion == 1:
       print("prueba")