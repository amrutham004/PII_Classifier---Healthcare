# Phase 2 dataset review

Baseline: `pii_training_dataset_one_variation_per_row.csv`. This report proposes changes for review.

Implementation update. The proposals were approved and the DPO review step was waived. The DPO notes below document the original feedback. See `PROJECT_STATUS.md` for the implemented changes and remaining data checks.


## 1. Baseline and blank-description examples

The flat source has **5,774 rows, 701 original names and 5,528 distinct case-sensitive spellings** across 53 categories. All descriptions are present. There are 5,051 PII and 723 Not PII rows. No exact duplicate rows were found.

| In-memory dry run | Described | Blank | Unresolved within blank | Total | Identical input with conflicting categories |
|---|---|---|---|---|---|
| Current baseline | 5774 | 5594 | 257 | 11368 | 0 |
| Baseline and unedited draft | 5884 | 5676 | 291 | 11560 | 0 |

The supplied builder produced the same totals from the flat source and the grouped source. It can still inject the original name into expanded rows and keep only the first source when deduplicating model inputs. A revised generator should read the exact variation field from flat inputs, expand explicitly listed draft spellings, and keep a separate provenance mapping.

Propose one blank-description copy per usable model input after reviewing duplicates. Mark a copy Unresolved when the identifier has at most two characters, has conflicting categories, or belongs to an approved list of generic identifiers. Start that list with attr_1, attr1, field_1, ref_code, ref_cd, remarks, notes, comments, misc, and value_1. Review whether the available data type is sufficient before narrowing the current across-type ambiguity rule. Treat Unresolved as a review outcome until its use as a model class is approved.

## 2. Review of all 32 draft records

The draft contains 78 explicit spelling associations and 76 distinct spellings. 29 spellings overlap the baseline. The supplied builder also injects all 32 administrative names, giving 110 described additions. The proposal is to use the spelling lists only and retain their source names as case identifiers. “Keep for candidate” indicates a proposal for your review.

