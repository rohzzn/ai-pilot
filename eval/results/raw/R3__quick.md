I'll check the current MeSH headings before I build the search string.

# Literature search plan: mHealth tools and HbA1c in teenagers with type 1 diabetes

## 1. PICO

| Element | Definition |
|---|---|
| **P (Population)** | Adolescents aged about 10–19 with type 1 diabetes |
| **I (Intervention)** | Mobile health tools: smartphone apps, text messaging, or phone-based self-management, monitoring or coaching |
| **C (Comparison)** | Usual care: standard clinic follow-up with no mobile health tool, or a waitlist |
| **O (Outcome)** | **Primary:** change in HbA1c. **Possible secondary outcomes:** how often patients check their blood sugar, hypoglycemia episodes, quality of life, adherence, and engagement |

**Question:** In adolescents with type 1 diabetes, do mobile health tools lower HbA1c more than usual care?

## 2. PubMed search string

Run each concept as its own line in PubMed Advanced Search, then combine them. This makes the search easier to check and adjust.

**#1 Type 1 diabetes**
```
"Diabetes Mellitus, Type 1"[Mesh] OR "type 1 diabetes"[tiab] OR "type 1 diabetic*"[tiab] OR T1D[tiab] OR T1DM[tiab] OR "insulin dependent diabetes"[tiab] OR IDDM[tiab] OR "juvenile diabetes"[tiab]
```

**#2 Adolescents**
```
"Adolescent"[Mesh] OR adolescen*[tiab] OR teen*[tiab] OR youth*[tiab] OR "young people"[tiab] OR pediatric*[tiab] OR paediatric*[tiab] OR child*[tiab]
```

**#3 Mobile health tools**
```
"Mobile Applications"[Mesh] OR "Telemedicine"[Mesh] OR "Cell Phone"[Mesh] OR "Text Messaging"[Mesh] OR "mobile app*"[tiab] OR smartphone*[tiab] OR "smart phone*"[tiab] OR "mobile health"[tiab] OR mHealth[tiab] OR "m-health"[tiab] OR "mobile phone*"[tiab] OR "cell phone*"[tiab] OR "text messag*"[tiab] OR SMS[tiab] OR "digital health"[tiab] OR telehealth[tiab]
```

**#4 HbA1c**
```
"Glycated Hemoglobin"[Mesh] OR HbA1c[tiab] OR "Hb A1c"[tiab] OR A1c[tiab] OR "glycated hemoglobin"[tiab] OR "glycated haemoglobin"[tiab] OR "glycosylated hemoglobin"[tiab] OR "glycosylated haemoglobin"[tiab] OR "hemoglobin A1c"[tiab] OR "haemoglobin A1c"[tiab] OR "glycemic control"[tiab] OR "glycaemic control"[tiab]
```

**#5 Trials filter (optional)**
This is the Cochrane filter for finding randomized trials in PubMed.
```
randomized controlled trial[pt] OR controlled clinical trial[pt] OR randomized[tiab] OR placebo[tiab] OR randomly[tiab] OR trial[tiab] OR groups[tiab]) NOT (animals[mh] NOT humans[mh]
```

**Final search:** `#1 AND #2 AND #3 AND #4 AND #5`

Notes on the search:
- **Check two MeSH headings in the MeSH Database before you run it.** I couldn't confirm their current names:
  - The HbA1c heading used to be "Glycated Hemoglobin A." Use whichever name is current. The free-text HbA1c terms will catch most papers either way.
  - "Mobile Applications" should exist, but check it too.
- **Why the comparison isn't searched:** "usual care" is described too many different ways to search well. You'll apply it when screening.
- **Why `child*` is included:** many trials enroll ages 8–18 and don't use the word "adolescent." Leaving it in catches those trials, but you'll have more to screen. Remove it if you get too many results.
- **"Telemedicine" is a broad heading.** It also covers video visits. Keep it to find everything, or remove it if results are too noisy.
- **Date limit to consider:** starting in 2008, around when app stores launched, cuts out older pager and PDA studies.

## 3. Eligibility criteria

**Inclusion**
1. **Population:** People with type 1 diabetes aged about 10–19. Mixed-age studies count if the mean age falls in that range or adolescent results are reported separately.
2. **Intervention, comparison and design:** A mobile health tool (app, text messages, or phone-based self-management) compared with usual care or a waitlist, in a randomized or controlled trial.
3. **Outcome:** HbA1c measured at baseline and again at least 3 months later. HbA1c reflects about 3 months of blood sugar, so shorter follow-up can't show a real change.

**Exclusion**
1. **Other diabetes types:** Studies of type 2 or gestational diabetes, or mixed groups that don't report type 1 adolescents separately.
2. **Mobile tool's effect can't be separated out:** For example, trials of CGM, insulin pumps or closed-loop hardware, or packages where the phone part's effect can't be isolated. Also excluded: trials comparing two digital tools with no usual-care group.
3. **Wrong type of publication:** Reviews, editorials, protocols without results, feasibility or usability studies with no comparison group, and conference abstracts without enough data on HbA1c.