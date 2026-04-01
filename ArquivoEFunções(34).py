import os

valor: int = 0
dir: str = ''
arq: str = ''
arq: str = ''

def mult(vlr, tab):
    res: int = 0
    res = vlr * tab
    return res

def grava(c, rslt):
    global dir 
    global arq
    dir = '/tmp/exercicios/'
    arq = 'ex34.txt'
    os.makedirs(dir, exist_ok = True)
    os.chmod(dir, 0o744)
    file: str = ''
    tipo: str = ''
    enc: str = ''
    linha: str = ''
    linha = str(rslt) + '\n'
    if (os.path.exists(dir) and os.path.isdir(dir)):
        tipo = 'w'
        file = dir + arq
        enc = 'utf-8'
        if (os.path.exists(file)):
            if c > 0:
                tipo = 'a'
        arq = linha
        with open (file, tipo, encoding=enc) as file:
            file.write(arq)



def main():
    
    global valor
    valor = int(input("Digite um valor entre 1 e 10:"))
    contador: int = 1
    result: int = 0
    while contador <= 10:
        mult(valor, contador)
        result = mult(valor, contador)
        print (result)
        grava(contador, result)
        contador+=1
    

        

if (__name__ == '__main__'):
    main()