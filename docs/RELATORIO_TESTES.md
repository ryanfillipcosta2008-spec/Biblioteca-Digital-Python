# Relatório de Testes

## Objetivo dos testes

Validar as principais funções do Sistema de Gerenciamento de Biblioteca Digital, garantindo que as operações de criação, listagem, adição, renomeação e remoção funcionem corretamente sem afetar arquivos reais do projeto.

## Ambiente de teste

- Linguagem: Python 3.
- Biblioteca de testes: `unittest`.
- Diretórios temporários: `tempfile.TemporaryDirectory`.
- Dependências externas: nenhuma.

Os testes foram planejados para criar arquivos e pastas temporárias durante a execução. Ao final de cada teste, os dados temporários são removidos automaticamente.

## Como executar

Na raiz do projeto:

```bash
python -m unittest discover -s tests
```

## Casos de teste

| Caso | Objetivo | Resultado esperado | Resultado obtido |
|---|---|---|---|
| Criação de diretório de ano | Verificar se a pasta do ano é criada | Pasta criada com o nome informado | Validado pelo teste automatizado |
| Adição de documento | Copiar arquivo para `documentos/ANO/` | Arquivo copiado sem alterar o original | Validado pelo teste automatizado |
| Listagem de documentos | Verificar retorno de ano, nome e extensão | Lista com dados do documento adicionado | Validado pelo teste automatizado |
| Renomeação de documento | Renomear arquivo existente | Arquivo antigo deixa de existir e novo arquivo aparece | Validado pelo teste automatizado |
| Remoção de documento | Remover arquivo específico | Arquivo indicado é removido | Validado pelo teste automatizado |
| Impedimento de sobrescrita ao adicionar | Evitar copiar arquivo com nome já existente | Lançamento de `FileExistsError` | Validado pelo teste automatizado |
| Impedimento de sobrescrita ao renomear | Evitar renomear para nome já existente | Lançamento de `FileExistsError` | Validado pelo teste automatizado |
| Remoção de diretório vazio | Remover pasta de ano sem arquivos | Diretório removido | Validado pelo teste automatizado |
| Bloqueio de remoção de diretório com arquivos | Evitar remoção de pasta não vazia | Lançamento de `OSError` | Validado pelo teste automatizado |
| Leitura de arquivo texto | Exibir conteúdo de arquivo `.txt` | Conteúdo textual retornado | Validado pelo teste automatizado |
| Listagem por ano | Agrupar arquivos conforme a pasta do ano | Dicionário com anos e arquivos correspondentes | Validado pelo teste automatizado |
| Listagem por tipo | Agrupar arquivos conforme extensão | Dicionário com extensões `TXT` e `PDF` | Validado pelo teste automatizado |
| Arquivo binário simulado | Verificar resposta para `.pdf` | Mensagem informando indisponibilidade de leitura textual | Validado pelo teste automatizado |
| Validação de nome com caminho | Impedir operação usando caminho no nome do arquivo | Lançamento de `ValueError` | Validado pelo teste automatizado |

## Conclusão

Os testes validam as funções principais do sistema e reduzem o risco de erros nas operações de manipulação de arquivos. Como os testes usam diretórios temporários, a execução não altera os documentos reais da pasta do projeto.

## Observação

Este relatório descreve a cobertura dos testes automatizados incluídos em `tests/test_gerenciador.py`.

Na revisão final do projeto, a suíte foi executada com:

```bash
python -S -m unittest discover -s tests
```

Resultado obtido:

```text
Ran 14 tests

OK
```

Para confirmar o resultado no ambiente local, execute o comando de testes na raiz do projeto.
