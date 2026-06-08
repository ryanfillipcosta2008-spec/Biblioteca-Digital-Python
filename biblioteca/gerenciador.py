"""
Módulo gerenciador da Biblioteca Digital.

Este arquivo concentra as funções responsáveis por manipular documentos
digitais no sistema: listar, adicionar, renomear, remover, criar diretórios
por ano e ler arquivos de texto.

O sistema usa apenas bibliotecas padrão do Python.
"""

from __future__ import annotations

from pathlib import Path
from shutil import copy2
from typing import Dict, List, Union


EXTENSOES_TEXTO = {".txt", ".md", ".csv", ".json", ".log"}


def validar_ano(ano: Union[str, int]) -> str:
    """
    Valida e normaliza o ano informado.

    Args:
        ano: Ano informado pelo usuário.

    Returns:
        Ano como string com quatro dígitos.

    Raises:
        ValueError: Se o ano não for numérico ou não tiver quatro dígitos.
    """
    ano_texto = str(ano).strip()

    if not ano_texto.isdigit() or len(ano_texto) != 4:
        raise ValueError("O ano deve conter exatamente 4 dígitos numéricos.")

    return ano_texto


def validar_nome_arquivo(nome_arquivo: str) -> str:
    """
    Valida o nome do arquivo informado pelo usuário.

    A função impede nomes vazios e caminhos com diretórios. Assim, operações
    de renomeação, leitura e remoção ficam restritas ao arquivo indicado dentro
    da pasta do ano.

    Args:
        nome_arquivo: Nome do arquivo, sem caminho de pasta.

    Returns:
        Nome do arquivo normalizado.

    Raises:
        ValueError: Se o nome estiver vazio ou contiver caminho de pasta.
    """
    nome = nome_arquivo.strip()

    if not nome:
        raise ValueError("O nome do arquivo não pode ficar vazio.")

    if Path(nome).name != nome:
        raise ValueError("Informe apenas o nome do arquivo, sem caminho de pasta.")

    return nome


def garantir_pasta_base(pasta_base: Union[str, Path] = "documentos") -> Path:
    """
    Garante que a pasta base de documentos exista.

    Args:
        pasta_base: Caminho da pasta principal de documentos.

    Returns:
        Path da pasta base.
    """
    base = Path(pasta_base)
    base.mkdir(parents=True, exist_ok=True)
    return base


def listar_documentos(pasta_base: Union[str, Path] = "documentos") -> List[dict]:
    """
    Lista todos os documentos encontrados na pasta base.

    A função percorre as subpastas de ano dentro de documentos/ e retorna
    informações sobre cada arquivo encontrado.

    Args:
        pasta_base: Caminho da pasta principal de documentos.

    Returns:
        Lista de dicionários com ano, nome, extensão e caminho.
    """
    base = garantir_pasta_base(pasta_base)
    documentos = []

    for caminho in sorted(base.rglob("*")):
        if caminho.is_file():
            try:
                ano = caminho.parent.relative_to(base).parts[0]
            except IndexError:
                ano = caminho.parent.name

            documentos.append(
                {
                    "ano": ano,
                    "nome": caminho.name,
                    "extensao": caminho.suffix.lower(),
                    "caminho": caminho,
                }
            )

    return documentos


def listar_por_ano(pasta_base: Union[str, Path] = "documentos") -> Dict[str, List[str]]:
    """
    Agrupa documentos por ano, considerando as pastas dentro de documentos/.

    Args:
        pasta_base: Caminho da pasta principal de documentos.

    Returns:
        Dicionário no formato {ano: [nomes_de_arquivos]}.
    """
    base = garantir_pasta_base(pasta_base)
    resultado: Dict[str, List[str]] = {}

    for pasta_ano in sorted(base.iterdir()):
        if pasta_ano.is_dir():
            arquivos = sorted(arquivo.name for arquivo in pasta_ano.iterdir() if arquivo.is_file())
            resultado[pasta_ano.name] = arquivos

    return resultado


def listar_por_tipo(pasta_base: Union[str, Path] = "documentos") -> Dict[str, List[str]]:
    """
    Agrupa documentos por extensão de arquivo.

    Args:
        pasta_base: Caminho da pasta principal de documentos.

    Returns:
        Dicionário no formato {EXTENSAO: [nomes_de_arquivos]}.
    """
    documentos = listar_documentos(pasta_base)
    resultado: Dict[str, List[str]] = {}

    for documento in documentos:
        extensao = documento["extensao"].replace(".", "").upper() or "SEM_EXTENSAO"
        resultado.setdefault(extensao, []).append(documento["nome"])

    for extensao in resultado:
        resultado[extensao].sort()

    return dict(sorted(resultado.items()))


def adicionar_documento(
    caminho_origem: Union[str, Path],
    ano: Union[str, int],
    pasta_base: Union[str, Path] = "documentos",
) -> Path:
    """
    Copia um documento para a pasta documentos/ANO/.

    Args:
        caminho_origem: Caminho do arquivo de origem.
        ano: Ano de publicação.
        pasta_base: Caminho da pasta principal de documentos.

    Returns:
        Caminho do arquivo copiado.

    Raises:
        FileNotFoundError: Se o arquivo de origem não existir.
        FileExistsError: Se já existir arquivo com o mesmo nome no destino.
        ValueError: Se a origem não for um arquivo ou se o ano for inválido.
    """
    ano_validado = validar_ano(ano)
    origem = Path(caminho_origem)

    if not origem.exists():
        raise FileNotFoundError(f"Arquivo de origem não encontrado: {origem}")

    if not origem.is_file():
        raise ValueError("O caminho de origem deve apontar para um arquivo.")

    base = garantir_pasta_base(pasta_base)
    destino_dir = base / ano_validado
    destino_dir.mkdir(parents=True, exist_ok=True)

    destino = destino_dir / origem.name
    if destino.exists():
        raise FileExistsError(f"Já existe um arquivo com este nome no destino: {destino.name}")

    copy2(origem, destino)
    return destino


