# Reference questions and relevance criteria

## Status and protocol

This is a constructed, in-corpus pilot reference set for the included 2026–2027 Grainger Computer Science BS collection. The 25 questions and all 1,450 question–passage labels were fixed from the 58 passage texts before viewing or running either ranker for these questions. Neither ranking scores nor rank positions were used to choose questions or assign labels. No ranker parameters were tuned on these questions.

The labels are **provisional source-derived references, pending team review**. They are not an independently collected human-judged gold standard, a user study, or a test of unseen university documents. Do not describe the pilot as completion of an independently manually judged evaluation. Team reviewers should inspect the expected answers, passage identifiers, and each criterion before accepting or revising the labels. A label revision must be versioned and both systems rerun.

Every question is paired with every passage: relevance is 1 only when the passage itself supplies the full requested fact(s), and otherwise 0. Mere course-name matches and topical mentions are not sufficient. For conjunction questions the listed conditions must all be present. All 1,450 pairs have explicit labels; no missing label is silently treated as nonrelevant. Evidence support is a separate label: `yes` supplies the full requested answer, `partial` supplies a requested subset or a narrower applicable condition, and `no` does not supply requested information. The 53 positive-relevance labels have support `yes`. Eleven pairs have relevance 0 and support `partial`: ten Q09 passages containing the CS 598 special-topics permission case, and the Q25 general-education passage beginning the third-semester requirement without stating high-school equivalence. Partial support does not count as relevant in Precision@5 or MRR. Source applicability, headings and catalog year were checked; course descriptions do not independently establish degree requirements.

All questions are `eval`; there is no development split because this pilot does not tune or select model parameters. Questions were selected to cover degree requirements and exceptions, CS courses, MATH courses, and writing/language policies. They are natural-language paraphrases of facts already available in the included collection, not a random sample of student questions. Every question has at least one answer-bearing passage; unanswerable and out-of-scope questions are not measured.

## Frozen input identifiers

- Retrieval code baseline: `f7e683b91fd685fbb0527281479fbf1404379466`.
- Corpus: 31 records from four official catalog sources, 58 passages using the existing 150-word splitter.
- Corpus SHA-256: `f6faa284804700d25a5d695bc2e0468e4ac4d90d0660af20f82be813a17a06eb`.
- `questions.csv` SHA-256: `cd0cf43eb4a0a0c713646727e9c31869c93d2406c7d521fba57ea7a9adfed1b3`.
- `judgments.csv` SHA-256: `b57de75a3b30f5056163f82295491843de1e7a3a702c767917d15555ea382188`.
- `src/illiniinfo/preprocessing.py` SHA-256: `1ea4a672a64e9e8ddd20ac7e8dc0a1a66e92521e489c61948a202d9598eaecb4`.

## Questions, criteria, and expected support

### Q01: How many total credit hours do I need to graduate with the Grainger CS BS?

**Expected information:** 128 hours. The graduation and free-elective passages both state this total.

**Positive-label criterion:** States the minimum total degree hours as 128.

**Relevant passages:** `UIUC-CSBS-001-2026-2027-graduation-p001`, `UIUC-CSBS-001-2026-2027-free-electives-p001`.

**Other passages:** Does not state the minimum total degree hours.

### Q02: What is the minimum technical GPA for CS, and which subjects are included?

**Expected information:** Minimum Technical GPA is 2.0; TGPA applies to CS and Math courses.

**Positive-label criterion:** States a 2.0 technical GPA and identifies CS and Math courses.

**Relevant passages:** `UIUC-CSBS-001-2026-2027-graduation-p001`.

**Other passages:** Does not state the technical GPA threshold and covered subjects.

### Q03: How many upper-division hours are required for graduation?

**Expected information:** At least 40 hours, generally at the 300- or 400-level.

**Positive-label criterion:** States the minimum 40 hours of upper-division coursework.

**Relevant passages:** `UIUC-CSBS-001-2026-2027-graduation-p001`.

**Other passages:** Does not state the upper-division graduation-hour requirement.

### Q04: Can I substitute MATH 220 for MATH 221, and how many of its five hours count toward the CS degree?

**Expected information:** MATH 220 may replace MATH 221; four of its five credit hours count toward the degree.

**Positive-label criterion:** Explicitly allows the substitution and says four of five hours count.

**Relevant passages:** `UIUC-CSBS-001-2026-2027-math-science-p001`.

**Other passages:** Does not establish both the degree substitution and countable hours.

