# RegulationFlow — Project Status

Last updated: 22 December 2026

## Current milestone
The user confirmed v4 as the final training dataset. Renamed `pii_training_dataset_v4.csv` to `pii_classification - training dataset/regulationflow_pii_training_dataset_final_v4.csv` and verified the file against the SHA-256 below.

Appended the eight remaining v4 review aliases as synthetic examples. All 178 aliases listed in the review and six extra case variants are now represented. Preserved the preceding 6,333 rows byte for byte, including both `dod` contexts. The export now has 6,341 rows (5,409 PII and 932 Not PII) across 52 categories.

- Under `smoking_status`, `smoker`, `smoker_flag` and `is_smoker` describe text flags for current smoking. `tobacco_use` describes smoked tobacco only. Under `alcohol_use`, `drinks_alcohol` and `is_drinker` describe yes/no text about drinking alcohol.
- `organ_donation_consent` represents donor registration status in its synthetic example. `ward_desc` represents a ward display name. These descriptions define the training examples. Actual source usage for the eight aliases remains unverified.

### v4 Review alias review complete

- Verified all 178 entries in [the v4 Review PDF](pii_training_dataset_v4_Review.pdf) against the saved CSV. Each appears exactly once under its intended field across the 22 fields and inherits the original row's data type and protection labels. All six additional case variants are present.
- Verified both `dod` contexts with distinct descriptions and mappings. `discharge_date` records discharge under Medical Timestamp Information / PII / Medium / High. `date_of_death` records death under Demographic Information / PII / Medium / Medium. Both use `DATE`.
- Strictly parsed all 6,341 rows and eight columns. Found zero exact duplicate rows, duplicate model inputs, conflicting labels, inconsistent category mappings, whitespace defects, broken identifiers or malformed descriptions. All 6,157 pre-review rows are preserved byte for byte.
- All 114 technical `id` spellings have exact PII counterparts. The 11 earlier source-context questions and three product checks remain pending.

The v4 SHA-256 is `e8694363d0dc36b867603b9541eb2b17fa0872b2e55b071565ffff5c907effba`. Run `apply_v3_id_and_employment_fixes.py` with the project virtual environment to reproduce the current export. The training export and split still reflect an earlier master.

### Next milestone: feature engineering

The user confirmed that feature engineering will use three training datasets together: Healthcare v4 (`pii_classification - training dataset/regulationflow_pii_training_dataset_final_v4.csv`, 6,341 rows), Education and Finance. Feature engineering is pending explicit user authorisation.

Once authorised, verify the Education and Finance input paths and check that columns and label definitions align before combining the datasets. Retain each row's source domain for evaluation. Keep related variants together in evaluation splits and report overall and per-domain metrics. If a test dataset is needed, prepare it separately during ML evaluation. The earlier split dry runs were exploratory. The pending source-context and product checks remain tracked below.

## Previous v4 review alias milestone
Applied the v4 review to `pii_classification - training dataset/pii_training_dataset_v4.csv`. Preserved the first 6,157 rows byte for byte and appended 170 of the 178 listed aliases, plus six uppercase or camelCase spellings. All appended rows inherit their original field's data type and protection labels. Reworded 12 descriptions for clarity. Both exact `dod` spellings are present, with distinct descriptions for discharge and death. The updated export has 6,333 rows (5,402 PII and 931 Not PII) across 52 categories.

### Eight aliases held back at this milestone

| Original field | Aliases deferred in the initial pass | What needed confirmation |
| --- | --- | --- |
| `smoking_status` | `smoker`, `smoker_flag`, `is_smoker` | Whether the value supports the current, former and never categories used by the seed description or represents a binary flag only. |
| `smoking_status` | `tobacco_use` | Whether the field is limited to smoking or includes non-smoking tobacco use. |
| `alcohol_use` | `drinks_alcohol`, `is_drinker` | Whether the field records frequency, as in the seed description, or a yes/no indicator only. |
| `organ_donor_status` | `organ_donation_consent` | Whether it records donor registration status or a separate consent decision. |
| `ward_name` | `ward_desc` | Whether the value is the ward's name or a free-text description of the ward. |

Reran the final checks after reloading. Found zero malformed rows, whitespace defects, duplicate rows, duplicate model inputs, conflicting labels for identical inputs or normalized descriptions, or inconsistent protection mappings. All 114 technical `id` spellings have exact PII counterparts. The 33 screened Not PII ID-like examples retain their supported contexts. The 11 previous source-context questions and three product checks remain pending.

The initial v4 review snapshot SHA-256 was `1a719d3ef56441400c203583ee6a7c65639e4cea53562f5c79e2500e85311c91`.

## Previous source wording milestone
Updated two descriptions to match the earlier schema wording. `medical_record_accessed_at` now reads “Time when the medical record was accessed,” and `transaction_failed` now reads “Indicates whether the transaction failed.” Verified exactly two description changes and preserved all 6,157 rows, their order, data types, and labels. Verified zero duplicate inputs or conflicting labels and exact PII counterparts for all 114 technical ID spellings.

