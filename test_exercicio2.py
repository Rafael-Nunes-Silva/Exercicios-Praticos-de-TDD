from exercicio2 import Email, Person, PersonDAO

def test_valid_person():
    person = Person(id=1, name="Rafael Silva", age=30)
    person.emails = [Email(1, "rafael@example.com")]
    errors = PersonDAO.isValidToInclude(person)
    assert errors == []

def test_invalid_name():
    # Nome com números
    person1 = Person(id=2, name="Rafael1 Silva", age=30)
    person1.emails = [Email(1, "rafael@example.com")]
    errors1 = PersonDAO.isValidToInclude(person1)
    assert "Nome deve ter ao menos 2 partes compostas por letras" in errors1

    # Nome com apenas uma palavra
    person2 = Person(id=3, name="Rafael", age=30)
    person2.emails = [Email(1, "rafael@example.com")]
    errors2 = PersonDAO.isValidToInclude(person2)
    assert "Nome deve ter ao menos 2 partes compostas por letras" in errors2

def test_invalid_age():
    person1 = Person(id=4, name="Rafael Silva", age=0)
    person1.emails = [Email(1, "rafael@example.com")]
    errors1 = PersonDAO.isValidToInclude(person1)
    assert "Idade deve estar entre 1 e 200" in errors1

    person2 = Person(id=5, name="Rafael Silva", age=201)
    person2.emails = [Email(1, "rafael@example.com")]
    errors2 = PersonDAO.isValidToInclude(person2)
    assert "Idade deve estar entre 1 e 200" in errors2

def test_no_emails():
    person = Person(id=6, name="Rafael Silva", age=30)
    person.emails = []
    errors = PersonDAO.isValidToInclude(person)
    assert "Pessoa deve ter ao menos um email associado" in errors

def test_invalid_email_format():
    person = Person(id=7, name="Rafael Silva", age=30)
    person.emails = [Email(1, "rafaelexample.com"), Email(2, "@example.com")]
    errors = PersonDAO.isValidToInclude(person)
    assert "Email inválido: rafaelexample.com" in errors
    assert "Email inválido: @example.com" in errors