| Draft record | Explicit spellings | Type | Current description | Draft category | Proposal | Reason |
|---|---|---|---|---|---|---|
| company_contact_email | cust_email, c_email, contact_email, email_id | VARCHAR | An email for customers to contact the company | Organizational Contact Information | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| notification_sender_email | email, from_email, sender_email | VARCHAR | noreply address outbound notifications are sent from | Organizational Contact Information | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| support_contact_number | mobile_no, contact_no, phone_no, mob_no | VARCHAR | Customer care no. of the branch, shown on website | Organizational Contact Information | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| company_registered_address | address, addr, office_addr | TEXT | Regd. office address of the company, printed on invoice header | Organizational Contact Information | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| company_pan_ref | pan_no, pan_number, pan | VARCHAR | PAN of the issuing company - reqd on tax invoices | Organizational Financial Identifier | Clarify | Specify an incorporated entity. Sole proprietor identifiers require separate review. |
| company_settlement_account | bank_account_number, acct_no, account_no | VARCHAR | Co. current a/c that receives NEFT payments | Organizational Financial Identifier | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| company_settlement_ifsc | ifsc_code, ifsc | VARCHAR | IFSC of branch holding the company's settlement a/c | Organizational Financial Identifier | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| merchant_collection_vpa | upi_id, vpa | VARCHAR | Merchant VPA shown in the payment QR | Organizational Financial Identifier | Clarify | Specify a company-owned settlement VPA. A merchant can be an individual. |
| corporate_client_name | customer_name, cust_name, c_name | VARCHAR | Corporate client billed for the employee health plan (always a registered co.) | Organizational Identifier | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| specialty_clinic_name | full_name, name | VARCHAR | Full name of the specialty clinic running the slot, eg Cardiac Care Centre | Organizational Identifier | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| reminder_email_template | email_id, mail_tpl_id | VARCHAR | template used for reminder mails eg TPL_APPT_REMINDER | Internal Record Identifier | Clarify | Describe a reusable template key and distinguish a template identifier from a recipient email address. |
| booked_via_mobile_app | mobile, is_mobile | BOOLEAN | Y = booked thru mobile app, N = website | Operational Status | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| ward_gender_category | gender, gndr | VARCHAR | Ward the bed belongs to: Male / Female / Paediatric | Operational Status | Hold for DPO | Confirm category for ward reference data and verify whether the field describes the ward or patient. |
| blood_bank_stock_group | blood_group, bld_grp | VARCHAR | Blood group of units in stock; not linked to any donor or patient | Operational Status | Hold for DPO | Confirm category for stock reference data. Preserve the statement that the unit is unlinked to a donor or patient. |
| home_collection_pincode | pincode, pin_code | VARCHAR | PIN codes where home sample collection is available | Operational Status | Hold for DPO | Confirm category for service coverage reference data. |
| branch_holiday_religion | religion | VARCHAR | Festival calendar a branch closure follows (Diwali -> Hindu etc.) | Operational Status | Hold for DPO | Confirm category for an organizational closure calendar and review whether religion is a plausible column name. |
| slot_booking_date | dob, dob_dt | DATE | Date of booking (DD-MM-YYYY) - when the slot was reserved | Appointment Schedule | Revise variants | Keep the booking-date concept. Hold dob and dob_dt until schema evidence supports those spellings for booking dates. |
| referring_doctor_email | contact_email, ref_email | VARCHAR | Work email of the referring doctor; visit summary is sent here | Email Address | Clarify | Specify an address assigned to an identifiable doctor. Keep a shared mailbox as a distinct case. |
| generic_attr_religion | attr_1, attr1, field_1 | VARCHAR | pt religion - captured for dietary planning in IPD kitchen | Personal Beliefs and Affiliations | Keep for candidate | Preserve description-specific category. Generic names without descriptions should become Unresolved. |
| front_desk_aadhaar_check | ref_code, ref_cd, verif_code | VARCHAR | last 4 digits of UIDAI no., checked at front desk | Aadhaar | Keep for candidate | Preserve the last-four-digit context. Generic names without descriptions should become Unresolved. |
| free_text_remarks_health | remarks, notes, comments | TEXT | free text; staff note allergies / chronic conditions here | Health Information | Keep for candidate | Use as a health-context example and add a contrasting workflow meaning. |
| misc_alternate_mobile | col7, misc, value_1 | VARCHAR | patient's alternate cell no. | Mobile Number | Keep for candidate | Keep the personal callback context. Route generic names without descriptions to review. |
| extra_info_caste | extra_info, info | VARCHAR | SC/ST/OBC/GEN - for scheme eligibility | Demographic Information | Hold for DPO | Align this mapping with the decision for caste_category. |
| minor_indicator_flag | flag, flag_1, ind | BOOLEAN | Y if patient is under 18 - guardian consent reqd | Demographic Information | Hold for DPO | Confirm the category and protection mapping for children’s data. |
| birth_year_code | yr, year_val | INTEGER | year of birth of the policy holder | Date of Birth | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| login_ref | login, user_ref, uname | VARCHAR | email id the user logs in with | Email Address | Revise variants | Use a spelling that explicitly indicates login email, such as login_email, after review. Hold login, user_ref and uname as standalone email examples. |
| device_ref | dev_ref, dvc | VARCHAR | advertising ID of the customer's phone | Digital Identifier | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| last_loc | loc, geo | VARCHAR | last known GPS position of the delivery customer (lat,long) | Location Information | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| profile_img | img, pic | BYTEA | scanned photo of the patient taken at registration | Personal Visual Information | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| intake_tag | tag, tag_1 | VARCHAR | sexual orientation, self-declared on intake form | Sexual Orientation | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| checkin_blob | blob_1, val_bin | BYTEA | fingerprint template captured at check-in kiosk | Biometric Information | Keep for candidate | Verify the described meaning and associated spellings during approval. |
| emp_misc_code | code_2, misc_cd | VARCHAR | employee's UAN (EPF) number | Employee Benefits Identifier | Keep for candidate | Verify the described meaning and associated spellings during approval. |

## 3. New contextual examples for review

| Spelling | Type | Draft description | Proposed category |
|---|---|---|---|
| remarks | TEXT | Reason the booking request was rejected | Operational Status |
| ref_code | VARCHAR | Key of the reusable reminder template | Internal Record Identifier |
| attr_1 | VARCHAR | State of this import job | Operational Status |
| qualification_level | VARCHAR | Highest credential completed by the applicant | Educational Information |
| qualification_award_year | INTEGER | Year the applicant received their qualification | Educational Information |

Match contrasting examples on name and type where realistic so the description provides the differentiating signal. Check every candidate against the full set of existing inputs and taxonomy mappings before promotion. No new category is proposed for immediate use.

## 4. Description rewrites for approval

