import requests as consulta

#https://api.exchangeratesapi.io/v1/latest?access_key=a1b027c303d438711edf97fcaf3cfe26&base=EUR&symbols=USD,MXN,BTC

response = consulta.get('http://api.exchangeratesapi.io/v1/latest?access_key=f457c5dbf867ac6c4dddfdfe388b206a&base=EU8&symbols=USD,MXN,BTC')
"""
print("codigo http de respuesta: ",response.status_code)
print("cabecera: ",response.headers['content-type'])
print("enconding: ",response.encoding)
print("respuesta en string",response.text)
print("respuesta en json",response.json())
"""
# ejercicio 1, como capturamos en la consulta los rates
respuesta = response.json()#obtener la respuesta en formato de diccionario
"""
print("rates: ",respuesta['rates'])
print("USD: ",respuesta['rates']['USD'])
print("MXN: ",respuesta['rates']['MXN'])
print("BTC: ",respuesta['rates']['BTC'])
"""
#print(f"rates: {respuesta['rates']},\nUSD: {respuesta['rates']['USD']},\nMXN: {respuesta['rates']['MXN']},\nBTC: {respuesta['rates']['BTC']}" )

# ejercicio 2, capturar errores de peticion http
if response.status_code == 200:
    print(f"rates: {respuesta['rates']},\nUSD: {respuesta['rates']['USD']},\nMXN: {respuesta['rates']['MXN']},\nBTC: {respuesta['rates']['BTC']}" )
elif response.status_code >= 400:
    print("error: codigo:"+ respuesta['error']['code'] +" mensaje:"+ respuesta['error']['message'] )