### Q05: Which linear algebra courses can satisfy the foundational mathematics requirement?

**Expected information:** MATH 257, or MATH 415, or MATH 416. A course description alone does not establish degree approval.

**Positive-label criterion:** Lists MATH 257, MATH 415, and MATH 416 as alternatives in the degree requirement.

**Relevant passages:** `UIUC-CSBS-001-2026-2027-math-science-p001`.

**Other passages:** Does not list the degree-approved linear algebra alternatives.

### Q06: If I use ASTR 121 as my science elective, can other 100-level astronomy classes also count as free electives?

**Expected information:** No credit for another 100-level ASTR course as a free elective after selecting ASTR 121, 122, or 150; the passage also states a four-hour 100-level ASTR maximum.

**Positive-label criterion:** States the restriction on other 100-level ASTR courses after selecting ASTR 121, 122, or 150.

**Relevant passages:** `UIUC-CSBS-001-2026-2027-math-science-p002`.

**Other passages:** Does not state the ASTR science-elective/free-elective restriction.

### Q07: What is the minimum number of advanced electives and their combined credit hours?

**Expected information:** At least two courses comprising at least six credit hours, taken for a letter grade and distinct from technical electives.

**Positive-label criterion:** States at least two advanced elective courses totaling at least six credit hours.

**Relevant passages:** `UIUC-CSBS-001-2026-2027-advanced-electives-p001`.

**Other passages:** Does not state the advanced-elective course and credit minimums.

### Q08: How many additional technical electives and technical-elective hours does the CS degree require?

**Expected information:** At least six additional technical electives and eighteen cumulative credit hours. Ten passages repeat this rule and all are relevant.

**Positive-label criterion:** States at least six additional technical electives totaling at least eighteen hours.

**Relevant passages:** `UIUC-CSBS-001-2026-2027-technical-elective-rules-p001`, `UIUC-CSBS-001-2026-2027-team-project-p001`, `UIUC-CSBS-001-2026-2027-focus-01-p001`, `UIUC-CSBS-001-2026-2027-focus-02-p001`, `UIUC-CSBS-001-2026-2027-focus-03-p001`, `UIUC-CSBS-001-2026-2027-focus-04-p001`, `UIUC-CSBS-001-2026-2027-focus-05-p001`, `UIUC-CSBS-001-2026-2027-focus-06-p001`, `UIUC-CSBS-001-2026-2027-focus-07-p001`, `UIUC-CSBS-001-2026-2027-focus-08-p001`.

**Other passages:** Does not state both technical-elective minimums.

### Q09: Can a 500-level CS course count as a technical elective, or do I need permission?

**Expected information:** Yes, only with special permission from the CS Academic Office. All ten copies of the rule are relevant.

**Positive-label criterion:** Explicitly permits CS 500-level technical electives only with CS Academic Office permission.

**Relevant passages:** `UIUC-CSBS-001-2026-2027-technical-elective-rules-p001`, `UIUC-CSBS-001-2026-2027-team-project-p001`, `UIUC-CSBS-001-2026-2027-focus-01-p001`, `UIUC-CSBS-001-2026-2027-focus-02-p001`, `UIUC-CSBS-001-2026-2027-focus-03-p001`, `UIUC-CSBS-001-2026-2027-focus-04-p001`, `UIUC-CSBS-001-2026-2027-focus-05-p001`, `UIUC-CSBS-001-2026-2027-focus-06-p001`, `UIUC-CSBS-001-2026-2027-focus-07-p001`, `UIUC-CSBS-001-2026-2027-focus-08-p001`.

**Other passages:** Does not state the permission condition for CS 500-level technical electives.

**Partial support (relevance remains 0):** `UIUC-CSBS-001-2026-2027-technical-elective-rules-p002`, `UIUC-CSBS-001-2026-2027-team-project-p002`, `UIUC-CSBS-001-2026-2027-focus-01-p002`, `UIUC-CSBS-001-2026-2027-focus-02-p002`, `UIUC-CSBS-001-2026-2027-focus-03-p002`, `UIUC-CSBS-001-2026-2027-focus-04-p002`, `UIUC-CSBS-001-2026-2027-focus-05-p002`, `UIUC-CSBS-001-2026-2027-focus-06-p002`, `UIUC-CSBS-001-2026-2027-focus-07-p002`, `UIUC-CSBS-001-2026-2027-focus-08-p002`. Supplies the narrower CS 598 special-topics focus-area permission condition, but not the general CS 500-level technical-elective rule.

