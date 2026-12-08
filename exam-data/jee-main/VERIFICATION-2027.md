# JEE (Main) 2027 Paper 1 — syllabus verification

**Master reference:** NTA, "Syllabus for JEE (Main) - 2027", Paper 1 (B.E./B.Tech.) — Mathematics, Physics and Chemistry.
PDF uploaded 24 Oct 2026, linked from jeemain.nta.nic.in → Information → Syllabus:
https://cdnbbsr.s3waas.gov.in/s3f8e59f4b2fe7c5705bf878bbd494ccdf/uploads/2026/10/20261024683680768.pdf

**Checked:** 8 Dec 2026, unit by unit, by reading the PDF text and comparing each unit's named items with `syllabus-2027.json`.

| Subject | Units in PDF | Units in database | Result |
|---|---|---|---|
| Physics | 20 | 20 | All units match |
| Chemistry | 20 (Physical 1–8, Inorganic 9–12, Organic 13–20) | 20 | All units match |
| Mathematics | 14 | 14 | All units match |

Database totals: 54 units · 169 topics · 606 subtopics. Every topic is mapped to an NCERT (2023 rationalised) chapter, or to the
Laboratory Manual (Physics Unit 20, Chemistry Unit 20), or to the pre-2023 NCERT p-Block chapters (Chemistry Unit 10, not in the current books).

## Corrections made during verification
1. **Physics Unit 2 (Kinematics):** the 2027 PDF does not name scalars/vectors, vector addition, products, unit vector or resolution. Removed from Unit 2. Vectors remain in Mathematics Unit 12.
2. **Chemistry Unit 19 (Biomolecules):** added *Enzymes*, which the PDF names under proteins.

## Items to check by eye in the PDF
- **Mathematics Unit 8:** the list of standard integral forms after "Evaluation of simple integrals of the type" is an image or formula that does not survive text extraction. The database lists the forms printed in the NTA 2024–26 syllabus (NTA reports no change for 2027).
- **Mathematics Unit 9:** the formula dy/dx + p(x)y = q(x) is also garbled in the text layer; the wording around it matches.

## Confirmed NOT in the 2027 syllabus (kept only as labels for old PYQs)
- **Mathematics:** mathematical induction, mathematical reasoning, heights and distances, equation of a plane, scalar triple product, arithmetico-geometric series, matrix inverse by elementary transformations.
- **Physics:** communication systems, transistors, Earth's magnetism.
- **Chemistry:** states of matter / gas laws, solid state, surface chemistry, hydrogen, s-block as a separate unit, isolation of metals, environmental chemistry as a separate unit, polymers, chemistry in everyday life.

## Changing the syllabus later
`versions.json` names the active version. For a new NTA syllabus, copy `library-src/jee-src/syllabus_2027.py` to `syllabus_<year>.py`, edit the units, run it, add the version to `versions.json` and switch `active`. Question IDs are tied to unit/topic IDs, so old questions stay linked.
