class CalculadoraSalario:
    def __init__(self, nome: str, email: str, salario_base: float, cargo: str):
        self.nome = nome
        self.email = email
        self.salario_base = salario_base
        self.cargo = cargo
    
    def salario_liquido(self) -> float | None:
        if self.cargo == "DESENVOLVEDOR":
            if self.salario_base >= 3000:
                return self.salario_base * 0.8
            return self.salario_base * 0.9
        
        if self.cargo == "DBA":
            if self.salario_base >= 2000:
                return self.salario_base * 0.75
            return self.salario_base * 0.85

        if self.cargo == "TESTADOR":
            if self.salario_base >= 2000:
                return self.salario_base * 0.75
            return self.salario_base * 0.85

        if self.cargo == "GERENTE":
            if self.salario_base >= 5000:
                return self.salario_base * 0.7
            return self.salario_base * 0.8