Literal keywords appear in 181 of 181 Email Address rows for email, 307 of 307 Name rows for name, and 73 of 218 Mobile Number rows for mobile. The first rewrite batch targets repetitive phrasing. Changes are specified per original name because each associated spelling carries the same description.

| Original | Affected rows | Current description | Proposed description |
|---|---|---|---|
| email_address | 83 | Email address assigned to or provided by an employee, or provided for patient correspondence. | Address used to contact the employee or patient electronically |
| alternate_email | 53 | Alternative email address for correspondence | Secondary address for electronic correspondence |
| full_name | 76 | Individual's complete name | Given and family names of the individual in full |
| mobile_number | 69 | Mobile telephone number of the individual | Individual’s cellular telephone no. |
| aadhaar_number | 45 | Aadhaar number assigned to the individual | 12-digit UIDAI identifier assigned to the individual |
| passport_number | 63 | Passport number recorded for the individual | Travel document no. recorded for the individual |
| emergency_contact_number | 50 | Telephone number provided for emergency contact | Telephone no. to call in an emergency |

## 5. Restore missing original names and spellings

| Original | Spellings | Historical type | Historical category | Status | Sensitivity | Confidentiality | Exact recovered spellings |
|---|---|---|---|---|---|---|---|
| is_minor | 11 | BOOLEAN | Demographic Information | PII | Medium | Medium | is_minor, isMinor, IsMinor, IS_MINOR, isminor, minor_flg, minor_flag, fld_is_minor, col_is_minor, patient_is_minor, is_min |
| disability_status | 18 | UNKNOWN | Health Information | PII | High | High | disability_status, disabilityStatus, DisabilityStatus, DISABILITY_STATUS, disabilitystatus, pwd_status, disabilityStat, DisabilityStat, DISABILITY_STAT, disabilitystat, fld_disability_status, col_disability_status, disability_stat, patient_disability_status, pat_disability_status, divyang_sthiti, dis_stat, dis_sta |
| email_template_id | 5 | VARCHAR | Internal Record Identifier | Not PII | Low | Medium | email_template_id, emailTemplateId, EMAIL_TEMPLATE_ID, email_tpl_id, mail_template_id |

Candidate descriptions are “Age flag indicating whether the person is under 18”, “Disability status recorded for the individual”, and “Internal key of the reusable notification template”. Hold is_minor for the DPO mapping and disability_status until a source confirms the stored type. Review the template key meaning and the spelling list before restoring email_template_id. Restoring all eligible spellings would add up to 34 rows, giving 5,808 before other additions.

## 6. Category coverage and spelling decisions

Prioritise genuine schema concepts for Educational Information, Sexual Orientation, Organizational Identifier, Organizational Contact Information, Organizational Financial Identifier and Digital Activity Information. All six have fewer than 30 described rows, and none contains a single-spelling original. Adding case forms from the earlier 534-name proposal would therefore add no examples to these six priority categories. Defer those 534 casing expansions in this round. The table shows original-name counts, which are a proxy for concept diversity, and expanded rows. Draft adds only explicitly listed spellings and remains unreviewed.

