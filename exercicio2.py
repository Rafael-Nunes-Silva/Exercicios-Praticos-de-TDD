import re

class Email:
    def __init__(self, id: int, name: str):
        self.id = id
        self.name = name

class Person:
    def __init__(self, id: int, name: str, age: int):
        self.id = id
        self.name = name
        self.age = age

class PersonDAO:
    @staticmethod
    def save(person: Person):pass

    @staticmethod
    def isValidToInclude(person: Person) -> list[str]:
        errors = []

        if not person.name or len(person.name.split()) < 2 or not all(part.isalpha() for part in person.name.split()):
            errors.append("Nome deve ter ao menos 2 partes compostas por letras")

        if person.age < 1 or person.age > 200:
            errors.append("Idade deve estar entre 1 e 200")

        if not hasattr(person, "emails") or len(person.emails) == 0:
            errors.append("Pessoa deve ter ao menos um email associado")
        else:
            # Regex simples para "parte@parte.parte"
            email_regex = re.compile(r'^[^@]+@[^@]+\.[^@]+$')
            for email in person.emails:
                if not email_regex.match(email.name):
                    errors.append(f"Email inválido: {email.name}")

        return errors
