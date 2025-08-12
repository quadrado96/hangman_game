import random

palavras = (
    "banana", "uva", "manga", "abacaxi", "morango", "cereja", "melancia", "laranja", "kiwi", "ameixa","gato", "cachorro", "elefante", "tigre", "jacare", "girafa", "pinguim", "golfinho", "camelo", "abelha","computador", "celular", "cadeira", "mesa", "janela", "porta", "luminaria", "teclado", "copo", "caneta", "brasil", "portugal", "japao", "canada", "mexico", "egito", "alemanha", "italia", "india", "china","vermelho", "azul", "amarelo", "verde", "roxo", "laranja", "preto", "branco", "cinza", "rosa", "python", "programacao", "xadrez", "internet", "jogo", "musica", "filme", "carro", "patinete", "praia"
)


jogo_da_forca = {
    0: (
        " __________",
        "|      ║  ",
        "|         ",
        "|         ",
        "|         ",
        "|         ",
        "|         ",
        "|         ",
        "|__________"
    ),
    1: (
        " __________",
        "|      ║  ",
        "|      O  ",
        "|         ",
        "|         ",
        "|         ",
        "|         ",
        "|         ",
        "|__________"
    ),
    2: (
        " __________",
        "|      ║  ",
        "|      O  ",
        "|      |  ",
        "|         ",
        "|         ",
        "|         ",
        "|         ",
        "|__________"
    ),
    3: (
        " __________",
        "|      ║  ",
        "|      O  ",
        "|     /|  ",
        "|         ",
        "|         ",
        "|         ",
        "|         ",
        "|__________"
    ),
    4: (
        " __________",
        "|      ║  ",
        "|      O  ",
        "|     /|\\ ",
        "|         ",
        "|         ",
        "|         ",
        "|         ",
        "|__________"
    ),
    5: (
        " __________",
        "|      ║  ",
        "|      O  ",
        "|     /|\\ ",
        "|     /   ",
        "|         ",
        "|         ",
        "|         ",
        "|__________"
    ),
    6: (
        " __________",
        "|      ║  ",
        "|      O  ",
        "|     /|\\ ",
        "|     / \\ ",
        "|         ",
        "|         ",
        "|         ",
        "|__________"
    )
}


def print_forca(qtd_erros):
    
    for i in range(8):
        print(jogo_da_forca.get(qtd_erros)[i]) 
#

def escolher_palavra():
    return random.choice(palavras)
#

def print_dicas(dica):
    return " ".join(dica)
#

def print_palpites_feitos(palpites_feitos):
    return " ".join(palpites_feitos)
         
def main():
    
    palavra_escolhida = escolher_palavra()

    qtd_erros = 0
    
    palpites_feitos = []
    
    dicas = ["_"] * len(palavra_escolhida)
    
    rodando = True
    
    while rodando:
        print_forca(qtd_erros)
        print("***********************************")
        print(print_dicas(dicas))
        print(f"Palpites feitos: {print_palpites_feitos(palpites_feitos)}")
        print("***********************************")
        
        if qtd_erros == 6:
            print(f"VOCÊ PERDEU!!!!!! \nA palavra era: {palavra_escolhida}")
            break
        elif "_" not in dicas:
            print("VOCÊ VENCEU!!!! PARABÉNS!!!!!!!!!!!! :D")
            break
        
        palpite = input("Digite seu palpite: ").lower()
        
        if len(palpite) != 1:
            print("Você deve digitar apenas uma letra por vez.")
            continue
        
        if not palpite.isalpha():
            print("Palpite deve ser uma letra!")
            continue
        
        if palpite in palpites_feitos:
            print("Você ja fez esse palpite!")
            continue
        else:
            palpites_feitos.append(palpite)
        
        if palpite in palavra_escolhida:
            for i in range(len(palavra_escolhida)):
                if palavra_escolhida[i] == palpite:
                    dicas[i] = palpite
        else:
            qtd_erros += 1
              
#

if __name__ == '__main__':
    main()