| Category | Original names | Baseline rows | Distinct baseline spellings | Explicit draft rows |
|---|---|---|---|---|
| Educational Information | 1 | 20 | 20 | 0 |
| Organizational Identifier | 1 | 21 | 21 | 5 |
| Sexual Orientation | 1 | 21 | 21 | 2 |
| Organizational Contact Information | 3 | 21 | 21 | 14 |
| Organizational Financial Identifier | 3 | 21 | 21 | 10 |
| Digital Activity Information | 1 | 26 | 26 | 0 |
| Record Creation Timestamp | 4 | 33 | 33 | 0 |
| Professional Identifier | 5 | 37 | 37 | 0 |
| Medical Reference Information | 20 | 39 | 39 | 0 |
| Professional Information | 20 | 46 | 46 | 0 |
| Payment Metadata | 19 | 50 | 50 | 0 |
| Employee Benefits Identifier | 2 | 51 | 51 | 2 |
| Transaction Status | 20 | 51 | 51 | 0 |
| Payment Timestamp | 20 | 52 | 52 | 0 |
| Payment Transaction Identifier | 20 | 53 | 53 | 0 |
| Registration Timestamp | 6 | 55 | 54 | 0 |
| Personal Beliefs and Affiliations | 3 | 58 | 58 | 3 |
| Appointment Metadata | 3 | 64 | 64 | 0 |
| PAN | 20 | 65 | 65 | 0 |
| Insurance Information | 19 | 66 | 66 | 0 |
| Account Status | 20 | 66 | 66 | 0 |
| Personal Visual Information | 3 | 67 | 67 | 2 |
| UPI Identifier | 20 | 67 | 67 | 0 |
| Health Identifier | 5 | 68 | 68 | 0 |
| Employment Personal Information | 4 | 71 | 67 | 0 |
| Banking Information | 20 | 76 | 76 | 0 |
| Payment Card Information | 3 | 80 | 80 | 0 |
| Bank Account | 19 | 80 | 80 | 0 |
| Passport | 20 | 82 | 81 | 0 |
| Date of Birth | 17 | 86 | 83 | 2 |
| Biometric Information | 4 | 90 | 88 | 2 |
| Appointment Schedule | 3 | 92 | 92 | 2 |
| Government Identity Identifier | 4 | 94 | 94 | 0 |
| Employment Information | 3 | 105 | 104 | 0 |
| Residential Address | 18 | 112 | 110 | 0 |
| Internal Record Identifier | 1 | 114 | 114 | 2 |
| Consent Information | 5 | 122 | 122 | 0 |
| Operational Status | 20 | 131 | 127 | 9 |
| Insurance Identifier | 21 | 134 | 134 | 0 |
| Medical Diagnostic Information | 40 | 143 | 143 | 0 |
| Authentication Credentials | 6 | 145 | 145 | 0 |
| Aadhaar | 22 | 165 | 135 | 3 |
| Location Information | 23 | 167 | 167 | 2 |
| Email Address | 19 | 181 | 181 | 5 |
| Medical Timestamp Information | 56 | 196 | 196 | 0 |
| Demographic Information | 18 | 199 | 199 | 5 |
| Digital Identifier | 8 | 207 | 207 | 2 |
| Indirect Personal Identifier | 7 | 217 | 213 | 0 |
| Mobile Number | 20 | 218 | 216 | 3 |
| Financial Information | 23 | 265 | 264 | 0 |
| Family Information | 17 | 270 | 270 | 0 |
| Name | 20 | 307 | 304 | 0 |
| Health Information | 21 | 507 | 503 | 3 |

## 7. Label and data-type decisions

The current dataset carries 548 inventory-derived assignments. Keep their review and training eligibility evidence with each affected source group. The seven open conflicts below affect 170 expanded rows. PII status also differs for appointment_id, id, and patient_id.

| Original | Current category | Alternative category | Scope | Affected rows |
|---|---|---|---|---|
| appointment_id | Indirect Personal Identifier | Internal Record Identifier | Category and PII status | 24 |
| id | Internal Record Identifier | Indirect Personal Identifier | Category and PII status | 114 |
| patient_id | Indirect Personal Identifier | Internal Record Identifier | Category and PII status | 27 |
| emergency_contact_name | Family Information | Name | Category | 2 |
| is_enabled | Operational Status | Account Status | Category | 1 |
| job_title | Professional Information | Employment Information | Category | 1 |
| staff_designation | Professional Information | Employment Information | Category | 1 |

| Original | Baseline type | Inventory type |
|---|---|---|
| created_on | TIMESTAMP | VARCHAR |
| patient_record_last_updated | TIMESTAMP | VARCHAR |
| photo | BYTEA | UNKNOWN |
| salary_account_number | VARCHAR | DECIMAL |

DPO review covers caste and religion protection levels, is_minor, institution versus student identifiers for school_id, person-related timestamps and employment metadata, and the proposed Reference Data category. The existing school_id description refers to the institution. Any student identifier requires its own context. Keep category-to-status, sensitivity and confidentiality mappings as currently approved until the relevant decisions are recorded.

## 8. Proposed implementation and validation after review

1. Review the draft decisions, wording edits, restoration candidates and category priorities above.
2. Build a versioned candidate with one spelling per row. Retain an explicit context or case identifier so identical names can appear under different meanings.
3. Validate eight-column source mappings, approved types and existing associations. Check complete model inputs for conflicting labels before export and preserve all contributing original names when deduplicating.
4. Put aliases of one original, blank copies, contextual pairs and shared inputs in the same evaluation group. Check exact and normalised inputs across splits before any later model training. Audit whether connected groups permit meaningful per-category evaluation.
5. Show before-and-after category and ambiguity counts, a row-level change log, and the validation results.
