import os

nome: str = ''
nota1: float = 0.0
nota2: float = 0.0
nota3: float = 0.0
nota4: float = 0.0
valor_media: float = 0.0
dir: str = ''
arq: str = ''

def med(n1,n2,n3,n4):
    media: float = 0
    media = (n1+n2+n3+n4)/4
    return media 
    
    
def escreveArq(caminho, arquivo, linha_arq):
    file: str = ''
    tipo: str = ''
    enc: str = ''
    os.makedirs(dir, exist_ok = True)
    os.chmod(dir, 0o744)
    if (os.path.exists(caminho) and os.path.isdir(caminho)):
        tipo = 'w'
        file = caminho + arquivo
        enc = 'utf-8'
        if (os.path.exists(file)):
            tipo = 'a'
        with open (file, tipo, encoding=enc) as file:
            file.write(linha_arq)








def cadastro(nm, nt1, nt2, nt3, nt4, vlr_med):
    linha: str = ''
    global arq
    global dir 
    dir = '/tmp/exercicios/'
    arq = 'ex21.txt'
    linha = nm + ';' + str(nt1) + ';' + str(nt2) + ';' + str(nt3) + ';' + str(nt4) + ';' + str(vlr_med) + '\n'
    escreveArq(dir, arq, linha)









def entrada():
    global nome 
    global nota1, nota2, nota3, nota4, valor_media
    nome = input("Digite o seu nome:")
    nota1 = float(input("Digite o valor da primeira nota:"))
    nota2 = float(input("Digite o valor da segunda nota:"))
    nota3 = float(input("Digite o valor da terceira nota:"))
    nota4 = float(input("Digite o valor da quarta nota:"))
    valor_media = (med(nota1, nota2, nota3, nota4))
    print('A média é igual a:',valor_media)
    cadastro(nome, nota1, nota2, nota3, nota4, valor_media)



def main():
    contador: int = 0
    while contador < 5:
        entrada()
        contador +=1




if (__name__ == '__main__'):
    main()