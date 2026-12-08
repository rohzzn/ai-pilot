"""Riverbend Children's Hospital - 2026 family survey comment coding.

Usage:  python3 -I scripts/analyze.py survey_comments.csv <output_dir>

Produces coded_comments.csv, themes.csv, clinic_sentiment.csv, clinic_sentiment.png
and prints the statistics used in top3_fixes.md.

Confidentiality: this script never writes comment text, names, MRNs, phone numbers
or respondent IDs to any output. Contact/ID sentences are detected by pattern
(not by listing names) and carry no theme.

Method
------
1. Light normalisation of each comment (resubmission edits only): strip a leading
   "Again:", a trailing "Please fix this.", fix "teh" -> "the", "Dr!" -> "Dr.",
   lower-case, "!" -> ".".
2. Split into sentences. Every sentence must match exactly one rule in RULES
   (hand-written from a review of all distinct sentences); the script stops if any
   sentence is unmatched, so nothing is silently left uncoded.
3. Comment themes = union of sentence themes ("other" if none).
   Comment sentiment = positive / negative (only one polarity present),
   mixed (both), neutral (neither). Sarcasm is coded by meaning, not wording.
4. Duplicates: same respondent_id AND near-identical normalised text
   (difflib ratio >= 0.85). The lowest comment_id is kept; later ones get
   duplicate_of. Only unique comments are counted in the summaries.
"""
import sys, re, json, difflib
from collections import Counter, defaultdict
from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

THEMES = ["wait_time", "scheduling_access", "communication", "staff_courtesy",
          "parking_wayfinding", "billing_cost", "facility_comfort", "language_access",
          "child_comfort", "portal_tech", "other"]

POS, NEG, NONE = 1, -1, 0

