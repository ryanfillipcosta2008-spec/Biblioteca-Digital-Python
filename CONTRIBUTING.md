# Guia de Contribuição

Este documento explica um fluxo simples de contribuição para o projeto `biblioteca-digital-python`.

## Como clonar o repositório

Após o projeto ser enviado para um repositório Git, clone com:

```bash
git clone URL_DO_REPOSITORIO
cd biblioteca-digital-python
```

Substitua `URL_DO_REPOSITORIO` pela URL real do repositório.

## Como criar uma branch

Crie uma branch para cada alteração:

```bash
git checkout -b feature/nome-da-melhoria
```

Exemplos:

```bash
git checkout -b feature/listagem-por-tipo
git checkout -b fix/validacao-renomear
git checkout -b docs/atualizacao-readme
```

## Padrão de commits

Use mensagens curtas e claras. Sugestão de padrão:

```text
tipo: descrição objetiva
```

Tipos recomendados:

- `feat`: nova funcionalidade.
- `fix`: correção de erro.
- `docs`: alteração de documentação.
- `test`: criação ou ajuste de testes.
- `refactor`: reorganização interna sem mudar comportamento.

Exemplos:

```bash
git commit -m "feat: adicionar listagem por tipo de arquivo"
git commit -m "fix: impedir sobrescrita ao renomear documento"
git commit -m "docs: atualizar instruções de execução"
```

## Como fazer push

Depois de realizar commits, envie a branch:

```bash
git push origin nome-da-branch
```

Exemplo:

```bash
git push origin feature/listagem-por-tipo
```

## Como abrir Pull Request

1. Acesse o repositório remoto.
2. Selecione a branch enviada.
3. Abra um Pull Request para a branch principal.
4. Descreva o que foi alterado.
5. Informe como a alteração foi testada.
6. Aguarde revisão antes de fazer merge.

## Boas práticas de contribuição

- Execute os testes antes de abrir Pull Request.
- Não misture muitas alterações diferentes no mesmo commit.
- Não remova funcionalidades existentes sem justificativa.
- Mantenha o código claro e comentado quando necessário.
- Atualize a documentação quando alterar o comportamento do sistema.
- Não inclua arquivos temporários, cache ou ambientes virtuais no repositório.
- Não adicione dependências externas sem necessidade.

## Exemplo de fluxo Git

```bash
git clone URL_DO_REPOSITORIO
cd biblioteca-digital-python
git checkout -b fix/remocao-diretorio-vazio
python -m unittest discover -s tests
git add .
git commit -m "fix: validar remocao de diretorio vazio"
git push origin fix/remocao-diretorio-vazio
```

Depois disso, abra um Pull Request no repositório remoto.
