# RegulationFlow dataset review

## Approval requested

Review the labelled schema master and authorise the next modelling stage if the split coverage and review exclusions are acceptable. These results describe data quality and evaluation coverage. No model performance has been measured.

## Files to review

- [Labelled master](pii_training_dataset_restructured_updated.csv)
- [Generated examples with split assignments](pii_training_set.csv)
- [Executed validation notebook](09_Training_Dataset_Final_Validation.ipynb)

## Verification results

The master has 5,868 rows, eight columns, 741 original names and 5,597 distinct spellings. Its 53 taxonomy categories map consistently to PII status, sensitivity and confidentiality. All 78 approved contextual and negative rows are included. The master contains 5,101 PII rows and 767 Not PII rows.

The training file has 11,532 unique model inputs. All 5,868 described examples match their master records. The 5,664 blank-description examples retain source provenance. The 366 Unresolved examples have no protection labels and are excluded from category modelling.

| Partition | All rows | Blank descriptions | Unresolved | Eligible category rows | Eligible categories |
|---|---:|---:|---:|---:|---:|
| train | 7266 | 3633 | 58 | 5723 | 53 |
| validation | 1616 | 808 | 15 | 1186 | 27 |
| test | 1708 | 854 | 15 | 1451 | 34 |
| shared_spelling_diagnostic | 942 | 369 | 278 | 0 | 0 |

## Evaluation limitations

The primary partitions have zero measured overlap by source original, evaluation group, normalized spelling, non-empty description, punctuation-stripped description or normalized input. The 942 diagnostic examples use spellings shared across original names. Report diagnostic scores separately because their source concepts can appear in the main partitions.

Only 34 of the 53 categories have eligible test examples, and 29 of those 34 categories have one independent test group. Validation covers 27 eligible categories. Report per-category group counts alongside macro metrics and restrict measured test claims to the supported categories.

The export flags 2,353 rows for source review. These rows are excluded from category modelling. Source-review, diagnostic and unresolved exclusions can overlap.

Seven historical label conflicts remain under review. Their current assignments and alternatives are available in the [conflict register](pii_label_conflicts_review.csv).

- `appointment_id`
- `id`
- `patient_id`
- `emergency_contact_name`
- `is_enabled`
- `job_title`
- `staff_designation`

Four inventory type discrepancies are still flagged.

| Original name | Master type | Inventory type |
|---|---|---|
| created_on | TIMESTAMP | VARCHAR |
| patient_record_last_updated | TIMESTAMP | VARCHAR |
| photo | BYTEA | UNKNOWN |
| salary_account_number | VARCHAR | DECIMAL |

Six further reference types were recorded as UNKNOWN. Their current master types were preserved and their examples remain flagged. The 18 disability_status spellings await a confirmed type. The four deferred contextual cases remain outside the master.

## Coverage by category

