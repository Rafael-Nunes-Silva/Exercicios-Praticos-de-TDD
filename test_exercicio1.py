import pytest
from exercicio1 import Triangulo, ESCALENO, EQUILATERO, ISOCELES

# -------------------------
# Casos válidos
# -------------------------

def test_triangulo_escaleno_valido():
    t = Triangulo(3.0, 4.0, 5.0)
    assert t.tipo() == ESCALENO

@pytest.mark.parametrize(
    "a,b,c",
    [
        (5.0, 5.0, 3.0),
        (5.0, 3.0, 5.0),
        (3.0, 5.0, 5.0),
    ],
)
def test_triangulo_isoceles_valido_permutacoes(a, b, c):
    # CTs: Pelo menos 3 CTs para isósceles contendo permutações dos mesmos valores
    t = Triangulo(a, b, c)
    assert t.tipo() == ISOCELES

def test_triangulo_equilatero_valido():
    # CT: Triângulo equilátero válido
    t = Triangulo(4.0, 4.0, 4.0)
    assert t.tipo() == EQUILATERO

# -------------------------
# Casos inválidos (espera-se ValueError)
# -------------------------

def test_valor_zero_deve_ser_invalido():
    # CT: Um valor zero
    with pytest.raises(ValueError):
        Triangulo(0.0, 4.0, 5.0).tipo()

def test_valor_negativo_deve_ser_invalido():
    # CT: Um valor negativo
    with pytest.raises(ValueError):
        Triangulo(-1.0, 2.0, 2.0).tipo()

# Soma de 2 lados = terceiro (degenerado) -> inválido
@pytest.mark.parametrize(
    "a,b,c",
    [
        (2.0, 3.0, 5.0),
        (3.0, 2.0, 5.0),
        (5.0, 2.0, 3.0),
    ],
)
def test_soma_dois_lados_igual_terceiro_deve_ser_invalido(a, b, c):
    # CTs: para cada permutação dos valores onde a soma de dois = terceiro
    with pytest.raises(ValueError):
        Triangulo(a, b, c).tipo()

# Soma de 2 lados < terceiro -> inválido (triângulo impossível)
@pytest.mark.parametrize(
    "a,b,c",
    [
        (1.0, 2.0, 4.0),
        (2.0, 1.0, 4.0),
        (4.0, 1.0, 2.0),
    ],
)
def test_soma_dois_lados_menor_que_terceiro_deve_ser_invalido(a, b, c):
    # CTs: para cada permutação onde soma de dois < terceiro
    with pytest.raises(ValueError):
        Triangulo(a, b, c).tipo()

def test_tres_zeros_deve_ser_invalido():
    # CT: os três valores iguais a zero
    with pytest.raises(ValueError):
        Triangulo(0.0, 0.0, 0.0).tipo()
