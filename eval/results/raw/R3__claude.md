## PICO

| Element | Definition |
|---|---|
| **P** | Adolescents (about 13–19 years) with type 1 diabetes |
| **I** | Smartphone apps or other mobile health tools (text messaging, app-based coaching, mobile telemonitoring) |
| **C** | Usual care (standard clinic-based diabetes management) |
| **O** | Change in HbA1c (primary outcome) |

## PubMed search string

```
("Diabetes Mellitus, Type 1"[Mesh] OR "type 1 diabetes"[tiab] OR T1D[tiab] OR T1DM[tiab])
AND
("Adolescent"[Mesh] OR adolescen*[tiab] OR teen*[tiab] OR youth*[tiab] OR "young people"[tiab])
AND
("Mobile Applications"[Mesh] OR "Telemedicine"[Mesh] OR "Cell Phone"[Mesh] OR "Smartphone"[Mesh] OR "Text Messaging"[Mesh] OR mHealth[tiab] OR "mobile health"[tiab] OR app[tiab] OR apps[tiab] OR smartphone*[tiab] OR "mobile phone*"[tiab] OR "text messag*"[tiab] OR "digital health"[tiab])
AND
("Glycated Hemoglobin"[Mesh] OR "Glycemic Control"[Mesh] OR HbA1c[tiab] OR A1c[tiab] OR "glycated hemoglobin"[tiab] OR "glycemic control"[tiab] OR "glycaemic control"[tiab])
```

- **Comparator:** it is left out on purpose, because "usual care" is inconsistently indexed and searching for it loses relevant trials.
- **Too many results:** add `AND (randomized controlled trial[pt] OR randomized[tiab] OR randomised[tiab])`.
- **Too few results:** drop the outcome block and screen for HbA1c by hand.
- **Check before running:** I wrote the MeSH headings from memory, so confirm each in the MeSH Database. The HbA1c heading was renamed from "Glycated Hemoglobin A" in recent years.

## Inclusion criteria

1. Participants are adolescents with type 1 diabetes, or the study reports separate results for this age group.
2. The intervention is delivered mainly through a mobile device (app, text messaging or other mobile health tool) and is compared with usual care.
3. The study is a randomized or controlled trial reporting HbA1c with at least 3 months of follow-up.

## Exclusion criteria

1. The population has type 2, gestational or mixed diabetes, or mixes adults and children, without separate data for adolescents with type 1.
2. The intervention is a device alone (glucose monitor, pump or closed-loop system) with no mobile health component, or is web-only or voice-call-only.
3. The publication is a non-comparative study, protocol, conference abstract, review or editorial.