Rechecked the source audit and the local classifier notebooks. The source audit identifies the tables and data types for the 11 pending fields, but it does not specify the meanings needed to resolve them. The three product cases still require a runnable classifier and its review workflow.

The source wording snapshot SHA-256 was `0a740b3eee4e69fd429608df397cc9410d527b6d0ee2bab64ea50f2b205288a6`.

## Previous description deduplication milestone
Kept the approved preferred description in each of 18 redundant pairs in `pii_training_dataset_v4.csv`. Removed only the 18 redundant rows (15 PII and 3 Not PII). All remaining rows match the prior export in order and cell values. The 18 other repeated combinations, including useful and unconfirmed descriptions, were preserved, as were the four shortened disability variations. The export now has 6,157 rows, including 5,269 PII and 888 Not PII rows across 52 categories.

Reran the final checks. All 114 technical `id` spellings have exact PII counterparts and all 33 screened Not PII ID-like examples retain their supported contexts. Found zero duplicate rows or model inputs, conflicting labels for identical name/type/description inputs, label conflicts among the 906 normalized descriptions, inconsistent category mappings, or whitespace defects. The source-context questions and pending product checks below remain open.

The deduplication snapshot SHA-256 was `b87ba55a2f2bea50fa6c8afbac6768ed3c59fb7a24aa31edec946456e0ae89a9`. The training export and split still reflect an earlier master.

## Previous confirmed wording milestone
Applied the four approved wording changes in `pii_training_dataset_v4.csv` to `is_processed`, `bank_routing_code`, `transaction_datetime` and `payment_received_at`. Only five description cells changed, including the two distinct payment receipt examples. All 6,175 rows, their order, names, spellings, types and labels were preserved. Verified that the 11 fields flagged for source context were unchanged.

Reran the final checks. All 114 technical `id` spellings retain exact PII counterparts and all 33 screened Not PII ID-like rows retain their supported contexts. The revised descriptions state the field meaning, and none of the 924 normalized descriptions has conflicting labels. The export has zero duplicate rows, duplicate model inputs or conflicting labels for identical name/type/description combinations. All 52 categories retain consistent protection mappings. Semantic questions for the unresolved fields and the three product checks remain open.

The confirmed wording snapshot SHA-256 was `6db7bcbf37464fffceee4808474da71ec1db6b5d470caff56a2a6f54abbd2e43`.

### Pending feature engineering and ML evaluation checks

#### 11 fields awaiting source context

During feature engineering, determine whether the inputs available at inference distinguish the meanings below. Confirm the field definitions from a schema or data dictionary, relationship metadata, or the source owner. If a label still depends on an unconfirmed definition, keep the affected examples out of model fitting and scored evaluation until confirmed. The current v4 descriptions and labels remain as recorded. See the [schema source audit](<pii_classification - training dataset/pii_source_audit.csv>) and the [wording review](<pii_classification - training dataset/Description_Wording_Review.md>).

| Field | Current v4 category and status | What needs to be confirmed |
| --- | --- | --- |
| `consultation_duration` | Appointment Metadata / Not PII | Whether it stores a planned slot length or the elapsed duration of a patient visit. Confirm the unit and whether the value is tied to a patient encounter. |
| `upi_account_address` | UPI Identifier / PII | Whether the UPI address belongs to an individual or an organization, and whether the field supports both ownership types. |
| `patient_account_reference` | Bank Account / PII | Whether it refers to a bank account, a patient billing account, or a portal account. Confirm the referenced record and what the stored value identifies. |
| `patient_phone_reference` | Mobile Number / PII | Whether the value is the patient's mobile number itself or a lookup key for a telephone contact record. If it is a key, confirm its target. |
| `payment_timestamp` | Payment Metadata / Not PII | Which payment event the timestamp records and whether it describes an operational event or a payment linked to an identifiable person. |
| `beneficiary_bank_number` | Bank Account / PII | Whether the value identifies the beneficiary's bank account, bank, or branch. Confirm the identifier type and whose account it is if it stores an account number. |
| `bank_transfer_code` | Banking Information / PII | Whether it identifies a bank or routing destination, or serves as a reference for an individual transfer. Confirm the code format or referenced entity. |
| `patient_area_code` | Location Information / PII | Whether it stores a telephone dialing prefix or a code for a geographic or administrative area. Confirm the code system and what it describes. |
| `account_reference_number` | Bank Account / PII | Which account or record the value resolves to, such as a bank account, billing account, or internal account record. Confirm the target in the Lab Reports source. |
| `account_holder_number` | Bank Account / PII | Whether it identifies the account holder as a person or customer, the bank account itself, or the holder's record. Confirm the identifier's scope and target. |
| `refund_processed_flag` | Operational Status / Not PII | Whether the flag marks completion of an internal workflow step or the actual refund outcome. Confirm the meaning of both Boolean values and whether the flag is tied to a specific transaction. |