| Category | Status | Master original names | Master rows | Train rows / groups | Validation rows / groups | Test rows / groups |
|---|---|---:|---:|---:|---:|---:|
| Aadhaar | PII | 23 | 168 | 125 / 3 | 3 / 1 | 42 / 1 |
| Account Status | Not PII | 20 | 66 | 81 / 1 | 0 / 0 | 0 / 0 |
| Appointment Metadata | Not PII | 3 | 64 | 57 / 1 | 0 / 0 | 59 / 1 |
| Appointment Schedule | PII | 4 | 93 | 109 / 2 | 56 / 1 | 2 / 1 |
| Authentication Credentials | PII | 6 | 145 | 135 / 3 | 46 / 1 | 42 / 1 |
| Bank Account | PII | 19 | 80 | 106 / 1 | 0 / 0 | 0 / 0 |
| Banking Information | PII | 20 | 76 | 100 / 1 | 0 / 0 | 0 / 0 |
| Biometric Information | PII | 5 | 92 | 4 / 1 | 0 / 0 | 0 / 0 |
| Consent Information | PII | 5 | 122 | 42 / 1 | 44 / 1 | 47 / 1 |
| Date of Birth | PII | 18 | 88 | 102 / 1 | 0 / 0 | 3 / 1 |
| Demographic Information | PII | 21 | 215 | 306 / 6 | 32 / 1 | 42 / 1 |
| Digital Activity Information | PII | 2 | 27 | 52 / 1 | 0 / 0 | 2 / 1 |
| Digital Identifier | PII | 9 | 209 | 31 / 1 | 53 / 1 | 4 / 1 |
| Educational Information | PII | 3 | 22 | 2 / 1 | 2 / 1 | 38 / 1 |
| Email Address | PII | 21 | 184 | 295 / 3 | 2 / 1 | 2 / 1 |
| Employee Benefits Identifier | PII | 3 | 53 | 47 / 1 | 4 / 1 | 48 / 1 |
| Employment Information | Not PII | 3 | 105 | 53 / 1 | 53 / 1 | 71 / 1 |
| Employment Personal Information | PII | 4 | 71 | 66 / 1 | 0 / 0 | 51 / 1 |
| Family Information | PII | 17 | 270 | 386 / 4 | 58 / 1 | 40 / 1 |
| Financial Information | PII | 23 | 265 | 221 / 4 | 117 / 2 | 92 / 2 |
| Government Identity Identifier | PII | 4 | 94 | 98 / 2 | 46 / 1 | 42 / 1 |
| Health Identifier | PII | 5 | 68 | 99 / 1 | 0 / 0 | 0 / 0 |
| Health Information | PII | 22 | 510 | 678 / 14 | 163 / 3 | 101 / 2 |
| Indirect Personal Identifier | PII | 7 | 217 | 179 / 3 | 64 / 1 | 59 / 1 |
| Insurance Identifier | PII | 21 | 134 | 113 / 1 | 0 / 0 | 58 / 1 |
| Insurance Information | PII | 19 | 66 | 92 / 1 | 0 / 0 | 0 / 0 |
| Internal Record Identifier | Not PII | 4 | 122 | 2 / 1 | 0 / 0 | 10 / 1 |
| Location Information | PII | 24 | 169 | 99 / 1 | 92 / 1 | 4 / 1 |
| Medical Diagnostic Information | PII | 40 | 143 | 52 / 1 | 108 / 2 | 46 / 1 |
| Medical Reference Information | PII | 20 | 39 | 34 / 1 | 0 / 0 | 0 / 0 |
| Medical Timestamp Information | PII | 56 | 196 | 102 / 2 | 110 / 2 | 64 / 1 |
| Mobile Number | PII | 21 | 221 | 249 / 3 | 4 / 1 | 117 / 2 |
| Name | PII | 20 | 307 | 398 / 6 | 44 / 1 | 86 / 2 |
| Operational Status | Not PII | 23 | 135 | 96 / 2 | 2 / 1 | 111 / 2 |
| Organizational Contact Information | Not PII | 8 | 36 | 38 / 5 | 14 / 1 | 2 / 1 |
| Organizational Financial Identifier | Not PII | 8 | 32 | 18 / 3 | 14 / 1 | 14 / 1 |
| Organizational Identifier | Not PII | 4 | 27 | 40 / 1 | 2 / 1 | 2 / 1 |
| PAN | PII | 20 | 65 | 60 / 1 | 0 / 0 | 0 / 0 |
| Passport | PII | 20 | 82 | 110 / 1 | 0 / 0 | 0 / 0 |
| Payment Card Information | PII | 3 | 80 | 51 / 1 | 50 / 1 | 52 / 1 |
| Payment Metadata | Not PII | 19 | 50 | 60 / 1 | 0 / 0 | 0 / 0 |
| Payment Timestamp | PII | 20 | 52 | 60 / 1 | 0 / 0 | 0 / 0 |
| Payment Transaction Identifier | PII | 20 | 53 | 63 / 1 | 0 / 0 | 0 / 0 |
| Personal Beliefs and Affiliations | PII | 4 | 61 | 72 / 2 | 1 / 1 | 36 / 1 |
| Personal Visual Information | PII | 4 | 69 | 4 / 1 | 0 / 0 | 0 / 0 |
| Professional Identifier | PII | 5 | 37 | 61 / 1 | 0 / 0 | 0 / 0 |
| Professional Information | Not PII | 20 | 46 | 46 / 1 | 0 / 0 | 0 / 0 |
| Record Creation Timestamp | Not PII | 4 | 33 | 46 / 1 | 0 / 0 | 0 / 0 |
| Registration Timestamp | PII | 6 | 55 | 93 / 1 | 0 / 0 | 0 / 0 |
| Residential Address | PII | 18 | 112 | 113 / 1 | 0 / 0 | 58 / 1 |
| Sexual Orientation | PII | 3 | 24 | 39 / 1 | 2 / 1 | 4 / 1 |
| Transaction Status | Not PII | 20 | 51 | 59 / 1 | 0 / 0 | 0 / 0 |
| UPI Identifier | PII | 20 | 67 | 79 / 1 | 0 / 0 | 0 / 0 |

Before fitting, freeze the approved test assignment, keep original names, group IDs and protection labels out of the feature set, and fit feature extraction or any rebalancing on eligible train rows only. Recheck isolation after any preprocessing change.
