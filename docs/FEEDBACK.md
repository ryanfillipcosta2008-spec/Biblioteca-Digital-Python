# Registro de Feedback

## Contexto

Este documento registra feedback simulado recebido de bibliotecários de uma biblioteca universitária durante a avaliação inicial do Sistema de Gerenciamento de Biblioteca Digital.

## Feedback simulado dos bibliotecários

### Pontos positivos

- O menu por terminal é simples e direto.
- A organização por ano facilita a localização de documentos acadêmicos.
- A listagem por tipo ajuda a identificar rapidamente formatos como PDF, TXT e ePUB.
- A confirmação antes de remover arquivos reduz o risco de exclusão acidental.
- A criação automática da pasta de ano ao adicionar documento simplifica o uso.

### Dificuldades apontadas

- Usuários podem informar anos inválidos, como `23` em vez de `2023`.
- Pode haver risco de sobrescrever documentos se já existir arquivo com o mesmo nome.
- Arquivos PDF e ePUB não têm leitura textual interna nesta versão.
- A remoção de pastas com documentos poderia causar perda de dados se não fosse bloqueada.

## Melhorias incorporadas após o feedback

- Foi criada validação para aceitar apenas anos com quatro dígitos numéricos.
- A adição de documentos impede sobrescrita quando já existe arquivo com o mesmo nome.
- A renomeação também impede sobrescrita de arquivo existente.
- A remoção de diretório de ano é permitida apenas quando a pasta está vazia.
- A função de abrir ou ler arquivo informa claramente quando a leitura textual não está disponível para extensões como PDF e ePUB.
- A interface de linha de comando mostra mensagens de erro compreensíveis ao usuário.

## Melhorias futuras

- Adicionar busca por parte do nome do documento.
- Registrar histórico de operações em arquivo de log.
- Exportar listagens para CSV.
- Implementar leitura de metadados de documentos usando bibliotecas específicas em uma versão futura.
- Criar uma opção para mover documentos entre anos.

As melhorias futuras não fazem parte do escopo entregue nesta versão acadêmica.