### Q10: How many technical electives must share one focus area, and can the team-project course be one of them?

**Expected information:** At least three courses from a single focus area; the team-project course may be one of them. Ten passages repeat this rule.

**Positive-label criterion:** States at least three courses from one focus area and allows the team-project course to count.

**Relevant passages:** `UIUC-CSBS-001-2026-2027-technical-elective-rules-p002`, `UIUC-CSBS-001-2026-2027-team-project-p002`, `UIUC-CSBS-001-2026-2027-focus-01-p002`, `UIUC-CSBS-001-2026-2027-focus-02-p002`, `UIUC-CSBS-001-2026-2027-focus-03-p002`, `UIUC-CSBS-001-2026-2027-focus-04-p002`, `UIUC-CSBS-001-2026-2027-focus-05-p002`, `UIUC-CSBS-001-2026-2027-focus-06-p002`, `UIUC-CSBS-001-2026-2027-focus-07-p002`, `UIUC-CSBS-001-2026-2027-focus-08-p002`.

**Other passages:** Does not state both the focus-area count and the team-project allowance.

### Q11: Does CS 425 meet the team-project requirement if I take the three-hour section?

**Expected information:** No. The team-project list specifies CS 425 in the four-hour section only. Generic focus-area listings of CS 425 do not establish this condition.

**Positive-label criterion:** The team-project list explicitly restricts CS 425 to the four-hour section.

**Relevant passages:** `UIUC-CSBS-001-2026-2027-team-project-p002`.

**Other passages:** Does not state the CS 425 section-hour restriction for the team-project requirement.

### Q12: Is CS 410 included in the Intelligence and Big Data focus area?

**Expected information:** Yes. CS 410 Text Information Systems is listed under Intelligence and Big Data.

**Positive-label criterion:** Lists CS 410 under Intelligence and Big Data.

**Relevant passages:** `UIUC-CSBS-001-2026-2027-focus-03-p002`.

**Other passages:** Does not place CS 410 in that focus area.

### Q13: Is CS 100 orientation mandatory, or is it optional?

**Expected information:** CS 100 is highly recommended but optional; its one credit counts toward free electives. ENG 100 is a separate listed requirement.

**Positive-label criterion:** Explicitly describes CS 100 as highly recommended and optional.

**Relevant passages:** `UIUC-CSBS-001-2026-2027-orientation-p001`.

**Other passages:** Does not state whether CS 100 is optional.

### Q14: Which courses satisfy the prerequisites for CS 225?

**Expected information:** CS 126 or CS 128 or ECE 220; plus one of CS 173, CS 413, MATH 213, MATH 314, MATH 347, MATH 412, or MATH 413.

**Positive-label criterion:** Provides the CS 225 prerequisite alternatives for both programming and discrete mathematics.

**Relevant passages:** `UIUC-CS-002-2026-2027-CS225-p001`.

**Other passages:** Does not state prerequisites for CS 225 itself.

### Q15: What must I complete before taking CS 374?

**Expected information:** One of CS 173 or MATH 213, and CS 225.

**Positive-label criterion:** States CS 374 prerequisites: one of CS 173 or MATH 213, plus CS 225.

**Relevant passages:** `UIUC-CS-002-2026-2027-CS374-p001`.

**Other passages:** Does not state prerequisites for CS 374 itself.

### Q16: May I take CS 222 while I am enrolled in CS 225, and what other prerequisite applies?

**Expected information:** Yes: CS 128 is required, with credit or concurrent registration in CS 225. The course is restricted to CS undergraduate majors.

**Positive-label criterion:** Allows credit or concurrent registration in CS 225 and also requires CS 128.

**Relevant passages:** `UIUC-CS-002-2026-2027-CS222-p001`.

**Other passages:** Does not state CS 222 concurrent-registration and prerequisite conditions.

### Q17: Can I receive graduation credit for both CS 173 and MATH 213?

**Expected information:** No. The CS 173 description says credit is not given for both courses.

**Positive-label criterion:** Explicitly denies credit for both CS 173 and MATH 213.

**Relevant passages:** `UIUC-CS-002-2026-2027-CS173-p001`.

**Other passages:** Does not state the CS 173/MATH 213 duplicate-credit restriction.

### Q18: What topics does CS 410 cover?

**Expected information:** Text analysis, retrieval models, categorization, filtering, clustering, retrieval-system design and web information management. Listing the course in a focus area is insufficient.

**Positive-label criterion:** Describes CS 410 topics, including text analysis and retrieval models.