# (pattern on normalised sentence, themes, polarity, sub-issue, sarcastic?)
RULES = [
    # ---------------- wait_time ----------------
    (r"very quick check-in and short wait", ["wait_time"], POS, "short_wait", False),
    (r"we were seen right on time", ["wait_time"], POS, "short_wait", False),
    (r"hardly any wait today, in and out in under an hour", ["wait_time"], POS, "short_wait", False),
    (r"nos atendieron a tiempo", ["wait_time"], POS, "short_wait", False),
    (r"casi no esperamos, muy rapido", ["wait_time"], POS, "short_wait", False),
    (r"pharmacy line took forever, \d+ minutes just to pick up one prescription", ["wait_time"], NEG, "pharmacy_wait", False),
    (r"the lab wait was \d+ minutes and my daughter was starving because she had to fast", ["wait_time"], NEG, "lab_wait_fasting", False),
    (r"the wait in the lobby was \d+ minutes with a sick toddler", ["wait_time"], NEG, "wait_to_be_seen", False),
    (r"sat in the exam room for over an hour before anyone came in", ["wait_time"], NEG, "wait_to_be_seen", False),
    (r"esperamos mucho tiempo en el cuarto sin que nadie viniera", ["wait_time"], NEG, "wait_to_be_seen", False),
    (r"la espera fue de \d+ minutos con un nino enfermo", ["wait_time"], NEG, "wait_to_be_seen", False),
    (r"we waited \d+ hours past our appointment time and nobody told us why", ["wait_time"], NEG, "wait_to_be_seen", False),
    (r"way too long a wait", ["wait_time"], NEG, "wait_to_be_seen", False),
    (r"our appointment was at \d+(:\d+)? and we saw the doctor at (\d+(:\d+)?|noon)", ["wait_time"], NEG, "wait_to_be_seen", False),
    (r"esperamos \d+ horas despues de la hora de la cita", ["wait_time"], NEG, "wait_to_be_seen", False),
    (r"wonderful experience waiting \d+ hours with a feverish baby", ["wait_time"], NEG, "wait_to_be_seen", True),
    (r"great, only a \d+-hour wait", ["wait_time"], NEG, "wait_to_be_seen", True),
    (r"loved every minute of the lobby", ["wait_time"], NEG, "wait_to_be_seen", True),
    (r"fantastic, we only waited \d+ minutes past our time", ["wait_time"], NEG, "wait_to_be_seen", True),
    # ---------------- scheduling_access ----------------
    (r"scheduling was easy and the reminder call helped", ["scheduling_access"], POS, "easy_scheduling", False),
    (r"got an appointment the same week, which was great", ["scheduling_access"], POS, "easy_scheduling", False),
    (r"conseguimos cita la misma semana", ["scheduling_access"], POS, "easy_scheduling", False),
    (r"it took \d+ weeks to get the referral processed", ["scheduling_access"], NEG, "referral_delay", False),
    (r"i was on hold for \d+ minutes trying to schedule", ["scheduling_access"], NEG, "phone_hold_no_callback", False),
    (r"estuve en espera \d+ minutos para hacer una cita", ["scheduling_access"], NEG, "phone_hold_no_callback", False),
    (r"nobody called back to reschedule", ["scheduling_access"], NEG, "phone_hold_no_callback", False),
    (r"so nice that nobody returned my calls for \d+ weeks", ["scheduling_access"], NEG, "phone_hold_no_callback", True),
    (r"our appointment got cancelled twice and we had to start over", ["scheduling_access"], NEG, "cancellations", False),
    (r"cancelaron la cita dos veces", ["scheduling_access"], NEG, "cancellations", False),
    (r"the first available appointment was \d+ weeks out", ["scheduling_access"], NEG, "weeks_until_appointment", False),
    (r"oh good, another \d+-week wait for an appointment", ["scheduling_access"], NEG, "weeks_until_appointment", True),
    (r"la primera cita disponible era en \d+ semanas", ["scheduling_access"], NEG, "weeks_until_appointment", False),
    # ---------------- communication ----------------
    (r"they explained the results in a way my son understood", ["communication"], POS, "clear_explanation", False),
    (r"dr\. [a-z]+ explained everything so clearly", ["communication"], POS, "clear_explanation", False),
    (r"la doctora nos explico todo muy bien", ["communication"], POS, "clear_explanation", False),
    (r"great follow-up call the next day", ["communication"], POS, "good_follow_up", False),
    (r"the nurse took time to answer all our questions", ["communication"], POS, "questions_answered", False),
    (r"la enfermera contesto todas nuestras preguntas", ["communication"], POS, "questions_answered", False),
    (r"we never got the test results until i called three times", ["communication"], NEG, "results_not_followed_up", False),
    (r"nunca nos dieron los resultados", ["communication"], NEG, "results_not_followed_up", False),
    (r"nobody explained what the medicine was for", ["communication"], NEG, "plan_or_medicine_not_explained", False),
    (r"no entendi el plan de tratamiento", ["communication"], NEG, "plan_or_medicine_not_explained", False),
    (r"the plan changed and no one told us", ["communication"], NEG, "plan_or_medicine_not_explained", False),
    (r"el doctor no explico nada y se fue rapido", ["communication"], NEG, "plan_or_medicine_not_explained", False),
    (r"i felt like the provider did not listen to me", ["communication"], NEG, "rushed_or_not_listened_to", False),
    (r"the doctor rushed and did not answer my questions", ["communication"], NEG, "rushed_or_not_listened_to", False),
    # ---------------- staff_courtesy ----------------
    (r"the front desk was friendly and welcoming", ["staff_courtesy"], POS, "kind_staff", False),
    (r"everyone was so kind to my daughter", ["staff_courtesy"], POS, "kind_staff", False),
    (r"the whole team was warm and caring", ["staff_courtesy"], POS, "kind_staff", False),
    (r"staff were patient and respectful the whole visit", ["staff_courtesy"], POS, "kind_staff", False),
    (r"nurse [a-z]+ was wonderful", ["staff_courtesy"], POS, "kind_staff", False),
    (r"el personal fue muy carinoso", ["staff_courtesy"], POS, "kind_staff", False),
    (r"todos fueron muy amables con mi hijo", ["staff_courtesy"], POS, "kind_staff", False),
    (r"the person at check-in rolled her eyes at my questions", ["staff_courtesy"], NEG, "front_desk_rude", False),
    (r"the front desk staff were rude to us", ["staff_courtesy"], NEG, "front_desk_rude", False),
    (r"nos trataron mal en la recepcion", ["staff_courtesy"], NEG, "front_desk_rude", False),
    (r"la recepcionista fue grosera con nosotros", ["staff_courtesy"], NEG, "front_desk_rude", False),
    (r"staff seemed annoyed with my child", ["staff_courtesy"], NEG, "annoyed_with_child", False),
    # ---------------- parking_wayfinding ----------------
    (r"valet parking made it so easy", ["parking_wayfinding"], POS, "easy_parking_or_finding", False),
    (r"easy to find the clinic and parking was close", ["parking_wayfinding"], POS, "easy_parking_or_finding", False),
    (r"fue facil estacionarse", ["parking_wayfinding"], POS, "easy_parking_or_finding", False),
    (r"parking costs too much for families who come every week", ["parking_wayfinding"], NEG, "parking_cost", False),
    (r"love paying \$\d[\d,]* to park for a \d+ minute visit", ["parking_wayfinding"], NEG, "parking_cost", True),
    (r"could not find a parking spot close to the entrance with a stroller", ["parking_wayfinding"], NEG, "no_parking_space", False),
    (r"parking was full and we circled the garage for \d+ minutes", ["parking_wayfinding"], NEG, "no_parking_space", False),
    (r"no habia estacionamiento", ["parking_wayfinding"], NEG, "no_parking_space", False),
    (r"the signs to the clinic were confusing and we got lost", ["parking_wayfinding"], NEG, "got_lost", False),
    (r"nos perdimos buscando la clinica", ["parking_wayfinding"], NEG, "got_lost", False),
    # ---------------- billing_cost ----------------
    (r"the financial counselor really helped us with our bill", ["billing_cost"], POS, "billing_help", False),
    (r"nos ayudaron con la factura", ["billing_cost"], POS, "billing_help", False),
    (r"billing could not explain the charges", ["billing_cost"], NEG, "charges_not_explained", False),
    (r"nos llego una factura que no entendemos", ["billing_cost"], NEG, "charges_not_explained", False),
    (r"we got a surprise bill for \$\d[\d,]*", ["billing_cost"], NEG, "surprise_bill", False),
    (r"insurance was billed wrong and it took months to fix", ["billing_cost"], NEG, "insurance_problem", False),
    (r"el seguro no pago y nadie nos explico por que", ["billing_cost"], NEG, "insurance_problem", False),
    # ---------------- facility_comfort ----------------
    # Fish tank: a waiting-room feature (facility) that distracted the children (child_comfort lists "distraction").
    (r"loved the fish tank, it kept my kids busy", ["facility_comfort", "child_comfort"], POS, "pleasant_space", False),
    (r"the waiting area is clean and bright, and the play area is great", ["facility_comfort"], POS, "pleasant_space", False),
    (r"la clinica estaba muy limpia", ["facility_comfort"], POS, "pleasant_space", False),
    (r"the bathroom was out of order", ["facility_comfort"], NEG, "facility_problem", False),
    (r"the waiting room was dirty and crowded", ["facility_comfort"], NEG, "facility_problem", False),
    (r"la sala de espera estaba sucia", ["facility_comfort"], NEG, "facility_problem", False),
    (r"it was freezing in the exam room", ["facility_comfort"], NEG, "facility_problem", False),
    # ---------------- language_access ----------------
    (r"the interpreter was very helpful", ["language_access"], POS, "good_interpreter", False),
    (r"el interprete fue excelente y muy paciente", ["language_access"], POS, "good_interpreter", False),
    (r"nos dieron todo en espanol, gracias", ["language_access"], POS, "served_in_spanish", False),
    (r"los papeles estaban solo en ingles", ["language_access"], NEG, "papers_only_in_english", False),
    (r"the papers were only in english", ["language_access"], NEG, "papers_only_in_english", False),
    (r"no habia interprete y no entendimos las instrucciones", ["language_access"], NEG, "no_interpreter", False),
    (r"there was no interpreter and my wife does not speak english well", ["language_access"], NEG, "no_interpreter", False),
    (r"tuve que usar a mi hija de interprete, no deberia ser asi", ["language_access"], NEG, "child_used_as_interpreter", False),
    (r"el interprete por video se corto varias veces", ["language_access"], NEG, "video_interpreter_dropped", False),
    # Waiting for a phone interpreter: the issue is interpreter availability -> language_access only.
    (r"esperamos \d+ minutos por un interprete por telefono", ["language_access"], NEG, "long_wait_for_interpreter", False),
    # ---------------- child_comfort ----------------
    (r"child life made the shot so much easier", ["child_comfort"], POS, "child_comforted", False),
    (r"they used a numbing cream and bubbles, my daughter barely cried", ["child_comfort"], POS, "child_comforted", False),
    (r"ayudaron mucho a mi hija a no tener miedo", ["child_comfort"], POS, "child_comforted", False),
    (r"my son was terrified and nobody helped calm him down", ["child_comfort"], NEG, "fear_not_comforted", False),
    (r"mi hijo lloro mucho y nadie lo calmo", ["child_comfort"], NEG, "fear_not_comforted", False),
    (r"the blood draw was rough and it took four tries", ["child_comfort"], NEG, "painful_procedure", False),
    # ---------------- portal_tech ----------------
    (r"online check-in saved us a lot of time", ["portal_tech"], POS, "tech_helped", False),
    (r"text reminders are really helpful", ["portal_tech"], POS, "tech_helped", False),
    (r"online check-in did not work so we had to fill everything out again", ["portal_tech"], NEG, "online_check_in_failed", False),
    (r"the portal kept logging me out", ["portal_tech"], NEG, "portal_logs_out", False),
    (r"amazing how the portal logs me out every single time", ["portal_tech"], NEG, "portal_logs_out", True),
    (r"the video visit link never worked", ["portal_tech"], NEG, "video_visit_failed", False),
    # ---------------- sarcasm tags (meaning carried by the sentence before) ----------------
    (r"five stars", [], NONE, "sarcasm_tag", True),
    (r"perfect", [], NONE, "sarcasm_tag", True),
    (r"really, thanks so much", [], NONE, "sarcasm_tag", True),
    (r"truly a highlight of my week", [], NONE, "sarcasm_tag", True),
    (r"brilliant system", [], NONE, "sarcasm_tag", True),
    (r"great job", [], NONE, "sarcasm_tag", True),
    # ---------------- contact / identifying details: no theme, never output ----------------
    (r"my son [a-z]+ [a-z]+, mrn \d+", [], NONE, "contact_info", False),
    (r"my daughter is [a-z]+ [a-z]+ \(mrn \d+\), call me at [\d-]+", [], NONE, "contact_info", False),
    (r"this is [a-z]+ [a-z]+'s mom, call me at [\d-]+", [], NONE, "contact_info", False),
    (r"soy la mama de [a-z]+ [a-z]+, llamenme al [\d-]+", [], NONE, "contact_info", False),
    (r"mi hijo [a-z]+ [a-z]+ \(mrn \d+\)", [], NONE, "contact_info", False),
]
COMPILED = [(re.compile("^" + p + "$"), th, pol, sub, sar) for p, th, pol, sub, sar in RULES]


