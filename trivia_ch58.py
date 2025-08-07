#Importamos
import requests

#Definimos la función
def trivia_fetch(number):
    url = "http://numberapi.com/" + number + "?json"
    print (f"La url consultada es: {url}")
    trivia_fetch = requests.get(url)

    if trivia_fetch.status_code == 200:
        print(f"Válido codigo {trivia_fetch.status_code}")
        trivia = trivia_fetch.json()
        #Aquí convertimos la trivia a formato json
    
    else:
        print (f"Error {trivia_fetch.status_code}")
    
    return trivia

number = input("Ingrese un número: ")
responde = trivia_fetch(number)
print (responde)
print (type(responde))
     
