def calcular_volume_agua(tempo_minutos, intensidade_mm_h):
    volume = tempo_minutos * intensidade_mm_h
    return volume

def main():
    tempo = 30
    intensidade = 20
    resultado = calcular_volume_agua(tempo, intensidade)
    print(f"O volume de água é: {resultado} litros")

if __name__ == "__main__":
    main()