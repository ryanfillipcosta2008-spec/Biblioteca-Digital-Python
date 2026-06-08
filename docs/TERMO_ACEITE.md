# Termo de Aceite da Entrega

## Identificação do projeto

**Nome do projeto:** biblioteca-digital-python  
**Disciplina:** Programação para Ciência de Dados  
**Atividade:** Hora da Prática 2  
**Tipo de sistema:** Sistema de Gerenciamento de Biblioteca Digital em Python

## Objetivo

Entregar um sistema simples, funcional e executável localmente para organização e manipulação de documentos digitais de uma biblioteca universitária.

## Escopo entregue

O projeto contempla:

- Sistema em Python 3.
- Interface de linha de comando.
- Organização de documentos por ano de publicação.
- Listagem geral de documentos.
- Listagem agrupada por ano.
- Listagem agrupada por tipo de arquivo.
- Adição de documentos.
- Renomeação de documentos.
- Remoção de documentos com confirmação na interface.
- Criação manual de diretórios de ano.
- Remoção de diretórios de ano somente quando vazios.
- Abertura ou leitura de arquivos de texto.
- Mensagem informativa para arquivos binários ou formatos sem leitura textual nesta versão.
- Testes automatizados com `unittest`.
- Documentação de uso, testes, feedback e contribuição.

## Funcionalidades validadas

- Criação de diretório de ano.
- Adição de documento sem sobrescrever arquivo existente.
- Listagem de documentos com ano, nome e extensão.
- Agrupamento por ano.
- Agrupamento por tipo.
- Renomeação com validação de existência e bloqueio de sobrescrita.
- Remoção de arquivo específico.
- Bloqueio de remoção de diretório não vazio.
- Remoção de diretório vazio.
- Leitura de arquivo de texto simples.

## Critérios de aceite

A entrega será considerada aceita se:

- O projeto puder ser extraído do arquivo ZIP.
- A estrutura de pastas estiver organizada conforme o escopo.
- O sistema puder ser executado pelo terminal com `python main.py`.
- As funcionalidades do menu estiverem disponíveis.
- O sistema não usar banco de dados, interface gráfica ou bibliotecas externas.
- Os testes puderem ser executados com `python -m unittest discover -s tests`.
- A documentação estiver coerente com as funcionalidades implementadas.

## Limitações conhecidas

- O sistema não interpreta conteúdo interno de PDF, ePUB ou DOCX.
- O sistema não possui autenticação de usuários.
- O sistema não possui integração em nuvem.
- O sistema não possui API ou dashboard.
- O sistema não armazena metadados em banco de dados.

## Declaração final de aceite

Declaro que o projeto `biblioteca-digital-python` foi entregue conforme o escopo acadêmico definido para a atividade e está apto para avaliação, execução local e versionamento em repositório Git.

**Nome do responsável pelo aceite:** ______________________________________

**Data:** ____ / ____ / ________

**Assinatura:** ___________________________________________________________
