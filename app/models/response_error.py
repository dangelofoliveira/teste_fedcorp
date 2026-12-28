class response_error:
    def __init__(self, mensagem_erro: str = None, dados: dict = None, codigo_erro: int = 500, detail: str = None):
        if mensagem_erro:
            self.mensagem_erro = mensagem_erro
        if dados:
            self.dados = dados
        self.codigo_erro = codigo_erro
        self.detail = detail

    def retorna_dicionario(self):
        return {
            "mensagem_erro": self.mensagem_erro,
            "dados": self.dados,
            "codigo_erro": self.codigo_erro,
            "detail": self.detail
        }