def renomear_documento(
    ano: Union[str, int],
    nome_atual: str,
    novo_nome: str,
    pasta_base: Union[str, Path] = "documentos",
) -> Path:
    """
    Renomeia um documento dentro da pasta do ano informado.

    Args:
        ano: Ano da pasta onde está o documento.
        nome_atual: Nome atual do arquivo.
        novo_nome: Novo nome do arquivo.
        pasta_base: Caminho da pasta principal de documentos.

    Returns:
        Caminho do arquivo renomeado.

    Raises:
        FileNotFoundError: Se o arquivo atual não existir.
        FileExistsError: Se o novo nome já existir.
        ValueError: Se algum nome for inválido ou se o ano for inválido.
    """
    ano_validado = validar_ano(ano)
    nome_atual = validar_nome_arquivo(nome_atual)
    novo_nome = validar_nome_arquivo(novo_nome)

    base = garantir_pasta_base(pasta_base)
    arquivo_atual = base / ano_validado / nome_atual
    arquivo_novo = base / ano_validado / novo_nome

    if not arquivo_atual.exists() or not arquivo_atual.is_file():
        raise FileNotFoundError(f"Arquivo não encontrado: {nome_atual}")

    if arquivo_novo.exists():
        raise FileExistsError(f"Já existe um arquivo com o nome informado: {novo_nome}")

    arquivo_atual.rename(arquivo_novo)
    return arquivo_novo


def remover_documento(
    ano: Union[str, int],
    nome_arquivo: str,
    pasta_base: Union[str, Path] = "documentos",
) -> bool:
    """
    Remove um documento específico.

    A confirmação é feita na interface de linha de comando. Esta função remove
    apenas o arquivo indicado pelo ano e nome.

    Args:
        ano: Ano da pasta onde está o documento.
        nome_arquivo: Nome do arquivo a remover.
        pasta_base: Caminho da pasta principal de documentos.

    Returns:
        True quando a remoção é concluída.

    Raises:
        FileNotFoundError: Se o arquivo não existir.
        ValueError: Se o nome do arquivo for inválido.
    """
    ano_validado = validar_ano(ano)
    nome_arquivo = validar_nome_arquivo(nome_arquivo)

    base = garantir_pasta_base(pasta_base)
    arquivo = base / ano_validado / nome_arquivo

    if not arquivo.exists() or not arquivo.is_file():
        raise FileNotFoundError(f"Arquivo não encontrado: {nome_arquivo}")

    arquivo.unlink()
    return True


def criar_diretorio_ano(
    ano: Union[str, int],
    pasta_base: Union[str, Path] = "documentos",
) -> Path:
    """
    Cria manualmente uma pasta de ano dentro da pasta base.

    Args:
        ano: Ano da pasta a criar.
        pasta_base: Caminho da pasta principal de documentos.

    Returns:
        Caminho da pasta criada ou já existente.
    """
    ano_validado = validar_ano(ano)
    base = garantir_pasta_base(pasta_base)
    pasta_ano = base / ano_validado
    pasta_ano.mkdir(parents=True, exist_ok=True)
    return pasta_ano


def remover_diretorio_ano(
    ano: Union[str, int],
    pasta_base: Union[str, Path] = "documentos",
) -> bool:
    """
    Remove uma pasta de ano somente se ela estiver vazia.

    Args:
        ano: Ano da pasta a remover.
        pasta_base: Caminho da pasta principal de documentos.

    Returns:
        True quando a pasta é removida.

    Raises:
        FileNotFoundError: Se a pasta não existir.
        OSError: Se a pasta não estiver vazia.
    """
    ano_validado = validar_ano(ano)
    base = garantir_pasta_base(pasta_base)
    pasta_ano = base / ano_validado

    if not pasta_ano.exists() or not pasta_ano.is_dir():
        raise FileNotFoundError(f"Diretório de ano não encontrado: {ano_validado}")

    if any(pasta_ano.iterdir()):
        raise OSError("O diretório não está vazio. Remova os arquivos antes de apagar a pasta.")

    pasta_ano.rmdir()
    return True


def abrir_ou_ler_documento(
    ano: Union[str, int],
    nome_arquivo: str,
    pasta_base: Union[str, Path] = "documentos",
) -> str:
    """
    Lê arquivos de texto ou informa a existência de arquivos binários.

    Args:
        ano: Ano da pasta onde está o documento.
        nome_arquivo: Nome do documento.
        pasta_base: Caminho da pasta principal de documentos.

    Returns:
        Conteúdo textual do arquivo ou mensagem informativa para formatos binários.

    Raises:
        FileNotFoundError: Se o arquivo não existir.
        ValueError: Se o nome do arquivo for inválido.
    """
    ano_validado = validar_ano(ano)
    nome_arquivo = validar_nome_arquivo(nome_arquivo)

    base = garantir_pasta_base(pasta_base)
    arquivo = base / ano_validado / nome_arquivo

    if not arquivo.exists() or not arquivo.is_file():
        raise FileNotFoundError(f"Arquivo não encontrado: {nome_arquivo}")

    extensao = arquivo.suffix.lower()
    if extensao in EXTENSOES_TEXTO:
        return arquivo.read_text(encoding="utf-8")

    return (
        f"O arquivo '{arquivo.name}' existe, mas a leitura textual para a extensão "
        f"'{extensao or 'sem extensão'}' não está disponível nesta versão simples."
    )
