# Phase 4 contextual and negative case review

Baseline: `pii_training_dataset_restructured_updated.csv` (5,790 rows). This is an approval preview for a separate eight-column contextual dataset. No source CSV was edited.

## Proposed scope

Reviewed all 32 draft cases. Propose including 28 and deferring 4. Including the 10 prior Phase 2 contextual and coverage proposals gives **78 rows across 38 cases** and 21 categories. Each row carries one explicit spelling.

**20 rows** contrast with a master example that has the same exact spelling and type but a different category and PII status. Within the proposed set, 10 rows have at least one same-name, same-type counterpart with a different category. Examples include remarks, attr_1 and ref_code. Case and data types were compared exactly. The BOOLEAN mobile booking flag and VARCHAR personal mobile number demonstrate a cross-type contrast.

The combined comparison found zero identical name/type/description inputs carrying different categories. All proposed label tuples match the existing 53-category mapping. The holding decisions concern semantic fit or evidence for a spelling.

## Decisions on the 32 draft cases

| Case | Proposal | Spellings | Reason |
|---|---|---|---|
| company_contact_email | Include | cust_email, c_email, contact_email, email_id | Retain the explicit spellings and recorded label tuple. |
| notification_sender_email | Include | email, from_email, sender_email | Retain the explicit spellings and recorded label tuple. |
| support_contact_number | Include | mobile_no, contact_no, phone_no, mob_no | Retain the explicit spellings and recorded label tuple. |
| company_registered_address | Revise type and wording | address, addr, office_addr | Use a plausible VARCHAR office address to match the personal address data type and isolate the context contrast. |
| company_pan_ref | Clarify wording | pan_no, pan_number, pan | Use the revised description in the row preview. |
| company_settlement_account | Include | bank_account_number, acct_no, account_no | Retain the explicit spellings and recorded label tuple. |
| company_settlement_ifsc | Include | ifsc_code, ifsc | Retain the explicit spellings and recorded label tuple. |
| merchant_collection_vpa | Clarify wording | upi_id, vpa | Use the revised description in the row preview. |
| corporate_client_name | Include | customer_name, cust_name, c_name | Retain the explicit spellings and recorded label tuple. |
| specialty_clinic_name | Include | full_name, name | Retain the explicit spellings and recorded label tuple. |
| reminder_email_template | Clarify wording | email_id, mail_tpl_id | Use the revised description in the row preview. |
| booked_via_mobile_app | Include | mobile, is_mobile | Keep BOOLEAN. The personal mobile spelling is VARCHAR in the master, so this contrast also tests the type signal. |
| ward_gender_category | Defer | gender, gndr | The values describe a ward classification. Operational Status does not clearly fit reference data. |
| blood_bank_stock_group | Defer | blood_group, bld_grp | Stock groups are unlinked reference data here. The existing Operational Status assignment lacks a clear fit. |
| home_collection_pincode | Defer | pincode, pin_code | Service-area coverage is reference data. Confirm a fitting category before inclusion. |
| branch_holiday_religion | Defer | religion | This is an organizational calendar. The category fit and the source spelling religion both need evidence. |
| slot_booking_date | Revise spellings | slot_booking_date | Use slot_booking_date and omit dob and dob_dt, which suggest birth date. |
| referring_doctor_email | Clarify wording | contact_email, ref_email | Use the revised description in the row preview. |
| generic_attr_religion | Include | attr_1, attr1, field_1 | Retain the explicit spellings and recorded label tuple. |
| front_desk_aadhaar_check | Include | ref_code, ref_cd, verif_code | Retain the explicit spellings and recorded label tuple. |
| free_text_remarks_health | Include | remarks, notes, comments | Retain the explicit spellings and recorded label tuple. |
| misc_alternate_mobile | Include | col7, misc, value_1 | Retain the explicit spellings and recorded label tuple. |
| extra_info_caste | Include | extra_info, info | Retain the explicit spellings and recorded label tuple. |
| minor_indicator_flag | Include | flag, flag_1, ind | Retain the explicit spellings and recorded label tuple. |
| birth_year_code | Include | yr, year_val | Retain the explicit spellings and recorded label tuple. |
| login_ref | Revise spellings | login_email | Use login_email for the described email identity. Omit login, user_ref and uname. |
| device_ref | Clarify wording | dev_ref, dvc | Use the revised description in the row preview. |
| last_loc | Include | loc, geo | Retain the explicit spellings and recorded label tuple. |
| profile_img | Include | img, pic | Retain the explicit spellings and recorded label tuple. |
| intake_tag | Include | tag, tag_1 | Retain the explicit spellings and recorded label tuple. |
| checkin_blob | Include | blob_1, val_bin | Retain the explicit spellings and recorded label tuple. |
| emp_misc_code | Include | code_2, misc_cd | Retain the explicit spellings and recorded label tuple. |

