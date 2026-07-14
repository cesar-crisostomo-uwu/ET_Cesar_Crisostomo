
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


#validacion de opcion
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
       
#opcion 1
def unidades_categoria(categoria, prendas , bodega):
   total= 0
   for codigo in prendas:
      precio = bodega [codigo[0]]
      unidades = bodega [codigo[1]]
      print("El total de unidades disponibles es:{total}")

#opcion 2

def busqueda_precio (precio_min,precio_max, prendas, bodega):
   resutados = []
   for codigo in bodega:
      precio = bodega[codigo][0]
      unidades = bodega[cpdigo][1]
      if precio_min <= precio <= precio_max and unidades !=0:
         resutados.append(f"{nombre}---{codigo}")

         resutados.sort()
         if resutados:
            print(f"las prendas encontradas son: {resultados}")
         else:
            print("No hay prendas en este rango de precios")
    
#opcion 3
def buscar_codigo(codigo, diccionario):
   for clave in diccionario:
      if clave.lower() == codigo.lower():
         return True
   return False

def valida_codigo(codigo, prendas, bodega):
   if codigo.strip() == "":
      return False
   if buscar_codigo (codigo, prendas) or busqueda_precio(codigo,bodega):
      return False
   else:
      return True

def agregar_prenda(codigo, nombre, vategoria, color, material, es_unisex, precio, unidades,bodega ):

   if buscar_codigo(codigo, prendas):
      return False
   
   unisex_ = es_unisex.strip().lower() == "s"
   prendas[codigo] = [nombre, categoria, talla , color , material, unisex_]
   bodega[codigo] = [int(precio),int(unidades)]
   return True

def valida_nombre(nombre):
   return nombre.strip() !=""

def valida_categoria(categoria):
   return categoria.strip() !=""

def valida_talla(talla):
   return talla.strip() !=""

def valida_color(color):
   return color.strip() !=""

def valida_material(material):
   return material.strip() !=""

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
       
def eliminar_prendas(codigo, prendas, bodega):
   if buscar_codigo(codigo,prendas):
      for clave in list(prendas):
         if clave.lower() == codigo.lower():
            del prendas[clave]
            del bodega[clave]
            return True
         return False
      
while True:
   opcion = int(input("ingrese una opcion"))
   leer_opcion()

   if opcion == 1:
      categoria = input("ingrese la categoria a consultar")
      unidades_categoria(categoria,prendas,bodega)
   
   elif opcion == 2:
         try:
            precio_min = int(input("ingrese el precio minimo"))
            precio_max = int(input("ingrese el precio maximo"))
            if precio_min < 0 or precio_max < 0 or precio_min > precio_max:
               print("debe ingresar valores validos")
               continue
            break
         except ValueError:
            print("debe ingresar numeros enteros")
      
   elif opcion == 3:
      try:
         codigo = input ("ingrese el codigo dela prenda")
         valida_codigo()
         nuevo_precio = int(input("ingrese el nuevo precio"))
         print("precio actualizado")
         break
      except ValueError:
         print("debe ingresar un numero entero")

      if nuevo_precio(codigo, nuevo_precio, bodega):
         print("precio actualizado")
      else:
         print("el codigo no existe")   
   elif opcion == 4:
      codigo = input("ingrese el codigo dela prenda")
      nombre = input("ingrese el nombre de la prenda")
      categoria = input("ingrese el nombre de la categoria")
      talla = input("ingrese la talla de la prenda")
      color = input("ingrese el color de la prenda")
      materia = input ("ingresa el materia de la prenda")
      es_unisex = input("ingresa el sexo de la prenda")
      precio = input("ingrese el precio de la prenda")
      unidades = print("ingrese el numero de unidades")

   elif opcion == 5:

      codigo = input ("ingrese el codigo dela prenda que quiere eliminar")
      if eliminar_prendas(codigo, prendas, bodega):
         print("prenda eliminada")
      else:
         print("el codigo no existe")

   elif opcion == 6:
      print("Programa finalizado.")
      break



      
            


   

      