**Manager review.** Prioritize `consultation_duration`, `upi_account_address` and `payment_timestamp` once source evidence is available, because the answer can affect PII status. Bring any of the 11 fields to the manager if the evidence supports changing its category or protection labels, or if mixed uses require a decision on how the dataset should represent them. A wording clarification that preserves the confirmed meaning and current mapping can follow from the source evidence.

#### Three ID routing cases with blank descriptions

During feature engineering, confirm whether table names will be available at inference. During ML evaluation, use the cases below as blank-description diagnostics and supply table names only when available at inference. Then verify the actual send-for-review or skip behavior in the running product. The expected outcomes come from the v3 fixes PDF. End-to-end verification requires a runnable product classifier and review workflow.

| Table and column | What it identifies | Expected product result | Status |
| --- | --- | --- | --- |
| `customers.id` | A customer, based on the table context | Send for review as PII | Pending ML diagnostic and product check |
| `orders.customer_id` | A customer, based on the column name | Send for review as PII | Pending ML diagnostic and product check |
| `invoices.id` | An invoice | Skip as a technical column | Pending ML diagnostic and product check |

## Previous synthetic patient ID milestone
Appended one synthetic PII counterpart under `patient_id` for each exact spelling: `pehchan`, `pehchan_sankhya`, `pehchansankhya` and `rk`. Each uses INTEGER and Indirect Personal Identifier / PII / High / High with an explicit patient-linked description. These examples establish training coverage. The source audit still records the original database linkage as unverified.

- Preserved all 6,171 existing rows byte for byte, including the four technical Not PII examples. The export now contains 6,175 rows (5,284 PII and 891 Not PII) across 52 categories, and all 114 technical `id` spellings have an exact PII counterpart.
- Reran the ID screening, description-only and label consistency checks. The 33 screened Not PII ID-like rows describe technical keys, companies or a service account. The four additions explicitly identify patients. Across 924 distinct descriptions, there were zero cross-label conflicts after normalization. Verified zero duplicate rows, duplicate model inputs or conflicting labels for identical name/type/description combinations, and one consistent mapping in each category. Older context-dependent descriptions noted below remain open.

The synthetic patient ID snapshot SHA-256 was `b8c51cfec155fdd98e88beed0d7198089b7d955081070c4ae10ded0d5c0c2e0a`.

## Previous description audit milestone
Reran the five final PDF checks and clarified 155 descriptions across 36 original names in `pii_classification - training dataset/pii_training_dataset_v4.csv`. Compared the export with the item 10 snapshot. All 6,171 rows remain in the same order, with every original name, exact spelling, data type and label preserved.

- The person-ID spelling screen returned 33 Not PII rows. Reviewed descriptions for all 33. Thirty refer to technical keys, two to corporate customers and one to a backup service account.
- At this milestone, exact PII counterpart coverage was 110 of 114 technical `id` spellings. The source-role review listed `pehchan`, `pehchan_sankhya`, `pehchansankhya` and `rk` as ambiguous.
- Across 920 distinct descriptions, normalization and comparison with the column names removed found no descriptions shared across conflicting labels. Wording edits clarify the entity or type of identifier where supported. The semantic check remains open where a label depends on source context. Examples include `consultation_duration` (slot template or actual visit), `upi_account_address` (personal or organizational), `patient_account_reference` (bank or other account), `patient_phone_reference` (phone number or lookup key) and `payment_timestamp` (operational metadata or person-linked event time).
- Found zero conflicting labels for identical name/type/description combinations using either `variation` or `original_column_name`. All 52 represented categories have a single PII status, sensitivity and confidentiality mapping.

The description audit snapshot SHA-256 was `3b3394115ca2796bab64affb08bf04ffc002e7af370af34db8f23e1c8c1658ed`.

## Previous item 10 milestone
Applied v3 fixes item 10 to `pii_classification - training dataset/pii_training_dataset_v4.csv`. Revised 1,406 descriptions across 44 repeated phrasings, including all occurrences of “Electronic inbox” and “UIDAI.” Preserved all 6,135 prior rows in order and changed only their description cells. Appended 36 synthetic Not PII examples across the 12 existing Not PII categories. The export has 6,171 rows (5,280 PII and 891 Not PII) across 52 categories. The Not PII share increased from 13.9% to 14.4%.

- Checked 33 Not PII rows with customer-, patient-, employee- or user-ID-like spellings. Their descriptions identify technical keys, companies or a service account.
- Found an exact PII counterpart for 110 of the 114 `id` spellings. `pehchan`, `pehchan_sankhya`, `pehchansankhya` and `rk` remain open pending a supported person-linked meaning or confirmation that they are technical-only.
- Verified zero conflicting labels for identical model inputs or normalized descriptions, zero duplicate rows or duplicate model inputs, and consistent status, sensitivity and confidentiality within each category.
- Reviewed a description-only sample spanning all 52 categories. Some older descriptions still need context confirmation. “Length of the consultation” could refer to a booking template or an actual visit, and “UPI payment address associated with an account” does not distinguish a personal account from an organization account.

