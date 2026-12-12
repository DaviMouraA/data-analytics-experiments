# Peeking em testes A/B

**Pergunta:** se A e B são idênticos (sem efeito nenhum) e eu conferir o p-valor várias vezes durante o teste, com que frequência pareceria haver um vencedor?

## Método
- 2.000 testes A/A simulados; conversão verdadeira de 10% nos dois grupos.
- 15.000 usuários por grupo no fim; 20 checagens igualmente espaçadas (a cada 750 por grupo).
- Teste z de duas proporções, bilateral, α = 5%, erro padrão combinado.
- Duas regras de decisão sobre os mesmos testes: parar na primeira checagem com p < 0,05, ou avaliar só no fim (amostra fixa).
- seed = 42.

## Resultados
| Regra | Falsos positivos |
|---|---:|
| Parar na 1ª significância (20 checagens) | 26,2% |
| Avaliar só ao final (amostra fixa) | 4,8% (5% esperados) |

Também calcula a amostra por grupo para detectar 10% → 11% (α 5%, poder 80%): **14.748**, e um exemplo **ilustrativo** de intervalo de confiança (1.500/15.000 vs 1.640/15.000: +0,93 p.p., IC 95% de 0,24 a 1,63 p.p.), que é independente da simulação.

## Como rodar
```bash
pip install -r requirements.txt
python simulacao_peeking_ab.py
```

## Observações
- É um teste de amostra fixa interrompido cedo. Métodos sequenciais permitem parar antes com controle do erro e não estão cobertos aqui.
- Aproximação normal; o resultado depende da configuração (conversão, número de checagens, tamanho final).
- Referência sobre o problema: Evan Miller, [How Not To Run an A/B Test](https://www.evanmiller.org/how-not-to-run-an-ab-test.html).
