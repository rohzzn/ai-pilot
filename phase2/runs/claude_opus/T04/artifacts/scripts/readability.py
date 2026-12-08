"""Readability formulas implemented directly (textstat needs an NLTK download that is
blocked in this environment).

English: Flesch-Kincaid grade, Flesch Reading Ease, SMOG.
  Syllables per word = max(vowel-group heuristic, pyphen en_US hyphenation count),
  i.e. the conservative (higher) estimate.
Spanish: Fernandez-Huerta, Szigriszt-Pazos / INFLESZ, Crawford grade.
  Syllables per word from a rule-based Spanish syllable-nucleus counter
  (diphthongs merge; strong-strong vowel pairs and accented i/u split).
"""
import re, math
import pyphen

_EN = pyphen.Pyphen(lang="en_US")
WORD_RX = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ']+|\d+")


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+|\n+", text.strip())
    return [p for p in parts if WORD_RX.search(p)]


def words(text):
    return WORD_RX.findall(text)


def en_syllables(word):
    w = word.lower().strip("'")
    if w.isdigit():
        return 2
    w = re.sub(r"'s$", "", w)
    heur = w
    if len(heur) > 3:
        heur = re.sub(r"(?:[^laeiouy]es|[^laeiouy]ed|[^laeiouy]e)$", lambda m: m.group(0)[0], heur)
        heur = re.sub(r"^y", "", heur)
    h = max(1, len(re.findall(r"[aeiouy]+", heur)))
    p = len(_EN.inserted(w).split("-"))
    return max(h, p)


STRONG = set("aeoáéó")
ACCENT_WEAK = set("íú")
VOWELS = set("aeiouáéíóúü")


def es_syllables(word):
    w = word.lower()
    if w.isdigit():
        return 2
    if w == "y":
        return 1
    w = re.sub(r"y$", "i", w)               # final y acts as a vowel (muy, hoy)
    w = re.sub(r"(?<=[qg])u(?=[eiéí])", "", w)  # silent u in que/qui/gue/gui
    count, prev = 0, None
    for ch in w:
        if ch in VOWELS:
            if prev is None:
                count += 1
            elif (prev in STRONG and ch in STRONG) or (prev in STRONG and ch in ACCENT_WEAK) or \
                 (prev in ACCENT_WEAK and ch in STRONG):
                count += 1                   # hiatus
            prev = ch
        else:
            prev = None
    return max(1, count)


def english_scores(text):
    S, W = sentences(text), words(text)
    syl = [en_syllables(w) for w in W]
    wps, spw = len(W) / len(S), sum(syl) / len(W)
    poly = sum(1 for s in syl if s >= 3)
    return {
        "words": len(W), "sentences": len(S), "words_per_sentence": round(wps, 1),
        "syllables_per_word": round(spw, 2),
        "flesch_kincaid_grade": round(0.39 * wps + 11.8 * spw - 15.59, 1),
        "flesch_reading_ease": round(206.835 - 1.015 * wps - 84.6 * spw, 1),
        "smog_grade": round(1.043 * math.sqrt(poly * 30 / len(S)) + 3.1291, 1),
    }


def spanish_scores(text):
    S, W = sentences(text), words(text)
    syl = [es_syllables(w) for w in W]
    wps, spw = len(W) / len(S), sum(syl) / len(W)
    return {
        "words": len(W), "sentences": len(S), "words_per_sentence": round(wps, 1),
        "syllables_per_word": round(spw, 2),
        # Fernandez-Huerta (as implemented in textstat): 80-90 = "facil" (~6th grade)
        "fernandez_huerta": round(206.84 - 60 * spw - 1.02 * wps, 1),
        # Szigriszt-Pazos / INFLESZ scale: 65-80 "bastante facil", >80 "muy facil"
        "szigriszt_pazos_inflesz": round(206.835 - 62.3 * spw - wps, 1),
        # Crawford: estimated years of schooling
        "crawford_grade": round(-0.205 * (100 * len(S) / len(W)) + 0.049 * (100 * sum(syl) / len(W)) - 3.407, 1),
    }


if __name__ == "__main__":
    # quick self-check of the syllable counters on known words
    for w, n in [("appointment", 3), ("interpreter", 4), ("medicine", 3), ("experience", 4), ("family", 3),
                 ("waiting", 2), ("child's", 1), ("sicker", 2), ("toy", 1), ("update", 2)]:
        print("en %-12s %d (expected %d)" % (w, en_syllables(w), n))
    for w, n in [("recepción", 3), ("intérprete", 4), ("laboratorio", 5), ("experiencia", 4), ("día", 2),
                 ("muy", 1), ("que", 1), ("guía", 2), ("farmacia", 3), ("cuéntenos", 3), ("análisis", 4)]:
        print("es %-12s %d (expected %d)" % (w, es_syllables(w), n))
