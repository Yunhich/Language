import nltk
nltk.download("punkt")
nltk.download("punkt_tab")
import pymorphy3

# Морфоанализатор
morph = pymorphy3.MorphAnalyzer()

# Чтение текста
with open("text.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Токенизация
tokens = word_tokenize(text, language="russian")

# Разбор слова через pymorphy3
def parse(w):
    p = morph.parse(w)
    return p[0] if p else None

# Проверка: существительное или прилагательное
def is_adj_or_noun(p):
    if p is None:
        return False
    return p.tag.POS in ("NOUN", "ADJF", "ADJS")

# plur - сравниваем только число+падеж, sing - род+число+падеж
def same_gramm(p1, p2):
    g1 = p1.tag
    g2 = p2.tag

    if g1.number != g2.number:
        return False

    if g1.number == "plur":
        return g1.case == g2.case

    return (
        g1.gender == g2.gender and
        g1.case == g2.case
    )

# Поиск пар
results = []

for i in range(len(tokens) - 1):
    w1, w2 = tokens[i], tokens[i+1]

    p1 = parse(w1)
    p2 = parse(w2)

    if not (is_adj_or_noun(p1) or is_adj_or_noun(p2)):
        continue

    if p1 is None or p2 is None:
        continue

    if same_gramm(p1, p2):
        lemma1 = p1.normal_form
        lemma2 = p2.normal_form
        results.append((lemma1, lemma2))


# Вывод результатов

print("Найденные пары:")
for a, b in results:
    print(a, b)

print("\nВсего найдено пар:", len(results))
