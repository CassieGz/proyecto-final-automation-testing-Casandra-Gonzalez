#lector de archivos .csv .json
import csv
import json


def read_users_csv():
    #with cierra aut el archivo al terminar el bloque 
    with open("data/users.csv", newline="") as file:
        reader = csv.DictReader(file)
        #return reader solo muestra info que no se puede interpretar 
        return list(reader)

#creo variable para guardar lo q ejecute el archivo
data = read_users_csv()
print(data)

def read_products_json():
    with open("data/products.json") as file:
       return json.load(file)

data = read_products_json()
print(data)    