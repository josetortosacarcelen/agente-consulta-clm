from typing import Protocol

class Saludador(Protocol):
    def saludar(self, nombre: str) -> str: ...

class SaludadorEspanol:
    def saludar(self, nombre: str) -> str:
        return f"Hola, {nombre}"

def mostrar(saludador: Saludador) -> None:
    print(saludador.saludar("Ana"))

mostrar(SaludadorEspanol())  # escribe: Hola, Ana