The item 10 snapshot SHA-256 was `4909d8db814cc81477e36e5b04f04b27ddec0a6fb757a933f992770a6852afcb`.

## Previous field and alias milestone
Applied v3 fixes items 8 and 9 to `pii_classification - training dataset/pii_training_dataset_v4.csv`. Appended 22 fields and the `email`, `account_no` and `org_code` company aliases. Used the PDF category mappings and concrete data types for the 22 schema examples. The aliases inherit the original rows' descriptions, types and labels. Verified the first 6,110 rows byte for byte and reloaded 6,135 rows (5,280 PII and 855 Not PII) across 52 categories. Verified zero duplicate rows, duplicate model inputs or inconsistent category mappings.

The item 9 snapshot SHA-256 was `d512ad91e414b5ead88f7003ec8f7993f3171daabeda061b3b8f273e6908552f`.

## Previous description and spelling milestone
Applied v3 fixes items 6 and 7 to `pii_classification - training dataset/pii_training_dataset_v4.csv`. Replaced `schema_text` for 177 rows across 11 original names with the PDF wording. Under `father_name`, corrected the single variation `PATIENT_FATHER_FULL_` to `PATIENT_FATHER_FULL_NAME`. Reloaded and compared against the prior v4 snapshot. All 6,110 rows stayed in order and all original names, data types and label fields matched. Verified zero duplicate rows or duplicate model inputs.

The item 7 snapshot SHA-256 was `b531e723d43afb83d1b0cc5828ebc2d886cbb10e168d2e615da6611ca2f4bb1a`.

## Previous classification milestone
Applied v3 fixes item 4 to `pii_classification - training dataset/pii_training_dataset_v4.csv`. Updated the category mappings for 108 rows across 33 original names and changed only the merchant UPI description. All 6,110 rows, their order, original names, exact variations and data types were preserved. Reloaded 5,264 PII and 846 Not PII rows across 52 represented categories. Medical Reference Data has 24 rows and Medical Reference Information has no rows after the specified moves. Verified zero duplicate rows, duplicate model inputs or inconsistent category mappings.

The item 4 snapshot SHA-256 was `a4775b1f252a928664efc21843be575dac1fe6fa9eac6db899f7df752eb04fc6`.

## Previous ID and employment milestone
Applied v3 fixes items 1–3 and 5 in the initial v4 export. The prior 5,919-row export `pii_training_dataset_restructured_updated.csv` was verified unchanged.

- Retained the 93 existing technical `id` examples, restored 21 exact spellings, and distributed the four requested descriptions across all 114. Added 161 PII examples and nine context-specific Not PII examples, reusing six existing PII matches and clarifying the patient context in three existing appointment descriptions. Used INTEGER for the new examples as synthetic key representations, following the existing ID family. Included uppercase variants, source-observed spellings and clearly qualified aliases that match their entity families.
- Moved 46 Professional Information rows to Employment Information (Not PII, Low, Medium). The new export represents 52 categories. The taxonomy PDF was not revised.
- Reloaded 6,110 rows (5,316 PII and 794 Not PII). Checked for missing values, duplicate rows, duplicate model inputs, inconsistent category mappings and unintended changes to existing rows. SHA-256 is `1f38978cca32c327e8507281534be8df53b543506f9378246ffe1f3265be9699`.
- Four technical spellings have no exact PII counterpart: `pehchan`, `pehchan_sankhya`, `pehchansankhya` and `rk`. Keep them under review for a supported person-linked meaning.

## Previous wording milestone
Completed the approved point 5 rewrites in Description_Wording_Review.md. Updated only schema_text for 130 originals across 677 rows. Verified all names, variations, types and labels in their original order, 5,882 total rows, zero Time when prefixes, and 322 category-word matches by the review method. Master SHA-256 is `9a999615bfc24badebd845033c79bff85fd5f197d69ea4fa65e6c363731accab`. The existing training CSV and split still reflect an earlier master.

## Previous exact spellings update
Completed point 4 of the v1 review. Appended one row per exact original spelling for company_contact_email, referring_doctor_email, support_contact_number and company_registered_address. The master contains 5,882 rows. Its 5,878 prior rows and spellings were preserved byte for byte. Reload verified unique spelling/type/description inputs. Master SHA-256 is `453c0a87a7d6e9093e0ed3e12568edd9b924037e418abd7c8c9c61620342217d`. The existing training CSV and split still reflect an earlier master.

## Previous negative cases and disability restoration
Completed point 3 of the v1 review. Appended seven negative rows for ward_gender_category, blood_bank_stock_group, home_collection_pincode and branch_holiday_religion. The draft label Operational Status / Not PII / Low / Medium was retained. Restored all 18 disability_status spellings using the user-approved VARCHAR type and the historical Health Information / PII / High / High labels. Verified all 5,853 prior rows byte for byte and reloaded the 5,878-row master with no duplicate model inputs. SHA-256 is `6e292d15e07022690612774443fd5ec05507291e4e25592e94c8e5c5e6e1788a`. Training and split artifacts still refer to the earlier snapshot.