## Exact proposed additions

| original_column_name | variation | data_type | schema_text | pii_category | pii_status | sensitivity_level | confidentiality_level | Different category in master with same spelling and type |
|---|---|---|---|---|---|---|---|---|
| company_contact_email | cust_email | VARCHAR | An email for customers to contact the company | Organizational Contact Information | Not PII | Low | Low | Email Address |
| company_contact_email | c_email | VARCHAR | An email for customers to contact the company | Organizational Contact Information | Not PII | Low | Low | Email Address |
| company_contact_email | contact_email | VARCHAR | An email for customers to contact the company | Organizational Contact Information | Not PII | Low | Low | — |
| company_contact_email | email_id | VARCHAR | An email for customers to contact the company | Organizational Contact Information | Not PII | Low | Low | Email Address |
| notification_sender_email | email | VARCHAR | noreply address outbound notifications are sent from | Organizational Contact Information | Not PII | Low | Low | Email Address |
| notification_sender_email | from_email | VARCHAR | noreply address outbound notifications are sent from | Organizational Contact Information | Not PII | Low | Low | — |
| notification_sender_email | sender_email | VARCHAR | noreply address outbound notifications are sent from | Organizational Contact Information | Not PII | Low | Low | — |
| support_contact_number | mobile_no | VARCHAR | Customer care no. of the branch, shown on website | Organizational Contact Information | Not PII | Low | Low | — |
| support_contact_number | contact_no | VARCHAR | Customer care no. of the branch, shown on website | Organizational Contact Information | Not PII | Low | Low | — |
| support_contact_number | phone_no | VARCHAR | Customer care no. of the branch, shown on website | Organizational Contact Information | Not PII | Low | Low | — |
| support_contact_number | mob_no | VARCHAR | Customer care no. of the branch, shown on website | Organizational Contact Information | Not PII | Low | Low | Mobile Number |
| company_registered_address | address | VARCHAR | Registered office mailing address of the incorporated company | Organizational Contact Information | Not PII | Low | Low | Residential Address |
| company_registered_address | addr | VARCHAR | Registered office mailing address of the incorporated company | Organizational Contact Information | Not PII | Low | Low | Residential Address |
| company_registered_address | office_addr | VARCHAR | Registered office mailing address of the incorporated company | Organizational Contact Information | Not PII | Low | Low | — |
| company_pan_ref | pan_no | VARCHAR | PAN of the incorporated company issuing the tax invoice | Organizational Financial Identifier | Not PII | Medium | High | PAN |
| company_pan_ref | pan_number | VARCHAR | PAN of the incorporated company issuing the tax invoice | Organizational Financial Identifier | Not PII | Medium | High | PAN |
| company_pan_ref | pan | VARCHAR | PAN of the incorporated company issuing the tax invoice | Organizational Financial Identifier | Not PII | Medium | High | PAN |
| company_settlement_account | bank_account_number | VARCHAR | Co. current a/c that receives NEFT payments | Organizational Financial Identifier | Not PII | Medium | High | Bank Account |
| company_settlement_account | acct_no | VARCHAR | Co. current a/c that receives NEFT payments | Organizational Financial Identifier | Not PII | Medium | High | Bank Account |
| company_settlement_account | account_no | VARCHAR | Co. current a/c that receives NEFT payments | Organizational Financial Identifier | Not PII | Medium | High | Bank Account |
| company_settlement_ifsc | ifsc_code | VARCHAR | IFSC of branch holding the company's settlement a/c | Organizational Financial Identifier | Not PII | Medium | High | Banking Information |
| company_settlement_ifsc | ifsc | VARCHAR | IFSC of branch holding the company's settlement a/c | Organizational Financial Identifier | Not PII | Medium | High | Banking Information |
| merchant_collection_vpa | upi_id | VARCHAR | VPA of the incorporated company shown on the collection QR | Organizational Financial Identifier | Not PII | Medium | High | UPI Identifier |
| merchant_collection_vpa | vpa | VARCHAR | VPA of the incorporated company shown on the collection QR | Organizational Financial Identifier | Not PII | Medium | High | — |
| corporate_client_name | customer_name | VARCHAR | Corporate client billed for the employee health plan (always a registered co.) | Organizational Identifier | Not PII | Low | Medium | — |
| corporate_client_name | cust_name | VARCHAR | Corporate client billed for the employee health plan (always a registered co.) | Organizational Identifier | Not PII | Low | Medium | Name |
| corporate_client_name | c_name | VARCHAR | Corporate client billed for the employee health plan (always a registered co.) | Organizational Identifier | Not PII | Low | Medium | Name |
| specialty_clinic_name | full_name | VARCHAR | Full name of the specialty clinic running the slot, eg Cardiac Care Centre | Organizational Identifier | Not PII | Low | Medium | Name |
| specialty_clinic_name | name | VARCHAR | Full name of the specialty clinic running the slot, eg Cardiac Care Centre | Organizational Identifier | Not PII | Low | Medium | — |
| reminder_email_template | email_id | VARCHAR | Internal key of the reusable reminder template | Internal Record Identifier | Not PII | Low | Medium | Email Address |
| reminder_email_template | mail_tpl_id | VARCHAR | Internal key of the reusable reminder template | Internal Record Identifier | Not PII | Low | Medium | — |
| booked_via_mobile_app | mobile | BOOLEAN | Y = booked thru mobile app, N = website | Operational Status | Not PII | Low | Medium | — |
| booked_via_mobile_app | is_mobile | BOOLEAN | Y = booked thru mobile app, N = website | Operational Status | Not PII | Low | Medium | — |
| slot_booking_date | slot_booking_date | DATE | Date of booking (DD-MM-YYYY) - when the slot was reserved | Appointment Schedule | PII | Medium | High | — |
| referring_doctor_email | contact_email | VARCHAR | Work inbox assigned to the individual referring doctor | Email Address | PII | Medium | High | — |
| referring_doctor_email | ref_email | VARCHAR | Work inbox assigned to the individual referring doctor | Email Address | PII | Medium | High | — |
| generic_attr_religion | attr_1 | VARCHAR | pt religion - captured for dietary planning in IPD kitchen | Personal Beliefs and Affiliations | PII | High | High | — |
| generic_attr_religion | attr1 | VARCHAR | pt religion - captured for dietary planning in IPD kitchen | Personal Beliefs and Affiliations | PII | High | High | — |
| generic_attr_religion | field_1 | VARCHAR | pt religion - captured for dietary planning in IPD kitchen | Personal Beliefs and Affiliations | PII | High | High | — |
| front_desk_aadhaar_check | ref_code | VARCHAR | last 4 digits of UIDAI no., checked at front desk | Aadhaar | PII | High | High | — |
| front_desk_aadhaar_check | ref_cd | VARCHAR | last 4 digits of UIDAI no., checked at front desk | Aadhaar | PII | High | High | — |
| front_desk_aadhaar_check | verif_code | VARCHAR | last 4 digits of UIDAI no., checked at front desk | Aadhaar | PII | High | High | — |
| free_text_remarks_health | remarks | TEXT | free text; staff note allergies / chronic conditions here | Health Information | PII | High | High | — |
| free_text_remarks_health | notes | TEXT | free text; staff note allergies / chronic conditions here | Health Information | PII | High | High | — |
| free_text_remarks_health | comments | TEXT | free text; staff note allergies / chronic conditions here | Health Information | PII | High | High | — |
| misc_alternate_mobile | col7 | VARCHAR | patient's alternate cell no. | Mobile Number | PII | Medium | High | — |
| misc_alternate_mobile | misc | VARCHAR | patient's alternate cell no. | Mobile Number | PII | Medium | High | — |
| misc_alternate_mobile | value_1 | VARCHAR | patient's alternate cell no. | Mobile Number | PII | Medium | High | — |
| extra_info_caste | extra_info | VARCHAR | SC/ST/OBC/GEN - for scheme eligibility | Demographic Information | PII | Medium | Medium | — |
| extra_info_caste | info | VARCHAR | SC/ST/OBC/GEN - for scheme eligibility | Demographic Information | PII | Medium | Medium | — |
| minor_indicator_flag | flag | BOOLEAN | Y if patient is under 18 - guardian consent reqd | Demographic Information | PII | Medium | Medium | — |
| minor_indicator_flag | flag_1 | BOOLEAN | Y if patient is under 18 - guardian consent reqd | Demographic Information | PII | Medium | Medium | — |
| minor_indicator_flag | ind | BOOLEAN | Y if patient is under 18 - guardian consent reqd | Demographic Information | PII | Medium | Medium | — |
| birth_year_code | yr | INTEGER | year of birth of the policy holder | Date of Birth | PII | High | High | — |
| birth_year_code | year_val | INTEGER | year of birth of the policy holder | Date of Birth | PII | High | High | — |
| login_ref | login_email | VARCHAR | email id the user logs in with | Email Address | PII | Medium | High | — |
| device_ref | dev_ref | VARCHAR | Advertising identifier assigned to the customer’s mobile device | Digital Identifier | PII | High | High | — |
| device_ref | dvc | VARCHAR | Advertising identifier assigned to the customer’s mobile device | Digital Identifier | PII | High | High | — |
| last_loc | loc | VARCHAR | last known GPS position of the delivery customer (lat,long) | Location Information | PII | Medium | Medium | — |
| last_loc | geo | VARCHAR | last known GPS position of the delivery customer (lat,long) | Location Information | PII | Medium | Medium | — |
| profile_img | img | BYTEA | scanned photo of the patient taken at registration | Personal Visual Information | PII | High | High | — |
| profile_img | pic | BYTEA | scanned photo of the patient taken at registration | Personal Visual Information | PII | High | High | — |
| intake_tag | tag | VARCHAR | sexual orientation, self-declared on intake form | Sexual Orientation | PII | High | High | — |
| intake_tag | tag_1 | VARCHAR | sexual orientation, self-declared on intake form | Sexual Orientation | PII | High | High | — |
| checkin_blob | blob_1 | BYTEA | fingerprint template captured at check-in kiosk | Biometric Information | PII | High | High | — |
| checkin_blob | val_bin | BYTEA | fingerprint template captured at check-in kiosk | Biometric Information | PII | High | High | — |
| emp_misc_code | code_2 | VARCHAR | employee's UAN (EPF) number | Employee Benefits Identifier | PII | High | High | — |
| emp_misc_code | misc_cd | VARCHAR | employee's UAN (EPF) number | Employee Benefits Identifier | PII | High | High | — |
| booking_rejection_remarks | remarks | TEXT | Reason the booking request was rejected | Operational Status | Not PII | Low | Medium | — |
| template_key_ref_code | ref_code | VARCHAR | Key of the reusable reminder template | Internal Record Identifier | Not PII | Low | Medium | — |
| import_job_attr | attr_1 | VARCHAR | State of this import job | Operational Status | Not PII | Low | Medium | — |
| qualification_level | qualification_level | VARCHAR | Highest credential completed by the applicant | Educational Information | PII | Medium | Medium | — |
| qualification_award_year | qualification_award_year | INTEGER | Year the applicant received their qualification | Educational Information | PII | Medium | Medium | — |
| orientation_self_description | orientation_self_description | TEXT | How the individual describes their sexual orientation | Sexual Orientation | PII | High | High | — |
| contracted_provider_org_code | contracted_provider_org_code | VARCHAR | Internal code for the incorporated provider named in the contract | Organizational Identifier | Not PII | Low | Medium | — |
| company_billing_helpdesk_email | company_billing_helpdesk_email | VARCHAR | Shared billing helpdesk inbox of the incorporated provider | Organizational Contact Information | Not PII | Low | Low | — |
| corporate_refund_account_no | corporate_refund_account_no | VARCHAR | Account to which refunds owed to the incorporated provider are paid | Organizational Financial Identifier | Not PII | Medium | High | — |
| portal_last_export_at | portal_last_export_at | TIMESTAMP | Time when the identified portal user last exported a report | Digital Activity Information | PII | High | High | — |

