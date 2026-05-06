'''Inverter String:
Crie uma função que receba uma frase e retorne a frase invertida
(ex: "python" -> "nohtyp")'''

def inverter_string(frase):
    frase_invertida = frase[::-1]
    return frase_invertida  

inverte_fras = inverter_string('python')

print(inverte_fras)