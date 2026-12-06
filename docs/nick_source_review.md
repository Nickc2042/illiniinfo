My source review

Research date: November 15, 2026.  
Current source capture and dataset date: December 5, 2026.  
Time zone: America/Chicago.

Purpose

I use formal sources, collect records, and retain data about programs and catalog years.

My first scan includes the Grainger Computer Science BS and the 2026-2027 undergraduate catalog. My team has to agree on both decisions, yet I separate the requirements for Math & CS and CS + X into categories.

Source selection

I referred to official university sources about the degree proposal or the applicable policies and noted the program, edition and source in the inventory.

I keep the requirements, course details and schedules from all documents as separate items. I will regard matching HTML and PDF versions as one source and keep multiple editions as different items.

Selected core sources

Computer Science BS requirements

My main degree source. I reviewed selected PDF sections and visually checked pages 1–4.

CS course catalog

I reviewed selected undergraduate entries for descriptions, prerequisites, credit restrictions, and cross-listings.

MATH course catalog

I reviewed selected calculus and linear-algebra entries for supporting course information.

Degree and General Education Requirements

I reviewed relevant undergraduate sections for university requirements and college-specific exceptions.

I recorded source links in data/nick_source_manifest.csv and collection targets in data/nick_section_inventory.csv.

Additional sources

I accessed the Student Code policy text. I still need to verify its edition and effective date before adding the relevant undergraduate section to the collection.

I will add physics information or Technical GPA guidance if our question topics require those sources.

I am using the catalog homepage for edition context and keeping the Math & CS degree outside this collection.

Collection findings

Program degree requirements are not established through course descriptions alone. I kept program names and recorded catalog editions separately from PDF update months.

In some instances, I received 403 errors from multiple HTML pages. Thus, to resolve this problem, I downloaded four PDF versions from Print Options of corresponding official pages. Each publishing page displayed the 2026-2027 edition when downloaded. The collection uses downloaded PDFs rather than cached text.

As part of the project, I gathered 31 section/course records, including 17 degree sections, seven CS entries, five MATH entries, and two general education sections. The data is available in data/documents.json, while source and metadata information is available in data/source_captures.json and data/collection_log.json. Additionally, the four source PDFs were saved in the data/raw/2026-12-05/ directory.

In addition to sections, I have included tables, footnotes, course options, and exceptions along with section details. However, the repository’s current preprocessing produces 58 passages of up to 150 words each. We need to review passage boundaries since the process can separate requirements from exceptions.

Collection status and next steps

I collected text from the 4 core sources. I will confirm the program and edition with my team.

I recorded source IDs, URLs, catalog years, and collection dates in our shared dataset.

The application supports corpus loading. Set ILLINIINFO_CORPUS_PATH=data/documents.json to use this collection.

I will verify the pending policy source and resolve version or effective-date differences before combining content.

My four-source collection is complete. Team review, passage review, and evaluation remain unfinished.
