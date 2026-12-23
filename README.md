# Candidatura Tracker

Aplicação de terminal em **Python** para organizar candidaturas a vagas e
estágios: empresa, vaga, etapa atual do processo seletivo e prazos.

Criei este projeto para praticar fundamentos de programação enquanto organizo
minha busca por estágio em desenvolvimento de software.

## O que ele faz

- Adiciona candidaturas com empresa, vaga e prazo opcional
- Lista todas as candidaturas e suas etapas
- Atualiza a etapa de um processo (ex.: cadastro → teste → entrevista)
- Mostra quais prazos vencem nos próximos dias
- Guarda os dados em um arquivo JSON local

## Como rodar

Pré-requisito: Python 3.10 ou mais recente. Nenhuma biblioteca externa.

```bash
# Adicionar uma candidatura
python3 tracker.py adicionar "Empresa Exemplo" "Estágio Dev" --prazo 2027-01-25

# Listar candidaturas
python3 tracker.py listar

# Atualizar a etapa da candidatura nº 1
python3 tracker.py etapa 1 "Teste de lógica"

# Ver prazos dos próximos 7 dias
python3 tracker.py prazos --dias 7
```

## Testes

```bash
python3 -m unittest discover -s tests -v
```

## Conceitos praticados

- Funções e organização de código em módulos
- `dataclasses` para modelar os dados
- Listas, ordenação e manipulação de datas (`datetime`)
- Leitura e escrita de arquivos JSON
- Interface de linha de comando com `argparse`
- Testes automatizados com `unittest`

## Próximos passos

- [ ] Permitir remover e editar candidaturas
- [ ] Exportar a lista para CSV
- [ ] Criar uma versão web simples (HTML, CSS e JavaScript)
- [ ] Recriar o projeto em Java para praticar orientação a objetos

## Autor

Marcus Vinicius Teles de Oliveira de Freitas — estudante de Bacharelado em
Sistemas de Informação no IFBA.
