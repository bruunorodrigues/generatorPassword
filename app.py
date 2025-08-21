import random

def lower_rand_word():
    lower = 'abcdefghijklmnopqrstuvwxyz'
    return lower[random_numb()]
         
def upper_rand_word():
    upper = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    return upper[random_numb()]

def special_char():
    special = '!@#$%!&*.'
    return special[random_numb()]
    
def random_numb():
    return random.randint(0, 9)
    
def executa():
    array = [lower_rand_word, upper_rand_word, special_char, random_numb]
    maximun = 12
    resultado = ''
    for i in range(maximun):
        i = array[random.randint(0, len(array)-1)]
        resultado += str(i())
    return resultado
    
print(executa())