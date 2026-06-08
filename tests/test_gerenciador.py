"""Testes automatizados do módulo gerenciador usando unittest."""

from pathlib import Path
import tempfile
import unittest

from biblioteca import gerenciador


class TestGerenciadorBibliotecaDigital(unittest.TestCase):
    """Valida as principais operações do sistema em diretório temporário."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.raiz = Path(self.temp_dir.name)
        self.pasta_documentos = self.raiz / "documentos"
        self.pasta_origem = self.raiz / "origem"
        self.pasta_origem.mkdir(parents=True, exist_ok=True)

        self.arquivo_origem = self.pasta_origem / "livro_teste.txt"
        self.arquivo_origem.write_text("Conteúdo de teste", encoding="utf-8")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_criacao_de_diretorio_de_ano(self):
        pasta = gerenciador.criar_diretorio_ano("2026", self.pasta_documentos)

        self.assertTrue(pasta.exists())
        self.assertTrue(pasta.is_dir())
        self.assertEqual(pasta.name, "2026")

    def test_adicao_de_documento(self):
        destino = gerenciador.adicionar_documento(
            self.arquivo_origem,
            "2024",
            self.pasta_documentos,
        )

        self.assertTrue(destino.exists())
        self.assertEqual(destino.name, "livro_teste.txt")
        self.assertEqual(destino.read_text(encoding="utf-8"), "Conteúdo de teste")

    def test_listagem_de_documentos(self):
        gerenciador.adicionar_documento(self.arquivo_origem, "2024", self.pasta_documentos)

        documentos = gerenciador.listar_documentos(self.pasta_documentos)

        self.assertEqual(len(documentos), 1)
        self.assertEqual(documentos[0]["ano"], "2024")
        self.assertEqual(documentos[0]["nome"], "livro_teste.txt")
        self.assertEqual(documentos[0]["extensao"], ".txt")


    def test_listagem_por_ano(self):
        gerenciador.adicionar_documento(self.arquivo_origem, "2024", self.pasta_documentos)
        gerenciador.criar_diretorio_ano("2025", self.pasta_documentos)

        documentos_por_ano = gerenciador.listar_por_ano(self.pasta_documentos)

        self.assertIn("2024", documentos_por_ano)
        self.assertIn("2025", documentos_por_ano)
        self.assertEqual(documentos_por_ano["2024"], ["livro_teste.txt"])
        self.assertEqual(documentos_por_ano["2025"], [])

    def test_listagem_por_tipo(self):
        gerenciador.adicionar_documento(self.arquivo_origem, "2024", self.pasta_documentos)

        pdf_origem = self.pasta_origem / "artigo.pdf"
        pdf_origem.write_text("Arquivo PDF simulado", encoding="utf-8")
        gerenciador.adicionar_documento(pdf_origem, "2024", self.pasta_documentos)

        documentos_por_tipo = gerenciador.listar_por_tipo(self.pasta_documentos)

        self.assertEqual(documentos_por_tipo["TXT"], ["livro_teste.txt"])
        self.assertEqual(documentos_por_tipo["PDF"], ["artigo.pdf"])

    def test_renomeacao_de_documento(self):
        gerenciador.adicionar_documento(self.arquivo_origem, "2024", self.pasta_documentos)

        novo_caminho = gerenciador.renomear_documento(
            "2024",
            "livro_teste.txt",
            "livro_renomeado.txt",
            self.pasta_documentos,
        )

        self.assertTrue(novo_caminho.exists())
        self.assertFalse((self.pasta_documentos / "2024" / "livro_teste.txt").exists())

    def test_remocao_de_documento(self):
        gerenciador.adicionar_documento(self.arquivo_origem, "2024", self.pasta_documentos)

        resultado = gerenciador.remover_documento(
            "2024",
            "livro_teste.txt",
            self.pasta_documentos,
        )

        self.assertTrue(resultado)
        self.assertFalse((self.pasta_documentos / "2024" / "livro_teste.txt").exists())

    def test_impedimento_de_sobrescrita_ao_adicionar(self):
        gerenciador.adicionar_documento(self.arquivo_origem, "2024", self.pasta_documentos)

        with self.assertRaises(FileExistsError):
            gerenciador.adicionar_documento(self.arquivo_origem, "2024", self.pasta_documentos)

    def test_impedimento_de_sobrescrita_ao_renomear(self):
        gerenciador.adicionar_documento(self.arquivo_origem, "2024", self.pasta_documentos)

        segundo_arquivo = self.pasta_origem / "segundo.txt"
        segundo_arquivo.write_text("Outro conteúdo", encoding="utf-8")
        gerenciador.adicionar_documento(segundo_arquivo, "2024", self.pasta_documentos)

        with self.assertRaises(FileExistsError):
            gerenciador.renomear_documento(
                "2024",
                "livro_teste.txt",
                "segundo.txt",
                self.pasta_documentos,
            )

    def test_remocao_de_diretorio_vazio(self):
        gerenciador.criar_diretorio_ano("2027", self.pasta_documentos)

        resultado = gerenciador.remover_diretorio_ano("2027", self.pasta_documentos)

        self.assertTrue(resultado)
        self.assertFalse((self.pasta_documentos / "2027").exists())

    def test_nao_remove_diretorio_com_arquivos(self):
        gerenciador.adicionar_documento(self.arquivo_origem, "2024", self.pasta_documentos)

        with self.assertRaises(OSError):
            gerenciador.remover_diretorio_ano("2024", self.pasta_documentos)

    def test_leitura_de_arquivo_texto(self):
        gerenciador.adicionar_documento(self.arquivo_origem, "2024", self.pasta_documentos)

        conteudo = gerenciador.abrir_ou_ler_documento(
            "2024",
            "livro_teste.txt",
            self.pasta_documentos,
        )

        self.assertEqual(conteudo, "Conteúdo de teste")

    def test_arquivo_binario_simulado_retorna_mensagem_informativa(self):
        arquivo_pdf = self.pasta_origem / "artigo.pdf"
        arquivo_pdf.write_text("Conteúdo simulado de PDF", encoding="utf-8")
        gerenciador.adicionar_documento(arquivo_pdf, "2024", self.pasta_documentos)

        resultado = gerenciador.abrir_ou_ler_documento(
            "2024",
            "artigo.pdf",
            self.pasta_documentos,
        )

        self.assertIn("existe", resultado)
        self.assertIn("não está disponível", resultado)

    def test_nome_de_arquivo_com_caminho_eh_rejeitado(self):
        gerenciador.adicionar_documento(self.arquivo_origem, "2024", self.pasta_documentos)

        with self.assertRaises(ValueError):
            gerenciador.remover_documento("2024", "../livro_teste.txt", self.pasta_documentos)



if __name__ == "__main__":
    unittest.main()
