# Especialista em Hardware

Aplicacao web com `FastAPI` no backend e frontend em HTML, CSS e JavaScript para recomendar hardware com base em regras de negocio implementadas com `if` e `else`.

## Estrutura

```text
app/
  main.py
  models/
  routes/
  services/
  static/
  templates/
main.py
requirements.txt
```

## Como executar

1. Crie e ative um ambiente virtual.
2. Instale as dependencias:

```bash
python -m pip install -r requirements.txt
```

3. Inicie o servidor:

```bash
python main.py
```

4. Abra no navegador:

```text
http://127.0.0.1:8000
```

## Endpoints

- `GET /` renderiza a interface web
- `POST /api/recommendation` retorna a recomendacao em JSON

## Regras do especialista

As regras ficam em `app/services/recommendation_engine.py`.

O motor considera:

- perfil principal de uso
- orcamento
- mobilidade
- multitarefa
- intensidade da carga de trabalho
- softwares e jogos realmente usados
- volume de arquivos e projetos
- prioridade entre desempenho, mobilidade e silencio
- horizonte esperado antes de upgrade
- interesse em expansao futura

## Melhorias futuras

- persistir historico de recomendacoes
- adicionar catalogo de componentes reais
- incluir pontuacao por custo-beneficio
- criar autenticacao para perfis de atendente