## Previous contextual spellings update
Appended the five approved contextual spellings to the master. Added dob and dob_dt to slot_booking_date, and login, uname and user_ref to login_ref. The current master has 5,853 rows and eight columns. All 5,848 prior rows were preserved byte for byte. Master SHA-256 is `3eacf3dfeb9fe2c37953ea60584d20eb44232bf2ac0faca1b520fa9e555f6bae`. The existing training CSV, split and Phase 6 report still refer to an earlier master snapshot.

## Previous id family correction
Applied the approved id family correction in the master. The master now contains 5,848 rows. Consolidated 20 spellings already represented under appointment_id or patient_id and moved apmt_id to appointment_id. The five generic keys and 88 aliases pending source verification are recorded in ID_Spelling_Review.md. The updated master SHA-256 is `d9b2bc1258d3672d5dc91cf568283224a0dd4e25aebdbf270d886dae630b718e`. The existing training CSV, split, and Phase 6 report describe the previous master snapshot. Regenerate and validate them before modelling with this revision.

## Phase 6 snapshot before id correction
Phase 6 validation is complete. `09_Training_Dataset_Final_Validation.ipynb` independently verified the saved master, all 11,532 training inputs and their provenance, the 53 label mappings, and the category-model exclusions. The main partitions showed zero overlap by original name, normalized spelling, evaluation group, normalized description, punctuation-stripped description or normalized input. The master and training export hashes matched throughout validation.

`Phase_6_Manager_Review.md` contains the approval summary, open label and type issues, and the 53-category coverage table. The eligible test set covers 34 categories, 29 of which have only one independent test group. Validation covers 27 categories. The seven historical label conflicts and four inventory type discrepancies remain flagged and excluded under the source-review rule. Phase 6 is ready for manager review. Model fitting awaits separate authorisation.

## Phase 5 generation and split
Phase 5 generated `pii_classification - training dataset/pii_training_set.csv` from the 5,868-row Phase 4 master. `prepare_phase_5_dataset.py` reproduces the export and split. The 11,532 examples include 5,664 blank descriptions and 366 Unresolved rows. Source review flags are retained and the master hash was verified unchanged. Export SHA-256 is `6f9b9e47172e8fe44dfcf8263c72d1e4bfaca6bb7516e18106627db50501ee3b`.

Train, validation and test contain 7,266, 1,616 and 1,708 rows respectively. The 942 examples with shared normalized spellings are kept in a separate diagnostic partition. The primary partitions have zero overlap in original groups, normalized spellings, non-empty normalized descriptions or normalized model inputs. Originals and their blank copies stay together. Source-review rows, Unresolved examples and diagnostic rows are excluded by `use_for_category_model`.

The available category subsets are 5,723 training rows across 53 categories, 1,186 validation rows across 27 categories and 1,451 test rows across 34 categories. Independent holdout coverage is limited by the number of eligible groups. Fit preprocessing on training rows only and recheck overlaps if preprocessing changes. Model fitting has not started.

## Phase 4 master before export
Phase 4 contextual additions were approved and appended directly to `pii_classification - training dataset/pii_training_dataset_restructured_updated.csv`. The current master has **5,868 rows, eight columns, 741 original names and 5,597 distinct spellings**. The append added 78 rows across 38 cases, split evenly between PII and Not PII. The previous 5,790 rows were preserved byte for byte. Reload verification found zero duplicate model inputs and zero conflicting category labels for identical inputs. The four deferred cases are ward_gender_category, blood_bank_stock_group, home_collection_pincode and branch_holiday_religion. Current master SHA-256 is `f0505c6a437abda9d5a196e9e9adca291d143f667586deedb6870aed43e2e636`.

The Phase 3 notebook targets the historical 5,790-row export at the same path. Its overwrite safeguard will reject the expanded master if rerun. The existing Phase 2 split manifest applies to the earlier Phase 2 examples and needs regeneration for evaluation of the expanded master.

## Phase 3 baseline before Phase 4
Phase 3 master dataset enhancement is complete. `pii_classification - training dataset/pii_training_dataset_restructured_updated.csv` has 5,790 rows, eight columns, 703 original names and 5,544 distinct spellings. Each row contains one variation. The executed `06_Master_Dataset_Enhancement.ipynb` reproduces and validates the export.

The Phase 2 script and Phase 3 notebook now rebuild the 5,774-row baseline in memory from the grouped eight-column `pii_training_dataset_restructured.csv`. The reconstructed bytes matched the retired `pii_training_dataset_one_variation_per_row.csv` exactly. After deleting the redundant CSV, both workflows ran again and verified byte-identical Phase 2 outputs and Phase 3 master. References to the retired CSV in earlier records describe the historical baseline.