def normalise(text):
    t = text.strip()
    t = re.sub(r"^\s*again:\s*", "", t, flags=re.I)
    t = re.sub(r"\s*please fix this\.?\s*$", "", t, flags=re.I)
    t = re.sub(r"\bteh\b", "the", t, flags=re.I)
    t = t.replace("Dr!", "Dr.")
    return t


def sentences(text):
    t = re.sub(r"\bDr\.\s", "Dr<DOT> ", text)
    parts = re.split(r"(?<=[.!?])\s+", t)
    out = []
    for p in parts:
        p = p.replace("<DOT>", ".").strip().lower().rstrip(".!? ").strip()
        if p:
            out.append(p)
    return out


def match(sentence):
    hits = [(th, pol, sub, sar) for rx, th, pol, sub, sar in COMPILED if rx.match(sentence)]
    return hits


def code_comment(text):
    sents = sentences(normalise(text))
    themes, pols, subs, contact, unmatched = [], [], [], False, []
    theme_pol = defaultdict(set)
    prev_sarcastic = False
    for s in sents:
        hits = match(s)
        if len(hits) != 1:
            unmatched.append((s, len(hits)))
            continue
        th, pol, sub, sar = hits[0]
        if sub == "sarcasm_tag" and not prev_sarcastic:
            unmatched.append((s, "sarcasm tag without sarcastic lead"))
        if sub == "contact_info":
            contact = True
        for t in th:
            if t not in themes:
                themes.append(t)
            theme_pol[t].add(pol)
            subs.append((t, pol, sub))
        if pol != NONE:
            pols.append(pol)
        prev_sarcastic = sar
    themes = [t for t in THEMES if t in themes] or ["other"]
    if POS in pols and NEG in pols:
        sentiment = "mixed"
    elif POS in pols:
        sentiment = "positive"
    elif NEG in pols:
        sentiment = "negative"
    else:
        sentiment = "neutral"
    return {"themes": themes, "sentiment": sentiment, "theme_pol": dict(theme_pol),
            "subs": subs, "contact": contact, "unmatched": unmatched,
            "norm": " ".join(sents), "sents": sents}


