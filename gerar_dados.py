"""Gera dados FICTÍCIOS de devoluções e reclamações de uma distribuidora têxtil.

Os dados imitam o tipo de informação que um time de Qualidade acompanha
(motivo da devolução, fornecedor, lote, valor), mas nenhum registro é real.
"""
import random
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
random.seed(SEED)
rng = np.random.default_rng(SEED)
DATA_DIR = Path(__file__).parent


MOTIVOS = {
    "Defeito no tecido": 0.30,
    "Cor divergente": 0.22,
    "Metragem incorreta": 0.16,
    "Avaria no transporte": 0.12,
    "Pedido errado": 0.12,
    "Atraso na entrega": 0.08,
}
FORNECEDORES = {"Fornecedor A": 1.0, "Fornecedor B": 1.8, "Fornecedor C": 0.8, "Fornecedor D": 1.2, "Fornecedor E": 0.6}
PRODUTOS = ["Tricoline", "Viscose", "Linho", "Malha", "Jeans", "Crepe"]

# ---------- Devoluções (jan/2025 a dez/2025) ----------
# Antes das ações de melhoria (até jun/2025) ~120 devoluções/mês;
# depois, queda gradual até ~60/mês (cerca de -50%).
registros = []
meses = pd.period_range("2025-01", "2025-12", freq="M")
for i, mes in enumerate(meses):
    base = 120 if i < 6 else 120 - (i - 5) * 10
    qtd = max(int(rng.normal(base, 6)), 40)
    for _ in range(qtd):
        motivo = random.choices(list(MOTIVOS), weights=MOTIVOS.values())[0]
        # Depois das ações, "Defeito no tecido" e "Cor divergente" caem mais
        if i >= 6 and motivo in ("Defeito no tecido", "Cor divergente") and random.random() < 0.35:
            motivo = random.choice(["Metragem incorreta", "Avaria no transporte", "Pedido errado"])
        forn = random.choices(list(FORNECEDORES), weights=FORNECEDORES.values())[0]
        dia = random.randint(1, mes.days_in_month)
        registros.append({
            "data": f"{mes.year}-{mes.month:02d}-{dia:02d}",
            "fornecedor": forn,
            "lote": f"L{mes.month:02d}{random.randint(100, 999)}",
            "produto": random.choice(PRODUTOS),
            "motivo": motivo,
            "valor_rs": round(float(rng.gamma(2.2, 180)), 2),
        })
devolucoes = pd.DataFrame(registros).sort_values("data").reset_index(drop=True)
devolucoes.to_csv(DATA_DIR / "devolucoes.csv", index=False)

# ---------- Reclamações em texto livre (para o modelo de IA) ----------
FRASES = {
    "Defeito no tecido": [
        "o tecido veio com furos em varios pontos",
        "chegou com fios puxados e manchas no rolo",
        "o tecido rasgou com pouco uso, qualidade muito baixa",
        "encontramos falhas na trama ao longo da peca",
        "veio com mancha de oleo no meio do rolo",
        "o acabamento do tecido esta com defeito e embolinhando",
    ],
    "Cor divergente": [
        "a cor nao bate com o mostruario",
        "pedi azul marinho e veio um azul bem mais claro",
        "o tom esta diferente do lote anterior",
        "a tonalidade variou de um rolo para o outro",
        "a cor desbotou na primeira lavagem",
        "o vermelho chegou puxando para o laranja",
    ],
    "Metragem incorreta": [
        "o rolo veio com menos metros do que o informado",
        "faltaram cerca de 5 metros no rolo",
        "a metragem da nota nao confere com a medida real",
        "comprei 50 metros e recebi 46",
        "a largura do tecido esta menor do que a especificada",
        "medimos o rolo e a metragem estava errada",
    ],
    "Avaria no transporte": [
        "a caixa chegou amassada e o tecido molhado",
        "embalagem rasgada e rolo sujo de poeira",
        "o pacote veio violado e com o plastico furado",
        "chegou molhado por causa da chuva no transporte",
        "a transportadora entregou a caixa toda danificada",
        "o rolo chegou amassado e marcado pela fita",
    ],
    "Pedido errado": [
        "recebi um produto diferente do que pedi",
        "veio viscose no lugar de linho",
        "mandaram a referencia errada",
        "o pedido chegou trocado com o de outro cliente",
        "a quantidade de rolos nao confere com o pedido",
        "enviaram a estampa errada",
    ],
    "Atraso na entrega": [
        "o pedido chegou duas semanas depois do prazo",
        "ainda nao recebi e o prazo ja venceu",
        "a entrega atrasou e perdemos a producao",
        "prometeram para segunda e so chegou na sexta",
        "o rastreio esta parado ha dias",
        "atrasou de novo, terceira vez este mes",
    ],
}
ABERTURAS = ["", "bom dia, ", "ola, ", "pessoal, ", "boa tarde, ", "preciso de ajuda: ", "reclamacao: "]
FECHAMENTOS = ["", ".", ". aguardo retorno", ". quero a troca", ". isso prejudicou nosso cliente", ". favor verificar", "!!"]

linhas = []
for cat, frases in FRASES.items():
    n = int(900 * MOTIVOS[cat]) + 40
    for _ in range(n):
        txt = random.choice(ABERTURAS) + random.choice(frases)
        if random.random() < 0.25:  # algumas reclamacoes misturam dois assuntos (ruido realista)
            outra = random.choice([c for c in FRASES if c != cat])
            txt += " e tambem " + random.choice(FRASES[outra])
        txt += random.choice(FECHAMENTOS)
        linhas.append({"texto": txt, "categoria": cat})
reclamacoes = pd.DataFrame(linhas).sample(frac=1, random_state=SEED).reset_index(drop=True)
reclamacoes.to_csv(DATA_DIR / "reclamacoes.csv", index=False)

print(f"devolucoes.csv: {len(devolucoes)} linhas | reclamacoes.csv: {len(reclamacoes)} linhas")
