# Final submission — requirement/evidence matrix

The user's final submission statement requires the publication materials below.
CourseProject.pdf separately defines the full engineering contract. Artifact
presence and engineering completion are evaluated independently.

## Publication materials

| Requirement / authority | Delivered evidence |
| --- | --- |
| IEEE-format LaTeX paper / user submission list | IEEEtran conference source and three-page PDF |
| Final poster / user submission list | One A1 landscape LaTeX poster and vector PDF; A1 is a documented design choice |
| Integrated final report / user and CourseProject | Eight-page PDF, complete lifecycle, units/model/ingestion/quality/matching/methods/results/limitations/lessons |
| Slides for no more than ten minutes / user | Ten slides, four analytical perspectives, 570-second allocation; actual rehearsal timing is not claimed |
| Complete repository / both | Prior workshops/code/SQL/fixtures retained; final materials on an independent branch; no automatic final release |
| English documentation / both | English paper/report/poster/slides; private bilingual practice kept outside Git |
| No compressed submission / persistent user constraint | Direct PDF/PPTX files; no ZIP in the final manifest |

## Engineering capabilities in the recorded implementation

| CourseProject capability | Evidence and boundary |
| --- | --- |
| Historical ingestion from two sources and five years | NOAA/GHCN registered inputs; 19,039 unique records; demonstrated 2021–2025 station scope rather than the full 2010–2025 target |
| Canonical normalization, revisions, quarantine and audit | Executed SQL 001–005, dictionary and source mappings; exact saved-run counters |
| Two incremental products, identity and watermarks | NWS alerts/KOKC observation replay, new/changed/unchanged handling, separate namespaces, commit/coverage-safe state; saved partial station coverage is not live completeness |
| Idempotency and recovery | First versus repeated replay and PostgreSQL restart hashes; no universal source-outage guarantee |
| Source integration | Five NOAA/GHCN wind candidates plus separately classified daily/intra-NWS comparisons; no adjudicated match labels or precision/recall |
| Temporal analysis and EDA | Source-aware monthly summaries, skewness, excess kurtosis, IQR/Z-score, seasonal context, correlations and a clipping experiment on a copy |
| Geographic/current comparison | One-station and source geography context; complete county allocation, recent-event map and validated historical/current regional comparison are not implemented in the displayed Gold product |
| Regional Compound Hazard Index | Preliminary ADR 0002 formula and strict missingness contract documented; no computed or empirically validated regional score |
| Final dashboard reads database/analytical views | The two workshop apps read verified Gold Parquet; a direct DB-backed final monitoring interface is not implemented by those apps |
| Engineering reproduction | Successful main replay and separate fresh-volume source clone, 58 W4 application tests; built image and prepared dependencies reused |
| Final `v1.0-final` release and live defense | Final branch/files prepared; commit/tag/push, actual submission and the oral demonstration remain user actions and are not inferred from artifact creation |

The presentation must describe this implementation as the historical analytical
prototype actually supported by the evidence. No material claims a forecast,
validated regional risk score, complete operational coverage or professor approval.