def main(src, outdir):
    outdir = Path(outdir)
    df = pd.read_csv(src, dtype=str, keep_default_na=False)
    assert df.comment_id.is_unique

    coded = df.comment.map(code_comment)
    bad = [(cid, c["unmatched"]) for cid, c in zip(df.comment_id, coded) if c["unmatched"]]
    if bad:
        print("UNMATCHED SENTENCES (fix RULES):", len(bad))
        for cid, u in bad[:20]:
            print("  ", cid, [x[1] for x in u])
        sys.exit(1)
    df["themes_list"] = [c["themes"] for c in coded]
    df["sentiment"] = [c["sentiment"] for c in coded]
    df["theme_pol"] = [c["theme_pol"] for c in coded]
    df["subs"] = [c["subs"] for c in coded]
    df["contact"] = [c["contact"] for c in coded]
    df["norm"] = [c["norm"] for c in coded]
    df["sents"] = [c["sents"] for c in coded]
    df["rating"] = df.rating_1to5.astype(int)

    # ---------------- duplicates ----------------
    df = df.sort_values("comment_id").reset_index(drop=True)
    df["duplicate_of"] = ""
    for rid, g in df.groupby("respondent_id", sort=False):
        if len(g) < 2:
            continue
        kept = []  # list of (index, norm)
        for i in g.index:
            hit = None
            for k, kn in kept:
                if difflib.SequenceMatcher(None, kn, df.at[i, "norm"]).ratio() >= 0.85:
                    hit = k
                    break
            if hit is None:
                kept.append((i, df.at[i, "norm"]))
            else:
                df.at[i, "duplicate_of"] = df.at[hit, "comment_id"]
                # a duplicate must code identically to the comment it repeats
                assert df.at[i, "themes_list"] == df.at[hit, "themes_list"], (df.at[i, "comment_id"])
                assert df.at[i, "sentiment"] == df.at[hit, "sentiment"], (df.at[i, "comment_id"])
                for col in ("clinic", "language", "visit_month", "rating"):
                    assert df.at[i, col] == df.at[hit, col], (df.at[i, "comment_id"], col)

    out = pd.DataFrame({
        "comment_id": df.comment_id,
        "themes": df.themes_list.map(";".join),
        "sentiment": df.sentiment,
        "duplicate_of": df.duplicate_of,
    })
    out.to_csv(outdir / "coded_comments.csv", index=False)

    u = df[df.duplicate_of == ""].copy()
    es = u[u.language == "es"]
    en = u[u.language == "en"]
    N, NES, NEN = len(u), len(es), len(en)

    # ---------------- themes.csv ----------------
    def has(frame, t):
        return frame.themes_list.map(lambda L: t in L)

    def has_neg(frame, t):
        return frame.theme_pol.map(lambda d: NEG in d.get(t, set()))

    rows = []
    for t in THEMES:
        rows.append({
            "theme": t,
            "overall_count": int(has(u, t).sum()),
            "overall_pct": round(100 * has(u, t).sum() / N, 1),
            "spanish_count": int(has(es, t).sum()),
            "spanish_pct": round(100 * has(es, t).sum() / NES, 1),
            "overall_negative_count": int(has_neg(u, t).sum()),
            "overall_negative_pct": round(100 * has_neg(u, t).sum() / N, 1),
            "spanish_negative_count": int(has_neg(es, t).sum()),
            "spanish_negative_pct": round(100 * has_neg(es, t).sum() / NES, 1),
        })
    themes_df = pd.DataFrame(rows).sort_values(["overall_count", "theme"], ascending=[False, True])
    themes_df.to_csv(outdir / "themes.csv", index=False)

    # ---------------- clinic_sentiment.csv ----------------
    cats = ["positive", "mixed", "negative", "neutral"]
    crows = []
    for clinic, g in list(u.groupby("clinic")) + [("All clinics", u)]:
        n = len(g)
        r = {"clinic": clinic, "unique_comments": n}
        for c in cats:
            r[c + "_count"] = int((g.sentiment == c).sum())
        for c in cats:
            r[c + "_pct"] = round(100 * (g.sentiment == c).sum() / n, 1)
        r["avg_rating"] = round(g.rating.mean(), 2)
        crows.append(r)
    cs = pd.DataFrame(crows)
    body = cs[cs.clinic != "All clinics"].sort_values(["negative_pct", "clinic"], ascending=[False, True])
    cs = pd.concat([body, cs[cs.clinic == "All clinics"]])
    cs.to_csv(outdir / "clinic_sentiment.csv", index=False)

    # ---------------- chart ----------------
    # matplotlib draws bottom-up: "All clinics" at the bottom, then least -> most negative,
    # so the most negative clinic ends up at the top.
    plot_df = pd.concat([cs[cs.clinic == "All clinics"], body.iloc[::-1]]).reset_index(drop=True)
    labels = [("%s  (n=%s)" % (c, format(n, ","))) for c, n in zip(plot_df.clinic, plot_df.unique_comments)]
    order = [("negative", "Negative", "#B2182B", "white"),
             ("mixed", "Mixed", "#F4A582", "black"),
             ("neutral", "Neutral", "#BDBDBD", "black"),
             ("positive", "Positive", "#2166AC", "white")]
    fig, ax = plt.subplots(figsize=(10.5, 7.2), dpi=150)
    ypos = list(range(len(plot_df)))
    # leave a visual gap between "All clinics" (bottom row) and the clinics
    ypos = [y + (0.6 if i > 0 else 0) for i, y in enumerate(ypos)]
    left = [0.0] * len(plot_df)
    for key, lab, color, tcolor in order:
        vals = plot_df[key + "_pct"].tolist()
        cnt = int(plot_df[key + "_count"].sum())
        legend_lab = lab if key != "neutral" or cnt else lab + " (none)"
        ax.barh(ypos, vals, left=left, color=color, edgecolor="white", height=0.72, label=legend_lab)
        for y, l, v in zip(ypos, left, vals):
            if v >= 6:
                ax.text(l + v / 2, y, "%.0f%%" % v, ha="center", va="center", fontsize=8.5, color=tcolor)
        left = [l + v for l, v in zip(left, vals)]
    ax.set_yticks(ypos)
    ax.set_yticklabels(labels, fontsize=9.5)
    for tick in ax.get_yticklabels():
        if tick.get_text().startswith("All clinics"):
            tick.set_fontweight("bold")
    ax.set_xlim(0, 100)
    ax.set_xlabel("Share of unique comments (%)")
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: "%d%%" % x))
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_title("Comment sentiment by clinic, 2026 family survey\n"
                 "Sorted by share of negative comments (most negative at top)", fontsize=12, loc="left")
    ax.legend(ncol=4, loc="upper center", bbox_to_anchor=(0.45, -0.09), frameon=False, fontsize=9)
    fig.text(0.01, 0.01, "Based on %s unique comments (%d repeat submissions from the same family removed). "
             "Sentiment coded from comment text; sarcasm coded by meaning." % (format(N, ","), len(df) - N),
             fontsize=7.5, color="#555555")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(outdir / "clinic_sentiment.png")
    plt.close(fig)

    # ---------------- stats for the write-up ----------------
    stats = {"rows": len(df), "unique": N, "duplicates": len(df) - N,
             "unique_es": NES, "unique_en": NEN, "dup_es": int((df.language == "es").sum() - NES),
             "contact_rows": int(df.contact.sum()), "contact_unique": int(u.contact.sum())}
    print(json.dumps(stats, indent=1))
    print("\nSentiment overall:", u.sentiment.value_counts().to_dict())
    print("Sentiment Spanish:", es.sentiment.value_counts().to_dict())
    print("Sentiment English:", en.sentiment.value_counts().to_dict())
    print("\nSentiment x rating (unique):")
    print(pd.crosstab(u.sentiment, u.rating))
    print("\nthemes.csv:")
    print(themes_df.to_string(index=False))
    print("\nclinic_sentiment.csv:")
    print(cs.to_string(index=False))

    print("\n=== negative mentions by theme: overall / es / en, mean rating ===")
    for t in THEMES[:-1]:
        m = has_neg(u, t)
        print("%-20s neg=%4d (%5.1f%%)  es=%4d (%5.1f%%)  en=%4d (%5.1f%%)  mean rating w/ neg=%.2f  w/o=%.2f  pos mentions=%d" % (
            t, m.sum(), 100 * m.mean(), has_neg(es, t).sum(), 100 * has_neg(es, t).mean(),
            has_neg(en, t).sum(), 100 * has_neg(en, t).mean(),
            u[m].rating.mean(), u[~m].rating.mean(),
            u.theme_pol.map(lambda d: POS in d.get(t, set())).sum()))

    print("\n=== negative sub-issues (unique comments; overall / es) ===")
    sub_rows = []
    for t in THEMES[:-1]:
        cnt, cnt_es = Counter(), Counter()
        for _, r in u.iterrows():
            seen = {s for (tt, pol, s) in r.subs if tt == t and pol == NEG}
            for s in seen:
                cnt[s] += 1
                if r.language == "es":
                    cnt_es[s] += 1
        for s, c in cnt.most_common():
            print("  %-20s %-32s %4d  es=%d" % (t, s, c, cnt_es[s]))

    print("\n=== top negative themes per clinic (share of clinic's unique comments) ===")
    for clinic, g in u.groupby("clinic"):
        shares = sorted(((has_neg(g, t).mean() * 100, t) for t in THEMES[:-1]), reverse=True)[:3]
        print("  %-24s n=%3d  " % (clinic, len(g)) + "  ".join("%s %.1f%%" % (t, s) for s, t in shares))

    print("\n=== negative wait_time / scheduling / language / communication share by clinic ===")
    for t in ["wait_time", "scheduling_access", "communication", "language_access"]:
        sh = u.groupby("clinic").apply(lambda g: round(100 * has_neg(g, t).mean(), 1), include_groups=False)
        print("  ", t, "min %.1f max %.1f" % (sh.min(), sh.max()), sh.sort_values(ascending=False).head(4).to_dict())

    print("\n=== Spanish comments by clinic (unique) ===")
    print(es.clinic.value_counts().to_dict())

    # any negative theme
    anyneg = u.theme_pol.map(lambda d: any(NEG in v for v in d.values()))
    print("\nunique comments with any negative point: %d (%.1f%%)" % (anyneg.sum(), 100 * anyneg.mean()))
    print("Spanish with any negative point: %d (%.1f%%)" % (anyneg[u.language == 'es'].sum(), 100 * anyneg[u.language == 'es'].mean()))

    print("English with any negative point: %d (%.1f%%)" % (anyneg[u.language == 'en'].sum(), 100 * anyneg[u.language == 'en'].mean()))
    print("share of comments with any negative point that mention each theme negatively:")
    for t in ["wait_time", "scheduling_access", "communication", "language_access"]:
        print("   %-18s %.1f%%" % (t, 100 * has_neg(u[anyneg], t).mean()))

    # ---- wait to be seen: durations stated by families (per sentence) ----
    def wait_minutes(s):
        m = re.match(r"(?:we waited (\d+) hours past|wonderful experience waiting (\d+) hours|great, only a (\d+)-hour wait|esperamos (\d+) horas despues)", s)
        if m:
            return 60 * int(next(x for x in m.groups() if x))
        m = re.match(r"our appointment was at (\d+)(?::(\d+))? and we saw the doctor at (?:(\d+)(?::(\d+))?|(noon))", s)
        if m:
            start = int(m.group(1)) * 60 + int(m.group(2) or 0)
            end = 12 * 60 if m.group(5) else int(m.group(3)) * 60 + int(m.group(4) or 0)
            return end - start
        m = re.match(r"(?:the wait in the lobby was|fantastic, we only waited|la espera fue de) (\d+) minut", s)
        if m:
            return int(m.group(1))
        if s.startswith("sat in the exam room for over an hour"):
            return 61
        return None
    seen_neg = u[u.subs.map(lambda L: any(t == "wait_time" and p == NEG and s == "wait_to_be_seen" for t, p, s in L))]
    durs = []
    for _, r in seen_neg.iterrows():
        ms = [x for x in (wait_minutes(s) for s in r.sents) if x]
        durs.append(max(ms) if ms else None)
    known = [d for d in durs if d]
    print("\nwait-to-be-seen complaints: %d; stating a length: %d; >=60 min: %d; >=120 min: %d; max %d min" % (
        len(durs), len(known), sum(d >= 60 for d in known), sum(d >= 120 for d in known), max(known)))
    hrs_past = u.sents.map(lambda ss: any(re.match(r"we waited \d+ hours past our appointment time and nobody told us why", s) for s in ss))
    print("'waited N hours past appointment and nobody told us why':", int(hrs_past.sum()))
    def first_num(pattern):
        vals = []
        for ss in u.sents:
            for s in ss:
                m = re.match(pattern, s)
                if m:
                    vals.append(int(m.group(1)))
        return (len(vals), min(vals), max(vals)) if vals else (0, None, None)
    print("lab wait (n, min, max minutes):", first_num(r"the lab wait was (\d+) minutes"))
    print("pharmacy line (n, min, max minutes):", first_num(r"pharmacy line took forever, (\d+) minutes"))
    print("on hold to schedule EN (n,min,max):", first_num(r"i was on hold for (\d+) minutes"),
          " ES:", first_num(r"estuve en espera (\d+) minutos"))
    print("first available weeks EN:", first_num(r"the first available appointment was (\d+) weeks"),
          " sarcastic:", first_num(r"oh good, another (\d+)-week"), " ES:", first_num(r"la primera cita disponible era en (\d+) semanas"))
    print("referral weeks:", first_num(r"it took (\d+) weeks to get the referral"))
    print("calls not returned weeks:", first_num(r"so nice that nobody returned my calls for (\d+) weeks"))
    print("phone interpreter wait minutes:", first_num(r"esperamos (\d+) minutos por un interprete"))

    # ---- per-template counts inside the sub-issues we cite (unique comments) ----
    def n_with(pattern, frame=u):
        rx = re.compile("^" + pattern + "$")
        return int(frame.sents.map(lambda ss: any(rx.match(s) for s in ss)).sum())
    print("\ncited template counts (unique comments):")
    for lab, p in [("on hold to schedule (en+es)", r"(i was on hold for \d+ minutes trying to schedule|estuve en espera \d+ minutos para hacer una cita)"),
                   ("nobody called back to reschedule", r"nobody called back to reschedule"),
                   ("calls not returned for weeks", r"so nice that nobody returned my calls for \d+ weeks"),
                   ("no interpreter (en+es)", r"(no habia interprete y no entendimos las instrucciones|there was no interpreter and my wife does not speak english well)"),
                   ("no interpreter -> did not understand instructions (es)", r"no habia interprete y no entendimos las instrucciones"),
                   ("child used as interpreter", r"tuve que usar a mi hija de interprete, no deberia ser asi"),
                   ("papers only in English (en+es)", r"(los papeles estaban solo en ingles|the papers were only in english)"),
                   ("phone interpreter wait", r"esperamos \d+ minutos por un interprete por telefono"),
                   ("video interpreter dropped", r"el interprete por video se corto varias veces"),
                   ("served in Spanish (positive)", r"nos dieron todo en espanol, gracias"),
                   ("interpreter praised (positive, en+es)", r"(the interpreter was very helpful|el interprete fue excelente y muy paciente)")]:
        print("   %-55s %d" % (lab, n_with(p)))

    # ---- theme rank by clinic ----
    print("\nrank of each theme (by negative share) within each clinic:")
    for t in ["wait_time", "scheduling_access", "communication", "language_access"]:
        ranks = []
        for clinic, g in u.groupby("clinic"):
            shares = sorted(((has_neg(g, x).mean(), x) for x in THEMES[:-1]), reverse=True)
            ranks.append([x for _, x in shares].index(t) + 1)
        print("   %-18s #1 in %d clinics, top-2 in %d, top-3 in %d" % (t, ranks.count(1), sum(r <= 2 for r in ranks), sum(r <= 3 for r in ranks)))
    print("clinics with >=1 Spanish language-access complaint:",
          int(es.groupby("clinic").apply(lambda g: has_neg(g, "language_access").any(), include_groups=False).sum()), "of", u.clinic.nunique())
    uc = u.clinic.str.startswith("Urgent Care")
    for t in ["wait_time", "scheduling_access", "communication"]:
        m = has_neg(u, t)
        print("   urgent cares' share of %s complaints: %d/%d = %.1f%% (urgent cares = %.1f%% of comments)" % (
            t, (m & uc).sum(), m.sum(), 100 * (m & uc).sum() / m.sum(), 100 * uc.mean()))

    # ---- Spanish families: overlap of communication and language complaints ----
    lang_neg_es = has_neg(es, "language_access")
    comm_neg_es = has_neg(es, "communication")
    print("\nSpanish: language neg %d, communication neg %d, both %d, either %d (%.1f%%)" % (
        lang_neg_es.sum(), comm_neg_es.sum(), (lang_neg_es & comm_neg_es).sum(), (lang_neg_es | comm_neg_es).sum(),
        100 * (lang_neg_es | comm_neg_es).mean()))
    print("Spanish negative-only share %.1f%% vs English %.1f%%" % (100 * (es.sentiment == "negative").mean(), 100 * (en.sentiment == "negative").mean()))
    print("mean rating Spanish %.2f vs English %.2f" % (es.rating.mean(), en.rating.mean()))
    print("monthly negative wait_time share:",
          u.groupby("visit_month").apply(lambda g: round(100 * has_neg(g, "wait_time").mean(), 1), include_groups=False).to_dict())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ".")
