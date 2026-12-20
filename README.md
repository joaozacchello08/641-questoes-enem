# Questão Aleatória

Site estático (HTML + CSS + JS puro) que sorteia questões reais de Matemática de vestibulares.
Sem backend, sem login, sem APIs pagas. Funciona offline depois de baixado.

## Como executar
1. Extraia a pasta inteira (o `index.html` precisa ficar ao lado de `dados/` e `imagens/`).
2. Dê dois cliques em `index.html`. Nenhum servidor é necessário.

## O que há na base hoje
- **641 questões de Matemática do ENEM (2009–2023)**, com gabarito oficial e imagens guardadas localmente.
- **UNESP, FUVEST, UNICAMP: ainda 0 questões.** Veja "Por que não há UNESP ainda" abaixo.
- Assunto: o ENEM não traz assunto por questão. O campo foi preenchido por palavras-chave (marcado como "auto" na tela; 275 questões ficaram "Sem classificação"). Pode errar.
- Dificuldade: a fonte não informa, então o campo fica vazio. Nada foi inventado.
- Resolução: nenhuma cadastrada (o site avisa isso).

## Fontes e licenças
| Fonte | Custo/limite | Uso no projeto |
|---|---|---|
| Repositório `yunger7/enem-api` (dados da API enem.dev) | Gratuito, sem chave. A API tem limite de requisições, mas aqui só se baixa o JSON bruto do GitHub, uma vez | **Usada.** Código sob GPL-2.0; as questões são do INEP/MEC |
| `beatrizmilz/BancoDeQuestoes` | Gratuito | **Não usada.** Só tem FUVEST 2025, quase tudo com `validado:false`, extraído por IA (a amostra que li tinha matéria errada) e licença CC BY-NC-SA 4.0 |
| API PassoAí (passoai.app/api) | Não consegui verificar termos e limites | Não usada |
| Provas oficiais VUNESP/UNESP, FUVEST, Comvest | Gratuitas em PDF | Fonte correta para expandir a base (veja abaixo) |

Consulte sempre os termos de cada banca antes de redistribuir o site publicamente.

## Por que não há UNESP ainda
O ambiente em que construí o projeto não consegue baixar PDFs da VUNESP, e extrair texto sem as figuras
geraria questões quebradas ou com gabarito trocado (cada caderno tem ordem diferente). Preferi entregar
uma base menor e confiável a uma base grande e duvidosa. A estrutura já aceita UNESP: basta importar.

## Como adicionar questões manualmente
Edite `dados/extras.js`:
```js
window.QUESTOES_EXTRA = [{
  "id": "unesp-2025-1f-q071", "vestibular": "UNESP", "ano": 2025, "fase": "1ª fase",
  "materia": "Matemática", "assunto": "Funções", "dificuldade": null, "tipo": "objetiva",
  "numero_original": 71, "enunciado": "Texto... ![](imagens/unesp-2025-71.png)",
  "alternativas": {"A":{"texto":"..."},"B":{"texto":"..."},"C":{"texto":"..."},"D":{"texto":"..."},"E":{"texto":"..."}},
  "gabarito": "C", "resolucao": null,
  "fonte": "URL do PDF da prova", "prova_oficial": "URL da página da prova",
  "origem": "oficial", "validado": true, "licenca": "VUNESP"
}];
```
- Discursiva: `"tipo": "discursiva"`, sem `alternativas`, e o padrão de resposta em `"gabarito_texto"`.
- Imagens: coloque em `imagens/` e referencie com `![](imagens/arquivo.png)` no enunciado.
- Questão sua: use `"origem": "autoral"` (aparece a etiqueta "autoral"). Sem gabarito confiável: `"gabarito": null`.
- Use `"validado": false` se a extração não foi conferida (aparece "não verificada").
- `id` deve ser único.

## Como atualizar a base do ENEM
`python3 ferramentas/importar_enem.py` (precisa de internet e Python 3). Ele baixa tudo de novo e regrava `dados/questoes.js`.
Para um ano novo, aumente o `range(2009, 2024)` no script quando o repositório de origem o incluir.

## Próximos passos sugeridos
1. Baixar os PDFs oficiais da UNESP em https://vestibular.unesp.br/portal#!/arquivo/ e converter as questões de Matemática (conferindo o gabarito do mesmo caderno).
2. Cadastrar as figuras como PNG em `imagens/`.