## Selected before-and-after meanings

| Spelling | Type | Existing or companion description | Category | Proposed description | Proposed category |
|---|---|---|---|---|---|
| cust_email | VARCHAR | Address used to contact the employee or patient electronically | Email Address | An email for customers to contact the company | Organizational Contact Information |
| account_no | VARCHAR | Number assigned to an account | Bank Account | Co. current a/c that receives NEFT payments | Organizational Financial Identifier |
| address | VARCHAR | Address recorded for the individual | Residential Address | Registered office mailing address of the incorporated company | Organizational Contact Information |
| remarks | TEXT | free text; staff note allergies / chronic conditions here | Health Information | Reason the booking request was rejected | Operational Status |
| attr_1 | VARCHAR | pt religion - captured for dietary planning in IPD kitchen | Personal Beliefs and Affiliations | State of this import job | Operational Status |
| ref_code | VARCHAR | last 4 digits of UIDAI no., checked at front desk | Aadhaar | Key of the reusable reminder template | Internal Record Identifier |

## Candidate impact by category

| Category | Master rows | Proposed additions |
|---|---|---|
| Educational Information | 20 | 2 |
| Organizational Contact Information | 21 | 15 |
| Organizational Identifier | 21 | 6 |
| Organizational Financial Identifier | 21 | 11 |
| Sexual Orientation | 21 | 3 |
| Digital Activity Information | 26 | 1 |
| Employee Benefits Identifier | 51 | 2 |
| Personal Beliefs and Affiliations | 58 | 3 |
| Personal Visual Information | 67 | 2 |
| Date of Birth | 86 | 2 |
| Biometric Information | 90 | 2 |
| Appointment Schedule | 92 | 1 |
| Internal Record Identifier | 119 | 3 |
| Operational Status | 131 | 4 |
| Aadhaar | 165 | 3 |
| Location Information | 167 | 2 |
| Email Address | 181 | 3 |
| Digital Identifier | 207 | 2 |
| Demographic Information | 210 | 5 |
| Mobile Number | 218 | 3 |
| Health Information | 507 | 3 |

Keep matched contrast pairs within the same evaluation group. Use them to check context sensitivity without placing paired spellings in separate partitions. For any blank-description derivative of a spelling with several plausible meanings, retain the Unresolved outcome. Re-run split analysis after approval because the new contrasts create additional links.