## Phase 3 master dataset enhancement
- Applied the seven approved description edits across 439 rows, restored the 11 `is_minor` spellings and five `email_template_id` spellings, and retained all 5,774 baseline naming/type associations and label assignments.
- Reloaded the export and verified its 53 taxonomy mappings, 5,062 PII rows and 728 Not PII rows. SHA-256 is `2fbd11b88b1392100adb9af6f8260c1ee820a03715e1394194f64a62d120e5c2`. Source file hashes matched after export.
- The historical reference still records `disability_status` as UNKNOWN for all 18 spellings. Its restoration is pending a confirmed data type. The seven historical label conflicts and four type discrepancies retain their existing review status.
- The enhanced master contains described source fields. Contextual draft examples and generated blank descriptions are maintained in the separate Phase 2 exports.

## Previous milestone
Implemented the approved Phase 2 proposals with the existing 53-category taxonomy. The user waived the DPO review step for this implementation. The candidate exports are available for dataset review. The seven historical category conflicts and four type discrepancies are still recorded in the label audit.

## Phase 2 candidate exports
- `prepare_phase_2_dataset.py` builds and reloads the two versioned CSVs under `pii_classification - training dataset/`. The original flat source still matches SHA-256 `33ab0c643fbf439c2b591fa2b6a89ea2197dde2e5a4a8bc5734e1054161074c9`.
- `pii_phase_2_candidate.csv` contains 5,875 described rows and eight fields, including the 5,774 baseline associations, 75 contextual draft rows, 16 restored spellings and 10 new examples. It applies seven description rewrites. The restored names are is_minor and email_template_id. disability_status is pending type confirmation because all 18 reference spellings have type UNKNOWN. The remaining historical assignments retain their recorded review status.
- `pii_phase_2_training_examples.csv` contains 11,541 distinct model inputs, including 5,666 blank descriptions and 328 Unresolved examples with blank protection labels. Provenance and review flags travel with deduplicated inputs. There were zero conflicting labels for identical inputs.
- Shared spellings linked 7,616 examples into the largest of 600 evaluation groups. Review split feasibility before training. The export is a candidate and does not establish training eligibility.

Created `pii_classification - training dataset/pii_training_dataset_one_variation_per_row.csv` before the next review phase. The 5,774 rows retain all eight columns. Each spelling inherits its original's approved description and current labels from the grouped master. Reload and regrouping reproduced the master exactly. All distinct name, spelling and type associations matched the top-level `pii_training_dataset_final.csv` in first-occurrence order. Its 24 additional description occurrences were consolidated previously. Verified 701 originals, 5,528 exact spellings, 144 shared spellings, 53 categories and zero duplicate pairs. Both source files retained their original hashes.

The user confirmed manager approval of the four-column master and authorised populating all four label fields. All 701 rows now have labels. Seven historical conflicts await review. Model training requires separate authorisation.

## Label population — 17 December 2026
- Retained all 153 reference matches and filled the other 548 rows from the exact original-name records in `pii_complete_dataset.csv` as authorised. All four fields matched the existing proposal for every name. The inventory's original training eligibility flags still apply.
- Reloaded `pii_training_dataset_restructured.csv` and verified 701 unique names, eight fields, 584 PII and 117 Not PII records, all 53 taxonomy mappings and all 5,774 original associations. SHA-256 is `00c68217d3adb95ddefea9133e177ce931dfc4232bdf636b12d730e0a0e838b6`.
- Updated `pii_label_review.csv` and saved `pii_label_conflicts_review.csv` with applied and alternative values. PII status differs for appointment_id, id and patient_id. Four other category flags concern emergency_contact_name, is_enabled, job_title and staff_designation. The first two alternatives were found only through uppercase spellings. Comparisons for the applied labels were case-sensitive.

## Initial labelling — 17 December 2026
- In `pii_classification - training dataset/`, the master `pii_training_dataset_restructured.csv` now has 701 rows and eight fields. The appended headers are `pii_category`, `pii_status`, `sensitivity_level` and `confidentiality_level`. SHA-256 is `77aff00bfbfdc8d7b2fa86525c740651017fb444916381d7d1de9d1b674d1f1a`.
- Exact case-sensitive matches covered 148 original names and five additional reference spellings. All four fields came from the same reference mapping, including 132 PII and 21 Not PII across 52 categories. Six matched names had UNKNOWN reference types. Retained the master types. Verified all 53 reference category mappings against the taxonomy CSV.
- The remaining 548 rows have blank labels pending approval. `pii_label_review.csv` records match evidence and proposals from `pii_complete_dataset.csv`, with seven historical conflict flags and four additional type checks among the 548. Filter master_action to Pending review. Proposed labels require review before use.
- Reload verified all original fields and 5,774 associations retained. `pii_training_dataset_restructured_4col.csv` is the byte-identical pre-labelling backup. Notebook 04 targets the original four-column export and will refuse to overwrite the eight-column file.

## GitHub upload — 17 December 2026
Latest upload to `amrutham004/PII_Classifier---Healthcare`: verified commit `84ab5c2a3fc55dfcc890e939fc103345f7eaefd2` on `main`. Added four Python scripts and seven Markdown review files. The commit contains additions only and follows the local dataset and notebook exclusions. This record was added locally after verification.

