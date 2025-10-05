import pytest

from exercicio3 import CalculadoraSalario

@pytest.mark.parametrize(
    "cargo, salario_base, expected",
    [
        # Desenvolvedor
        ("DESENVOLVEDOR", 3000.00, 2400.00),
        ("DESENVOLVEDOR", 2999.99, round(2999.99 * 0.90, 2)),
        ("desenvolvedor", 3500.50, round(3500.50 * 0.80, 2)),  # case-insensitive

        # DBA
        ("DBA", 2000.00, 1500.00),
        ("DBA", 1999.99, round(1999.99 * 0.85, 2)),
        ("dba", 2500.00, round(2500.00 * 0.75, 2)),

        # Testador
        ("TESTADOR", 2000.00, 1500.00),
        ("TESTADOR", 1200.00, round(1200.00 * 0.85, 2)),

        # Gerente
        ("GERENTE", 5000.00, 3500.00),
        ("GERENTE", 4999.99, round(4999.99 * 0.80, 2)),
    ]
)
def test_salario_liquido_parametrizado(cargo, salario_base, expected):
    calc = CalculadoraSalario(nome="Fulano", email="a@b.com", salario_base=salario_base, cargo=cargo)
    assert calc.salario_liquido() == expected

def test_cargo_invalido_levanta_erro():
    calc = CalculadoraSalario(nome="Fulano", email="a@b.com", salario_base=1000, cargo="ESTAGIARIO")
    with pytest.raises(ValueError) as exc:
        calc.salario_liquido()
    assert "Cargo inválido" in str(exc.value) or "ESTAGIARIO" in str(exc.value)

def test_salario_negativo_levanta_erro():
    calc = CalculadoraSalario(nome="Fulano", email="a@b.com", salario_base=-100, cargo="DBA")
    with pytest.raises(ValueError):
        calc.salario_liquido()

def test_cargo_vazio_levanta_erro():
    calc = CalculadoraSalario(nome="Fulano", email="a@b.com", salario_base=1000, cargo=" ")
    with pytest.raises(ValueError):
        calc.salario_liquido()