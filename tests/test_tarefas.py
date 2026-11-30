from radar import tarefas
from radar.modelos import Vaga


def test_coletar_fonte_salva_o_que_coletou(monkeypatch):
    vaga = Vaga(
        fonte="teste", id_externo="1", titulo="Dev", empresa="X",
        url="https://x", descricao="d",
    )
    monkeypatch.setitem(tarefas.COLETORES, "teste", lambda: [vaga])
    salvas = []
    monkeypatch.setattr(
        tarefas.banco, "salvar_vagas", lambda vagas: salvas.extend(vagas) or len(vagas)
    )

    assert tarefas.coletar_fonte("teste") == 1
    assert salvas == [vaga]