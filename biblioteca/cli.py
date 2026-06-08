"""
Interface de linha de comando da Biblioteca Digital.

Este módulo coleta entradas do usuário, chama as funções do gerenciador
e apresenta mensagens de sucesso ou erro no terminal.
"""

from __future__ import annotations

from pathlib import Path

from biblioteca import gerenciador


def _mostrar_lista_documentos(documentos: list[dict]) -> None:
    """Exibe a lista de documentos no terminal."""
    if not documentos:
        print("Nenhum documento encontrado.")
        return

    print("\nDocumentos encontrados:")
    for item in documentos:
        extensao = item["extensao"] or "sem extensão"
        print(f"- Ano: {item['ano']} | Arquivo: {item['nome']} | Extensão: {extensao}")


def _mostrar_agrupamento(titulo: str, dados: dict[str, list[str]]) -> None:
    """Exibe agrupamentos por ano ou por tipo."""
    print(f"\n{titulo}")

    if not dados:
        print("Nenhum documento encontrado.")
        return

    for chave, arquivos in dados.items():
        print(f"{chave}:")
        if arquivos:
            for arquivo in arquivos:
                print(f"  - {arquivo}")
        else:
            print("  (sem arquivos)")


def _ler_campo(mensagem: str) -> str:
    """Lê uma entrada obrigatória do usuário."""
    return input(mensagem).strip()


def exibir_menu() -> None:
    """Mostra as opções disponíveis."""
    print("\n=== Biblioteca Digital ===")
    print("1 - Listar todos os documentos")
    print("2 - Listar documentos por ano")
    print("3 - Listar documentos por tipo")
    print("4 - Adicionar documento")
    print("5 - Renomear documento")
    print("6 - Remover documento")
    print("7 - Criar diretório de ano")
    print("8 - Remover diretório de ano vazio")
    print("9 - Abrir ou ler arquivo")
    print("0 - Sair")


def executar_cli() -> None:
    """Executa o menu principal até o usuário escolher sair."""
    gerenciador.garantir_pasta_base()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        try:
            if opcao == "1":
                documentos = gerenciador.listar_documentos()
                _mostrar_lista_documentos(documentos)

            elif opcao == "2":
                dados = gerenciador.listar_por_ano()
                _mostrar_agrupamento("Documentos por ano:", dados)

            elif opcao == "3":
                dados = gerenciador.listar_por_tipo()
                _mostrar_agrupamento("Documentos por tipo:", dados)

            elif opcao == "4":
                origem = _ler_campo("Caminho de origem do arquivo: ")
                ano = _ler_campo("Ano de publicação: ")
                destino = gerenciador.adicionar_documento(Path(origem), ano)
                print(f"Documento adicionado com sucesso em: {destino}")

            elif opcao == "5":
                ano = _ler_campo("Ano do documento: ")
                nome_atual = _ler_campo("Nome atual do arquivo: ")
                novo_nome = _ler_campo("Novo nome do arquivo: ")
                novo_caminho = gerenciador.renomear_documento(ano, nome_atual, novo_nome)
                print(f"Documento renomeado com sucesso para: {novo_caminho.name}")

            elif opcao == "6":
                ano = _ler_campo("Ano do documento: ")
                nome_arquivo = _ler_campo("Nome do arquivo a remover: ")
                confirmacao = input(
                    f"Confirma a remoção de '{nome_arquivo}'? Digite S para confirmar: "
                ).strip().lower()

                if confirmacao == "s":
                    gerenciador.remover_documento(ano, nome_arquivo)
                    print("Documento removido com sucesso.")
                else:
                    print("Remoção cancelada.")

            elif opcao == "7":
                ano = _ler_campo("Ano do diretório a criar: ")
                pasta = gerenciador.criar_diretorio_ano(ano)
                print(f"Diretório disponível em: {pasta}")

            elif opcao == "8":
                ano = _ler_campo("Ano do diretório vazio a remover: ")
                gerenciador.remover_diretorio_ano(ano)
                print("Diretório removido com sucesso.")

            elif opcao == "9":
                ano = _ler_campo("Ano do documento: ")
                nome_arquivo = _ler_campo("Nome do arquivo: ")
                conteudo = gerenciador.abrir_ou_ler_documento(ano, nome_arquivo)
                print("\n--- Resultado ---")
                print(conteudo)

            elif opcao == "0":
                print("Encerrando o sistema. Até logo!")
                break

            else:
                print("Opção inválida. Escolha uma opção do menu.")

        except (ValueError, FileNotFoundError, FileExistsError, OSError) as erro:
            print(f"Erro: {erro}")
