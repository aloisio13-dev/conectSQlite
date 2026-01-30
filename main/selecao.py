# Banco de dados com 15 pessoas
pessoas = [
    {"nome": "Ana", "idade": 25, "altura": 1.65, "peso": 60},
    {"nome": "Bruno", "idade": 32, "altura": 1.80, "peso": 85},
    {"nome": "Carla", "idade": 19, "altura": 1.70, "peso": 55},
    {"nome": "Daniel", "idade": 45, "altura": 1.75, "peso": 92},
    {"nome": "Eduarda", "idade": 28, "altura": 1.60, "peso": 70},
    {"nome": "Felipe", "idade": 22, "altura": 1.78, "peso": 68},
    {"nome": "Gabriela", "idade": 35, "altura": 1.62, "peso": 72},
    {"nome": "Henrique", "idade": 40, "altura": 1.85, "peso": 88},
    {"nome": "Isabela", "idade": 30, "altura": 1.55, "peso": 50},
    {"nome": "João", "idade": 27, "altura": 1.72, "peso": 95},
    {"nome": "Karina", "idade": 21, "altura": 1.68, "peso": 58},
    {"nome": "Lucas", "idade": 18, "altura": 1.80, "peso": 75},
    {"nome": "Mariana", "idade": 33, "altura": 1.64, "peso": 65},
    {"nome": "Nicolas", "idade": 29, "altura": 1.90, "peso": 85},
    {"nome": "Olivia", "idade": 24, "altura": 1.58, "peso": 62},
]

# Critérios de seleção
def seleciona(pessoa):
    return (
        18 <= pessoa["idade"] <= 40 and
        pessoa["altura"] >= 1.60 and
        pessoa["peso"] <= 90
    )