**Relevant passages:** `UIUC-CS-002-2026-2027-CS410-p001`.

**Other passages:** Does not describe the content of CS 410 itself.

### Q19: What mathematics background is needed for CS 124?

**Expected information:** Three years of high-school mathematics or MATH 112.

**Positive-label criterion:** States three years of high-school mathematics or MATH 112 for CS 124.

**Relevant passages:** `UIUC-CS-002-2026-2027-CS124-p001`.

**Other passages:** Does not state the mathematics prerequisite for CS 124.

### Q20: Which calculus course is required before MATH 231?

**Expected information:** MATH 220 or MATH 221.

**Positive-label criterion:** States MATH 220 or MATH 221 as the MATH 231 prerequisite.

**Relevant passages:** `UIUC-MATH-003-2026-2027-MATH231-p001`.

**Other passages:** Does not state the prerequisite for MATH 231 itself.

### Q21: What is the prerequisite for MATH 241?

**Expected information:** MATH 231.

**Positive-label criterion:** States MATH 231 as the MATH 241 prerequisite.

**Relevant passages:** `UIUC-MATH-003-2026-2027-MATH241-p001`.

**Other passages:** Does not state the prerequisite for MATH 241 itself.

### Q22: What calculus and programming preparation do I need for MATH 257?

**Expected information:** MATH 220 or MATH 221; and CS 101 or equivalent programming experience.

**Positive-label criterion:** States MATH 220 or MATH 221, plus CS 101 or equivalent programming experience.

**Relevant passages:** `UIUC-MATH-003-2026-2027-MATH257-p001`.

**Other passages:** Does not state the calculus and programming prerequisites for MATH 257.

### Q23: Which Rhetoric or Communication courses can satisfy Composition I?

**Expected information:** RHET 105; or RHET 101 and 102; or CMN 111 and 112. The question concerns the standard coursework routes described in this passage, not every placement-dependent exception.

**Positive-label criterion:** Lists the Rhetoric and Communication coursework routes for Composition I.

**Relevant passages:** `UIUC-GENED-004-2026-2027-undergraduate-writing-p001`.

**Other passages:** Does not list the Composition I coursework pathways.

### Q24: After an EPT placement into ESL, which courses satisfy the written communication requirement?

**Expected information:** The ESL 111 and 112 sequence, or ESL 115. ESL 110 may additionally be required for pronunciation. The EPT/ESL-placement condition must be preserved.

**Positive-label criterion:** States ESL 111 and 112, or ESL 115, for students mandated to take EPT and assigned ESL placement.

**Relevant passages:** `UIUC-GENED-004-2026-2027-undergraduate-writing-p002`.

**Other passages:** Does not state the EPT/ESL-placement coursework routes.

### Q25: Can three years of a high-school language satisfy the language requirement for Grainger CS?

**Expected information:** Yes: successful completion of the third high-school year of a language other than English is one campus route. The separate fourth-level LAS/Gies exceptions are not the Grainger CS rule.

**Positive-label criterion:** Explicitly accepts successful completion of the third high-school year of a language other than English under the campus third-level requirement.

**Relevant passages:** `UIUC-GENED-004-2026-2027-language-p001`.

**Other passages:** Does not state the third-year high-school-language completion route for the campus requirement.

**Partial support (relevance remains 0):** `UIUC-CSBS-001-2026-2027-gened-p001`. Begins the degree language requirement at the third-semester level, but does not state the high-school third-year equivalence.

## Interpretation limits

- Small source-conditioned pilot: query construction from the corpus can favor the vocabulary and coverage of the collection. Results do not estimate performance for arbitrary student questions, other degrees, or other catalog years.
- Binary relevance is answer-bearing evidence, not topical similarity. A relevant passage does not guarantee that an entire multi-part requirement or all policy exceptions fit within the displayed chunk.
- Technical-elective rules are copied into multiple collected sections. All answer-bearing copies are labeled relevant. Their repetition can improve passage-level precision for those questions; this evaluation does not deduplicate equivalent evidence or measure evidence diversity.
- Many questions have only one relevant passage. With a fixed denominator of five, their maximum possible Precision@5 is 0.2 even when the answer is ranked first. MRR should be interpreted alongside Precision@5 and relevant-passage counts; do not compare these values to unrelated benchmarks.
- The reference labels are provisional and subject to reviewer disagreement. Any quantitative results are conditional on this exact label set and are not proof of independently assessed relevance or completeness of university advising information.
