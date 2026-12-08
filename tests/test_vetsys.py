import vetsys


class RespostaFalsa:
    def __init__(self, status_code, dados):
        self.status_code = status_code
        self.dados = dados

    def json(self):
        return self.dados


def test_usuario_nao_autorizado(monkeypatch):
    resposta = [{"Mensagem": "Você não tem permissão para acessar essa rota."}]

    def get_falso(*args, **kwargs):
        return RespostaFalsa(403, resposta)

    monkeypatch.setattr(vetsys.cliente, "get", get_falso)

    resultado = vetsys.buscar_animais("kia")

    assert resultado == "Você não está autorizado / Não tem permissão."


def test_buscar_animais_filtra_pelo_nome(monkeypatch):
    animais_inventados = [{"nome": "Kiara"}, {"nome": "Thor"}]

    def get_falso(*args, **kwargs):
        return RespostaFalsa(200, animais_inventados)

    monkeypatch.setattr(vetsys.cliente, "get", get_falso)

    resultado = vetsys.buscar_animais("kia")

    assert resultado == [{"nome": "Kiara"}]


def test_buscar_animais_nao_encontrado(monkeypatch):
    animais_inventados = [{"nome": "Kiara"}, {"nome": "Thor"}]

    def get_falso(*args, **kwargs):
        return RespostaFalsa(200, animais_inventados)

    monkeypatch.setattr(vetsys.cliente, "get", get_falso)

    resultado = vetsys.buscar_animais("Tulio")

    assert resultado == "Nenhum animal encontrado com esse nome."
