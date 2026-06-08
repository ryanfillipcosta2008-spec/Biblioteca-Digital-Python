# biblioteca-digital-python

Sistema simples de gerenciamento de documentos digitais desenvolvido em Python para a disciplina **Programação para Ciência de Dados**, atividade **Hora da Prática 2**.

## Descrição do problema

Uma biblioteca universitária possui documentos digitais em formatos como PDF, ePUB, TXT, DOCX e outros. A organização manual desses arquivos dificulta a localização, a separação por ano de publicação e o controle de operações básicas, como adicionar, renomear e remover documentos.

Este projeto propõe uma solução simples por terminal para organizar documentos digitais em pastas por ano, listar documentos por ano ou por tipo e manipular arquivos de forma controlada.

## Objetivo

Desenvolver um Sistema de Gerenciamento de Biblioteca Digital em Python, sem banco de dados e sem interface gráfica, usando manipulação de arquivos e diretórios com bibliotecas padrão da linguagem.

## Funcionalidades

- Listar todos os documentos da pasta `documentos/`.
- Listar documentos agrupados por ano.
- Listar documentos agrupados por tipo de arquivo.
- Adicionar documento a partir de um caminho de origem.
- Criar automaticamente a pasta do ano ao adicionar documento.
- Impedir sobrescrita ao adicionar documento com nome já existente.
- Renomear documento dentro de uma pasta de ano.
- Impedir sobrescrita ao renomear documento.
- Remover documento mediante confirmação na interface de linha de comando.
- Criar diretório de ano manualmente.
- Remover diretório de ano somente quando estiver vazio.
- Abrir ou ler arquivo:
  - arquivos `.txt`, `.md`, `.csv`, `.json` e `.log` são exibidos no terminal;
  - arquivos como `.pdf`, `.epub` e `.docx` são reconhecidos, mas a leitura textual não está disponível nesta versão simples.
- Testes automatizados com `unittest`.

## Estrutura de pastas

```text
biblioteca-digital-python/
│
├── biblioteca/
│   ├── __init__.py
│   ├── gerenciador.py
│   └── cli.py
│
├── documentos/
│   ├── 2023/
│   ├── 2024/
│   └── 2025/
│
├── exemplos/
│   ├── artigo_python_2023.pdf
│   ├── livro_dados_2024.txt
│   └── tese_ia_2025.epub
│
├── tests/
│   └── test_gerenciador.py
│
├── docs/
│   ├── RELATORIO_TESTES.md
│   ├── FEEDBACK.md
│   └── TERMO_ACEITE.md
│
├── README.md
├── CONTRIBUTING.md
├── requirements.txt
├── .gitignore
└── main.py
```

## Requisitos

- Python 3.10 ou superior recomendado.
- Não há dependências externas.
- Funciona em Windows, Linux e macOS.

## Como executar

Na pasta raiz do projeto, execute:

```bash
python main.py
```

Em alguns sistemas, pode ser necessário usar:

```bash
python3 main.py
```

## Menu do sistema

```text
1 - Listar todos os documentos
2 - Listar documentos por ano
3 - Listar documentos por tipo
4 - Adicionar documento
5 - Renomear documento
6 - Remover documento
7 - Criar diretório de ano
8 - Remover diretório de ano vazio
9 - Abrir ou ler arquivo
0 - Sair
```

## Exemplos de uso

### Adicionar documento

1. Escolha a opção `4`.
2. Informe o caminho de origem, por exemplo:

```text
exemplos/livro_dados_2024.txt
```

3. Informe o ano:

```text
2024
```

O arquivo será copiado para:

```text
documentos/2024/livro_dados_2024.txt
```

### Listar documentos por ano

Escolha a opção `2`. O sistema exibirá as pastas de ano e os arquivos encontrados.

### Listar documentos por tipo

Escolha a opção `3`. O sistema agrupará os documentos por extensão, como `TXT`, `PDF` e `EPUB`.

### Renomear documento

Escolha a opção `5` e informe:

```text
Ano do documento: 2024
Nome atual do arquivo: livro_dados_2024.txt
Novo nome do arquivo: livro_dados_renomeado_2024.txt
```

### Remover documento

Escolha a opção `6`, informe ano e nome do arquivo. O sistema pedirá confirmação antes de remover.

## Como rodar os testes

Na pasta raiz do projeto, execute:

```bash
python -m unittest discover -s tests
```

Em alguns sistemas:

```bash
python3 -m unittest discover -s tests
```

## Tecnologias utilizadas

- Python 3.
- `pathlib` para manipulação de caminhos.
- `shutil` para cópia de arquivos.
- `unittest` para testes automatizados.
- `tempfile` para testes em diretórios temporários.

Todas as tecnologias utilizadas pertencem à biblioteca padrão do Python.

## Limitações conhecidas

- O sistema não usa banco de dados.
- O sistema não possui login, permissões de usuário, nuvem, dashboard ou API.
- A leitura textual completa está disponível apenas para arquivos de texto simples.
- Arquivos PDF, ePUB e DOCX são manipulados como arquivos digitais, mas seu conteúdo interno não é interpretado.
- A remoção de diretório de ano só é permitida quando a pasta está vazia.

## Próximos passos possíveis

- Adicionar busca por nome de arquivo.
- Permitir exportação de listagens para CSV.
- Criar validação opcional de extensões permitidas.
- Registrar histórico local de operações em arquivo de log simples.
- Melhorar a leitura de metadados usando bibliotecas específicas em versões futuras.

Esses próximos passos não fazem parte da versão atual.
