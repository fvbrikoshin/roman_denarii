import pandas as pd

# Загрузка выгруженного из Nomisma.org массива (4207 записей)
df = pd.read_csv('query.csv')
df['type_short'] = df['type'].str.replace('http://numismatics.org/crro/id/', '', regex=False)
df['weight'] = pd.to_numeric(df['weight'], errors='coerce')
df['diameter'] = pd.to_numeric(df['diameter'], errors='coerce')

types = [
    'rrc-44.5', 'rrc-53.2', 'rrc-139.1', 'rrc-158.1',
    'rrc-234.1', 'rrc-286.1', 'rrc-340.1', 'rrc-341.1',
    'rrc-443.1', 'rrc-480.10', 'rrc-508.3', 'rrc-544.14'
]

for t in types:
    sub = df[df['type_short'] == t]
    w_raw = sub['weight'].dropna()
    # Фильтрация нетипичных выбросов (ауреусы, слепки, обломки)
    w_clean = w_raw[(w_raw >= 2.0) & (w_raw <= 5.5)]
    d = sub['diameter'].dropna()

    mean_w = w_clean.mean()
    med_w = w_clean.median()
    std_w = w_clean.std(ddof=1)
    cv_w = (std_w / mean_w) * 100

    print(f"{t:10s} | n={len(w_clean):4d} | x̄={mean_w:.2f} | Me={med_w:.2f} | s={std_w:.2f} | V={cv_w:.2f}% | d={d.mean():.1f}")