Created the separate private repository `amrutham004/RegulationFlow` and verified initial commit `b948cc76678051fdb5a3c05beb105bd2f1dff571` on `main`. Its 17 files include six notebooks with cleared outputs, the project documents and setup files. Datasets, data-review PDFs, notebook checkpoints and `.venv` were excluded. The original GitHub repository was not changed during this upload.

Compared the local project with GitHub and verified commit `d6be50430de86d58f2336e99f8d11db5488d9c3d` on `main`. Uploaded four additional notebooks with outputs and execution counts cleared, six reference files and the project status as it stood before the upload. Datasets, `.venv`, checkpoints and the two variation PDFs used as dataset and review inputs were excluded. The source notebooks remain local with their outputs preserved.

Follow-up upload verified commit `94f8b1f6438c24cfdc71a2a397c7a60f4a76418c` on `main`. The commit adds only notebooks 03 and 04 with cleared outputs and execution counts. Local originals were preserved. Datasets and the virtual environment were excluded from this upload.

Published `.gitignore`, `AGENTS.md`, `PROJECT_STATUS.md`, `README.md` and `requirements.txt` to `amrutham004/pii_classifier_regulationflow`. Verified commit `228ba6b64211fb3dd2174324c782413aadf39081` on `main`. The separate checkout is `.github-publish/`. The commit contains these five files only. Existing remote datasets and notebooks remain tracked. This upload record was added locally after verification.

## Four-column baseline — 16 December 2026
The master CSV and notebooks 03 and 04 use comma-and-space separated spellings in `variation`. Read the CSV first, then split that field with `cell.split(", ")`. Standard CSV quoting encloses the whole field when it contains commas. All 10 restructuring cells and 15 validation cells ran in the project virtual environment. Both CSV readers matched the candidate to the existing file. Expansion recovered all 5,774 associations and 5,528 distinct spellings in source order with zero additions or losses. All 701 descriptions matched the approved wording. The existing CSV matched the generated bytes with SHA-256 `d1a624970c38a3d5b918fd9e9db9994e214a05dff87b96ce6958d78e23a6ebb6`.

## Phase 3 results — 16 December 2026 (original JSON export)
- Under `pii_classification - training dataset/`, created `04_Training_Dataset_Validation_and_Export.ipynb` and `pii_training_dataset_restructured.csv`. All 15 cells executed in-process through IPython in the project virtual environment. The Phase 2 notebook and source were preserved.
- Exported 161,655 bytes of UTF-8 CSV with SHA-256 `5f49f252c4f5812c767ee0a2d6c087bb7ce8efd007cbf18847d7925f992ed01d`. The notebook refuses to overwrite a different export.
- Input 5,798 × 3. Output 701 × 4 in order `original_column_name`, `variation`, `data_type`, `schema_text`. All 701 names occur exactly once. Zero blank fields, duplicate rows, malformed arrays, unresolved types, missing descriptions or structural prefixes.
- Validated the candidate and in-memory CSV before writing. Reloaded the saved bytes using pandas and the standard CSV reader. Both matched every candidate field. Decoding recovered 5,774 unique name/variation/type triples, zero missing or added, with all 5,528 case-sensitive spellings in original group order. These include 17 single-character spellings and 144 shared spellings. All eight types were preserved.
- All 701 descriptions matched the approved rules. The original and notebook audit retain the 24 additional description occurrences. Keep these for traceability. Source SHA-256 unchanged.

## Phase 2 results — 16 December 2026 (original JSON candidate)
- Verified root `D:\RegulationFlow` and `.venv\Scripts\python.exe` (Python 3.11.4, pandas 3.1.1). All 116 package pins matched during Phase 1.
- In `pii_classification - training dataset/`, the verified source is `pii_training_dataset_final.csv` (5,798 × 3, SHA-256 d583a19b8c4d8217a7eef77997301d86045992a474931be35da48721f9371692). The nested namesake has 4,186 rows and 19 columns. The reviewed 6,037-row predecessor and selected source have identical distinct naming/type associations.
- Created and verified `03_Training_Dataset_Restructuring.ipynb` in that same folder. All 10 code cells ran in-process with IPython after the separate Jupyter kernel run stalled. Saved outputs include the resolution audit. Running all cells rebuilds the in-memory candidate. No CSV was exported.
- Candidate dimensions were 701 × 4. JSON arrays retain exact spellings in first-occurrence order within each original. All originals had one scalar type each across eight types. Stop for review if this changes.
- In-memory expansion preserved all 5,774 distinct triples and 5,528 spellings with zero additions or losses. 144 spellings are shared across originals, including 131 ambiguous spelling/type pairs. Retain shared spellings within each applicable group.
- Of 701 descriptions, 686 were unchanged, 11 selected from alternatives and four consolidated using approved text (appointment_id, email_address, id, patient_id). The audit and candidate account for all 725 description rows. The master alone cannot restore the 24 additional wordings. Source hash unchanged.
- The older flow diagram uses 32 PII and 9 Non-PII categories and is superseded.

