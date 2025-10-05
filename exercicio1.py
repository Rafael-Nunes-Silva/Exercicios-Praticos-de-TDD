ESCALENO = "Escaleno"
ISOCELES = "Isóceles"
EQUILATERO = "Equilátero"

class Triangulo:
    def __init__(self, ladoA: float, ladoB: float, ladoC: float):
        self.ladoA = ladoA
        self.ladoB = ladoB
        self.ladoC = ladoC
    
    def _is_escaleno(self) -> bool:
        return self.ladoA != self.ladoB and self.ladoA != self.ladoC and self.ladoB != self.ladoC

    def _is_isoceles(self) -> bool:
        return self.ladoA == self.ladoB or self.ladoA == self.ladoC or self.ladoB == self.ladoC

    def _is_equilatero(self) -> bool:
        return self.ladoA == self.ladoB and self.ladoA == self.ladoC and self.ladoB == self.ladoC

    def tipo(self) -> str | None:
        if self._is_escaleno():
            return ESCALENO
        if self._is_equilatero():
            return EQUILATERO
        if self._is_isoceles():
            return ISOCELES
        