from modelo.cachorro import Cachorro

def main():
    cachorro1 = Cachorro("Bidu","schnauzer")
    cachorro2 = Cachorro("Rex", "Pastor-alemão")
    pitbull_marrom = Cachorro('Pantera','Pitbull - Red Nose')  
    
    Cachorro.listar_cachorros()
if __name__== ' __main__':
    main()