## Completed work
- Healthcare dataset cleaning and training dataset creation notebooks exist (as shown in the user's local folder screenshots).
- Prior training dataset refinement: 6,037 input rows; 556 missing descriptions inserted; 229 redundant records created by description removal and 10 by description insertion; 239 exact duplicates removed case-sensitively.
- Final export reported successfully by the user: `pii_training_dataset_final.csv`.

### Last verified baseline (user-reported notebook output)
| Metric | Value |
|---|---:|
| Rows | 5798 |
| Columns | 3 |
| Distinct original column names | 701 |
| Distinct variations | 5528 |
| Original-name rows with descriptions | 725 |
| Other variation rows without descriptions | 5073 |
| Missing values / empty cells / exact duplicates | 0 each |
| Column name mismatches / missing data types | 0 each |
| Lost or unexpected naming and type combinations | 0 each |

These are historical execution results, not a fresh inspection of the local file. Semantic accuracy and ambiguity review remain pending.

## Historical setup inventory (superseded by Phase 2 results above)
- Root: `RegulationFlow/` (absolute path not yet verified).
- `.venv/` exists; interpreter and dependencies not yet verified.
- `pii_classification - data cleaning/` contains cleaning notebooks and healthcare datasets.
- `pii_classification - training dataset/` contains training datasets, reference files and notebooks, including `Training_Dataset_Refinement.ipynb` (extension inferred from Windows file type).
- Likely current input: `pii_classification - training dataset/pii_training_dataset_final.csv` (16 Dec 2026, displayed size 332 KB). A second same-named file exists under `regulationflow_final_dataset/` (11 Dec 2026, displayed size 978 KB). Verify paths, extensions, headers and baseline metrics before selecting input. Preserve both files and all earlier datasets.
- `documentation/` contains the revised category PDF, flow diagram (PNG), classifier documentation (DOCX), classifier understanding PDF and older category/sensitivity DOCX. Presidio research text is optional and absent locally according to the user.

## Codex setup checklist
- [x] Desktop app installed and signed in
- [x] Local RegulationFlow folder selected
- [x] Folder screenshots reviewed
- [x] Documentation folder created and five documents copied
- [x] AGENTS.md saved at project root (confirmed by screenshot)
- [x] PROJECT_STATUS.md saved at project root
- [x] README.md created
- [x] .gitignore configured and reviewed
- [x] Existing Python interpreter and dependencies verified against requirements.txt
- [x] Final setup verification and user authorisation to begin implementation

## Approved restructuring specification (Phase 2 implemented)
Manager's latest requirements supersede the earlier three-column format for the new master dataset. Keep the existing input intact.

Proposed output: `pii_training_dataset_restructured.csv`; proposed notebook: `03_Training_Dataset_Restructuring.ipynb`.

Expected shape: 701 rows × 4 columns, subject to actual inspection and conflict resolution.

| Column | Required content |
|---|---|
| original_column_name | One row per exact original name |
| variation | All associated case-sensitive variants in one cell |
| data_type | Extracted associated type or types |
| schema_text | One column description only, without structural name/type prefixes |

Before implementation, inspect multiple data types, multiple descriptions, delimiter collisions and variants shared across originals. Propose a reversible encoding or supporting mapping if needed; preserve original-name/variation/type associations. Do not select conflicting types or descriptions arbitrarily. Validate by round-trip expansion and report any information loss. Keep original files unchanged. Obtain user approval for conflict resolutions and significant changes. Submit the new master dataset for manager approval.

## Original labelling plan (superseded by initial labelling above)
Authoritative taxonomy: `documentation/PII and Non PII categories Revised.pdf`, containing 53 categories (41 PII and 12 Non-PII). Older 41-category taxonomy is superseded. Older sensitivity guidance is not automatically authoritative for the revised taxonomy.

After approval of the four-column structure and user authorisation, add four proposed fields:
- `pi_category`: one of the 53 revised categories.
- `pi_status`: proposed PII/Non-PII values; confirm.
- `sensitivity_level`: proposed High/Medium/Low; revised mapping and definitions pending.
- `confidentiality_level`: allowed values and rules not yet provided.

Expected master shape: 701 rows × 8 columns if labels are consistent per original name. Flag ambiguous cases rather than forcing labels. Validate class coverage, label consistency and semantic accuracy.

## Subsequent roadmap (not authorised yet)
Prepare a per-variation ML dataframe, analyse class balance, engineer inference-available features, use group-aware evaluation splits, compare traditional ML models including Random Forest and SVM, evaluate per-class metrics, integrate regex and ML, and implement API/backend integration and testing when approved.

## Open decisions and safeguards
- Review the seven historical conflicts and the four recorded inventory type discrepancies before deciding training eligibility.
- Confirm category definitions, PI status values, sensitivity and confidentiality rules.
- Confirm organisational permission for AI processing of healthcare-related files; do not access raw sensitive records unnecessarily or transfer them externally.
- Verify environment and Git exclusions before any installation or version-control operation.
- Do not treat dataset structural validation as semantic approval.

Update this status file after each authorised milestone, recording actual results, changed paths, approvals and unresolved issues.
