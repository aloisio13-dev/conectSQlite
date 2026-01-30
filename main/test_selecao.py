#import pytest
#from seleção import seleciona

#def test_pessoa_aprovada():
#    pessoa = {"nome": "Ana", "idade": 25, "altura": 1.65, "peso": 60}
#    assert seleciona(pessoa) == True

#def test_pessoa_reprovada_idade():
#    pessoa = {"nome": "Daniel", "idade": 45, "altura": 1.75, "peso": 80}
#    assert seleciona(pessoa) == False

#def test_pessoa_reprovada_altura():
#    pessoa = {"nome": "Isabela", "idade": 30, "altura": 1.55, "peso": 50}
#    assert seleciona(pessoa) == False


#def test_limite_idade_minima():
#    pessoa = {"nome": "Lucas", "idade": 18, "altura": 1.80, "peso": 75}
#    assert seleciona(pessoa) == True

#def test_limite_idade_maxima():
#    pessoa = {"nome": "Henrique", "idade": 40, "altura": 1.85, "peso": 88}
#    assert seleciona(pessoa) == True


# Banco de dados: lista de pessoas
import pytest
from selecao import pessoas, seleciona

def test_total_pessoas():
    # Verifica se temos exatamente 15 pessoas no "banco de dados"
    assert len(pessoas) == 15

def test_pessoas_passam_ou_nao():
    # Testa cada pessoa e garante que a função retorna True ou False
    for p in pessoas:
        resultado = seleciona(p)
        assert isinstance(resultado, bool)

def test_exemplos_passam():
    # Casos que devem passar
    ana = {"nome": "Ana", "idade": 25, "altura": 1.65, "peso": 60}
    assert seleciona(ana) == True

    lucas = {"nome": "Lucas", "idade": 18, "altura": 1.80, "peso": 75}
    assert seleciona(lucas) == True

def test_exemplos_nao_passam():
    # Casos que não devem passar
    daniel = {"nome": "Daniel", "idade": 45, "altura": 1.75, "peso": 92}
    assert seleciona(daniel) == False

    isabela = {"nome": "Isabela", "idade": 30, "altura": 1.55, "peso": 50}
    assert seleciona(isabela) == False

    joao = {"nome": "João", "idade": 27, "altura": 1.72, "peso": 95}
    assert seleciona(joao) == False
