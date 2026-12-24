# Point 5 description wording review

This preview uses the current 5,882-row master. A description is counted once per original data point, even when it appears on several spelling rows.

## Detection results

| Test | Original data points | Rows carrying those descriptions |
|---|---:|---:|
| Category wording | 374 | 2418 |
| Starts with Time when | 67 | 304 |
| Meets both tests | 25 | 148 |
| Either test | 416 | 2574 |

Category wording is an exact Unicode whole-word overlap after case folding and excluding common grammatical words. This returns 374 overlaps on the current 746 original data points. The PDF gave 342 on its reviewed snapshot and did not specify a matching rule. The prefix count matches the PDF at 67.

The first batch proposes 130 rewrites, affecting 677 rows if applied to every spelling of the original. The projected category-word count is 322, with all 67 Time when prefixes removed. The full in-memory candidate had no duplicate spelling, type and description combinations and no contradictory category labels for identical inputs.

## Timestamp rewrites

| Original data point | Category | Matched category wording | Spelling rows | Current description | Suggested description |
|---|---|---|---|---|---|
| blood_sample_collected_at | Medical Timestamp Information | — | 1 | Time when the blood sample was collected | Blood draw recorded at |
| claim_submitted_at | Financial Information | — | 30 | Time when the insurance claim was submitted | Insurance claim filing time |
| clinical_document_modified_at | Medical Timestamp Information | — | 1 | Time when the clinical document was modified | Clinical document last edited at |
| clinical_entry_timestamp | Medical Timestamp Information | — | 1 | Time when a clinical entry was recorded | Clinical entry logged at |
| clinical_notes_entered_at | Medical Timestamp Information | — | 1 | Time when clinical notes were entered | Clinical notes entered at |
| clinical_record_reviewed_at | Medical Timestamp Information | — | 1 | Time when the clinical record was reviewed | Clinical record review time |
| clinical_record_updated_at | Medical Timestamp Information | — | 1 | Time when the clinical record was updated | Clinical record update time |
| clinical_report_published_at | Medical Timestamp Information | — | 1 | Time when the clinical report was released | Release timestamp for the clinical report |
| clinical_report_submitted_at | Medical Timestamp Information | — | 1 | Time when the clinical report was submitted | Submission timestamp for the clinical report |
| collected_at | Medical Timestamp Information | — | 28 | Time when the laboratory specimen was collected | Laboratory specimen collection time |
| consent_withdrawn_at | Consent Information | consent | 22 | Time when consent was withdrawn | Withdrawal of consent recorded at |
| created_at | Record Creation Timestamp | record | 30 | Time when the appointment record was created by the system | System creation time for the appointment record |
| created_on | Record Creation Timestamp | record | 1 | Time when the corresponding record was created | Creation time for the associated record |
| diagnostic_report_reviewed_at | Medical Timestamp Information | — | 1 | Time when the diagnostic report was reviewed | Diagnostic report review timestamp |
| diagnostic_sample_received_at | Medical Timestamp Information | — | 1 | Time when the diagnostic sample was received | Diagnostic sample receipt timestamp |
| enrollment_timestamp | Registration Timestamp | — | 1 | Time when the individual completed enrollment | Enrollment completion time for the individual |
| lab_report_generated_at | Medical Timestamp Information | — | 1 | Time when the laboratory report was generated | Laboratory report generated at |
| lab_result_reported_at | Medical Timestamp Information | — | 1 | Time when the laboratory result was reported | Reporting timestamp for the laboratory result |
| laboratory_report_verified_at | Medical Timestamp Information | — | 1 | Time when the laboratory report was verified | Laboratory report verification time |
| laboratory_sample_collected_at | Medical Timestamp Information | — | 1 | Time when the laboratory sample was collected | Collection timestamp for the laboratory sample |
| medical_document_released_at | Medical Timestamp Information | medical | 1 | Time when the medical document was released | Release timestamp for the care document |
| medical_document_signed_at | Medical Timestamp Information | medical | 1 | Time when the medical document was signed | Signing time for the care document |
| medical_file_modified_at | Medical Timestamp Information | medical | 1 | Time when the medical file was modified | Last modification time for the care file |
| medical_file_uploaded_at | Medical Timestamp Information | medical | 1 | Time when the medical file was uploaded | Upload timestamp for the care file |
| medical_history_updated_at | Medical Timestamp Information | medical | 25 | Time when the medical history was updated | Care history last updated at |
| medical_record_accessed_at | Medical Timestamp Information | medical | 1 | Time when the medical record was accessed | Access timestamp for the care record |
| medical_record_archived_at | Medical Timestamp Information | medical | 1 | Time when the medical record was archived | Archive timestamp for the care record |
| medical_report_issued_at | Medical Timestamp Information | medical | 1 | Time when the medical report was issued | Issue timestamp for the care report |
| medical_report_uploaded_at | Medical Timestamp Information | medical | 1 | Time when the medical report was uploaded | Upload time for the care report |
| member_created_at | Registration Timestamp | — | 1 | Time when the membership record was created | Creation timestamp for the membership record |
| patient_history_recorded_at | Medical Timestamp Information | — | 1 | Time when the patient's history was recorded | Patient history recorded at |
| patient_history_updated_at | Medical Timestamp Information | — | 1 | Time when the patient's history was updated | Patient history update time |
| patient_record_last_updated | Medical Timestamp Information | — | 1 | Time when the patient record was last modified | Last modification timestamp for the patient record |
| patient_record_verified_at | Medical Timestamp Information | — | 1 | Time when the patient's record was verified | Verification time for the patient record |
| patient_report_accessed_at | Medical Timestamp Information | — | 1 | Time when the patient's report was accessed | Access timestamp for the patient's report |
| patient_report_signed_at | Medical Timestamp Information | — | 1 | Time when the patient's report was signed | Signing time for the patient's report |
| patient_sample_collection_time | Medical Timestamp Information | — | 1 | Time when the patient's sample was collected | Collection time for the patient's sample |
| payment_authorized_at | Payment Timestamp | payment | 1 | Time when the payment was authorized | Funds transfer authorised at |
| payment_captured_at | Payment Timestamp | payment | 1 | Time when the authorized payment was captured | Capture timestamp for the authorised charge |
| payment_completed_at | Payment Timestamp | payment | 1 | Time when the payment was completed | Completion timestamp for the transfer of funds |
| payment_confirmation_timestamp | Payment Timestamp | payment | 1 | Time when the payment was confirmed | Confirmation time for the transfer of funds |
| payment_expiry_timestamp | Payment Timestamp | payment | 1 | Time when the payment or payment request expires | Expiry of the transfer or its request |
| payment_failure_timestamp | Payment Timestamp | payment | 1 | Time when the payment failed | Timestamp of the failed funds transfer |
| payment_initiated_at | Payment Timestamp | payment | 1 | Time when the payment was initiated | Start time for the transfer of funds |
| payment_processed_at | Payment Metadata | payment | 1 | Time when the payment was processed | Processing timestamp for the transfer of funds |
| payment_received_at | Payment Timestamp | payment | 1 | Time when the payment was received | Funds received at |
| payment_settled_at | Payment Timestamp | payment | 1 | Time when the payment was settled | Funds transfer settled at |
| payment_verified_at | Payment Timestamp | payment | 1 | Time when the payment was verified | Verification timestamp for the transfer of funds |
| record_created_at | Record Creation Timestamp | record | 1 | Time when the database record was created | Database entry creation timestamp |
| refund_initiated_at | Payment Timestamp | — | 1 | Time when the refund was initiated | Refund initiated at |
| refund_processed_at | Payment Timestamp | — | 1 | Time when the refund was processed | Refund processing timestamp |
| registered_at | Registration Timestamp | registration | 50 | Time when the patient's registration was completed | Patient enrolment completed at |
| report_generated_at | Medical Timestamp Information | — | 1 | Time when the report was generated | Generation timestamp for the report |
| report_release_timestamp | Medical Timestamp Information | — | 1 | Time when the report was released | Report released at |
| reported_at | Medical Timestamp Information | — | 26 | Time when the result or record was reported | Reporting timestamp for the result or record |
| result_published_at | Medical Timestamp Information | — | 1 | Time when the result was published | Publication timestamp for the result |
| sample_collection_time | Medical Timestamp Information | — | 1 | Time when the sample was collected | Collection timestamp for the sample |
| sample_drawn_at | Medical Timestamp Information | — | 1 | Time when the sample was drawn | Sample draw timestamp |
| specimen_collected_at | Medical Timestamp Information | — | 1 | Time when the clinical specimen was collected | Collection time for the clinical specimen |
| swab_collection_timestamp | Medical Timestamp Information | — | 1 | Time when the swab specimen was collected | Swab specimen collection time |
| test_ordered_at | Medical Timestamp Information | — | 34 | Time when the test was ordered | Order timestamp for the test |
| test_report_finalized_at | Medical Timestamp Information | — | 1 | Time when the test report was finalized | Finalisation time for the test report |
| test_specimen_received_at | Medical Timestamp Information | — | 1 | Time when the test specimen was received | Receipt time for the test specimen |
| transaction_processed_at | Payment Timestamp | — | 1 | Time when the transaction was processed | Processing timestamp for this financial operation |
| transaction_recorded_at | Payment Timestamp | — | 1 | Time when the transaction was recorded | Timestamp this financial operation was logged |
| urine_collection_timestamp | Medical Timestamp Information | — | 1 | Time when the urine specimen was collected | Urine specimen collection time |
| portal_last_export_at | Digital Activity Information | — | 1 | Time when the identified portal user last exported a report | Most recent report export by the identified portal user |

## Proposed category wording rewrites

| Original data point | Category | Matched category wording | Spelling rows | Current description | Suggested description |
|---|---|---|---|---|---|
| aadhaar_card_id | Aadhaar | aadhaar | 1 | Identifier associated with an Aadhaar card | Identifier linked to the UIDAI identity card |
| aadhaar_document_number | Aadhaar | aadhaar | 1 | Number recorded for an Aadhaar identity document | Number recorded on the UIDAI identity document |
| aadhaar_enrolment_id | Aadhaar | aadhaar | 1 | Reference assigned during Aadhaar enrolment | Reference issued during enrolment with UIDAI |
| aadhaar_reference | Aadhaar | aadhaar | 1 | Reference associated with an Aadhaar credential | Reference linked to the UIDAI credential |
| aadhaar_vid | Aadhaar | aadhaar | 29 | Virtual identifier associated with the Aadhaar credential | Virtual ID linked to the UIDAI credential |
| aadhar_number | Aadhaar | aadhaar | 52 | Individual's Aadhaar identification number | The individual's UIDAI identity number |
| account_active | Account Status | account | 1 | Indicates whether the account is active | Whether the account can currently be used |
| account_locked | Account Status | account | 1 | Indicates whether the account is locked | Whether access to the account is locked |
| account_registration_email | Email Address | address, email | 1 | Email address provided during account registration | Electronic inbox supplied at account sign-up |
| account_status_code | Account Status | account, status | 1 | Code representing the current account status | Code for the account's current state |
| account_suspended | Account Status | account | 1 | Indicates whether the account is suspended | Whether use of the account is suspended |
| attending_physician | Name | name | 33 | Name of the physician overseeing the clinical case | Given names and surname of the clinician overseeing the case |
| bank_account_number | Bank Account | account | 62 | Account number used for the individual's banking transactions | Personal a/c no. used for banking |
| beneficiary_full_name | Name | name | 1 | Complete name of the beneficiary | Beneficiary's given names and surname in full |
| billing_contact_email | Email Address | address, email | 1 | Email address used for billing correspondence | Electronic inbox used for billing correspondence |
| billing_transaction_reference | Payment Transaction Identifier | transaction | 1 | Transaction reference associated with the billing record | Reference used to trace the movement of funds on the bill |
| contact_address | Residential Address | address, residential | 32 | Residential address provided for the emergency contact | Where the designated emergency contact lives |
| contact_person_name | Name | name | 30 | Name of the person listed as an emergency contact | Given names and surname of the designated emergency contact |
| current_account_number | Bank Account | account, bank | 1 | Number assigned to a current bank account | No. assigned to a current a/c at the bank |
| current_residential_address | Residential Address | address | 1 | Address where the individual currently resides | Where the individual currently lives |
| deposit_account_number | Bank Account | account | 1 | Number assigned to a deposit account | No. assigned to the deposit a/c |
| doctor_email_address | Email Address | address, email | 1 | Email address used to contact the doctor | Electronic inbox for correspondence with the doctor |
| emergency_contact_email | Email Address | address, email | 1 | Email address used to contact the designated emergency contact | Electronic inbox for the designated emergency contact |
| employee_current_address | Residential Address | address | 1 | Address where the employee currently resides | Where the employee currently lives |
| employee_first_name | Name | name | 1 | Given name of the employee | Given names recorded for the employee |
| employee_last_name | Name | name | 1 | Family name of the employee | Employee's surname |
| employee_mobile_contact | Mobile Number | mobile, number | 1 | Mobile telephone number of the employee | Employee's cellular contact no. |
| employee_passport_number | Passport | passport | 1 | Number recorded on the employee's passport | Travel document no. printed on the employee's credential |
| employee_work_email | Email Address | address, email | 1 | Email address used by the employee for work | Electronic inbox used by the employee for work |
| gateway_transaction_reference | Payment Transaction Identifier | payment, transaction | 1 | Transaction reference assigned by a payment gateway | Reference returned by the processor for the transfer |
| insurance_member_name | Name | name | 1 | Name of the insured member | Given names and surname of the insured member |
| masked_aadhaar | Aadhaar | aadhaar | 21 | Aadhaar number with some digits concealed | UIDAI identity number with some digits concealed |
| pan_document_number | PAN | pan | 1 | PAN recorded from the individual's tax document | Tax identifier recorded from the individual's document |
| pan_enrollment_reference | PAN | pan | 1 | Reference associated with a PAN enrolment process | Reference for enrolment for the tax identifier |
| pan_verification_number | PAN | pan | 1 | Number associated with a PAN verification process | Number tied to verification of the tax identifier |
| passport_application_number | Passport | passport | 1 | Reference number assigned to a passport application | Reference assigned to the travel document application |
| passport_verification_id | Passport | passport | 1 | Identifier associated with passport verification | Reference associated with checking the travel document |
| patient_contact_email | Email Address | address, email | 1 | Email address used to contact the patient | Electronic inbox used to reach the patient |
| patient_first_name | Name | name | 1 | Given name of the patient | Patient's given names |
| patient_flat_address | Residential Address | address | 1 | Flat or apartment address recorded for the patient | Patient's flat or unit details |
| patient_house_address | Residential Address | address | 1 | House address recorded for the patient | Patient's house and street details |
| patient_last_name | Name | name | 1 | Family name of the patient | Patient's surname |
| patient_notification_email | Email Address | address, email | 1 | Email address used to send patient notifications | Electronic inbox that receives the patient's notifications |
| patient_passport_number | Passport | passport | 1 | Number recorded on the patient's passport | Travel document no. printed on the patient's credential |
| payment_transaction_number | Payment Transaction Identifier | payment, transaction | 1 | Number identifying a payment transaction | Number used to trace the transfer of funds |
| policyholder_full_name | Name | name | 1 | Full name of the insurance policyholder | Given names and surname of the insurance policyholder |
| refund_transaction_id | Payment Transaction Identifier | identifier, transaction | 1 | Identifier assigned to a refund transaction | Reference assigned to the refund |
| registered_email_address | Email Address | address, email | 1 | Email address recorded during registration | Electronic inbox supplied at registration |
| registered_mobile_number | Mobile Number | mobile, number | 1 | Mobile telephone number recorded during registration | Cellular contact no. supplied at registration |
| residential_address_line_1 | Residential Address | address, residential | 1 | First line of the individual's residential address | First line of the individual's home location |
| residential_address_line_2 | Residential Address | address, residential | 1 | Second line of the individual's residential address | Second line of the individual's home location |
| salary_account_number | Bank Account | account, bank | 1 | Bank account number designated for salary deposits | A/c no. designated for salary deposits |
| secondary_contact_email | Email Address | address, email | 1 | Secondary email address used for correspondence | Secondary inbox used for electronic correspondence |
| staff_email | Email Address | address, email | 29 | Email address associated with the staff member | Electronic inbox linked to the staff member |
| staff_full_name | Name | name | 28 | Complete name of the staff member | Given names and surname of the staff member in full |
| transaction_approved | Transaction Status | transaction | 1 | Indicates whether the transaction was approved | Whether the transfer was approved |
| transaction_failed | Transaction Status | transaction | 1 | Indicates whether the transaction failed | Whether the transfer failed |
| transaction_final_status | Transaction Status | status, transaction | 1 | Final recorded status of the transaction | Final recorded outcome of the transfer |
| transaction_pending | Transaction Status | status, transaction | 1 | Recorded pending status of the transaction | Whether the transfer is recorded as pending |
| transaction_reference_id | Payment Transaction Identifier | identifier, transaction | 1 | Identifier assigned to the financial transaction | Reference assigned to the transfer of funds |
| transaction_tracking_number | Payment Transaction Identifier | transaction | 1 | Number used to track the transaction | Tracking number for the transfer |
| verified_mobile_number | Mobile Number | mobile, number | 1 | Mobile telephone number recorded as verified | Cellular contact no. recorded as verified |
| login_ref | Email Address | email | 4 | email id the user logs in with | Electronic inbox used as the sign-in credential |

## Other category-word matches

These rows are listed for review. A shared word alone can describe the field accurately. Decide whether the remaining description needs an edit after checking its meaning.

| Original data point | Category | Matched category wording | Spelling rows | Current description | Suggested description |
|---|---|---|---|---|---|
| aadhaar_reference_id | Aadhaar | aadhaar | 1 | Identifier used to reference an Aadhaar credential | Review in a later batch |
| aadhaar_reference_no | Aadhaar | aadhaar | 1 | Reference number associated with an Aadhaar credential | Review in a later batch |
| aadhaar_uid | Aadhaar | aadhaar | 1 | Unique identity number associated with Aadhaar | Review in a later batch |
| aadhaar_verification_number | Aadhaar | aadhaar | 1 | Number used in an Aadhaar verification process | Review in a later batch |
| abha_id | Health Identifier | health, identifier | 64 | Identifier assigned to the individual's health account | Review in a later batch |
| abha_number | Health Identifier | identifier | 1 | ABHA identifier assigned to the individual | Review in a later batch |
| account_deactivated | Account Status | account, status | 1 | Recorded deactivation status of the account | Review in a later batch |
| account_disabled | Account Status | account, status | 1 | Recorded disabled status of the account | Review in a later batch |
| account_enabled | Account Status | account | 1 | Indicates whether the account is enabled | Review in a later batch |
| account_expired | Account Status | account, status | 1 | Recorded expiry status of the account | Review in a later batch |
| account_holder_number | Bank Account | account | 1 | Number identifying the account holder | Review in a later batch |
| account_identifier | Bank Account | account | 1 | Identifier assigned to an account | Review in a later batch |
| account_no | Bank Account | account | 1 | Number assigned to an account | Review in a later batch |
| account_reference_number | Bank Account | account | 1 | Reference number used to identify an account | Review in a later batch |
| account_validity_status | Account Status | account | 1 | Indicates whether the account is valid | Review in a later batch |
| account_verified | Account Status | account | 1 | Indicates whether the account has been verified | Review in a later batch |
| address | Residential Address | address | 64 | Address recorded for the individual | Review in a later batch |
| advertising_id | Digital Identifier | identifier | 27 | Device identifier used for advertising attribution | Review in a later batch |
| alternate_email | Email Address | address | 53 | Secondary address for electronic correspondence | Review in a later batch |
| appointment_date | Appointment Schedule | appointment | 31 | Date scheduled for the healthcare appointment | Review in a later batch |
| appointment_type | Appointment Metadata | appointment | 1 | Administrative type of the appointment | Review in a later batch |
| bank_identifier_code | Banking Information | banking | 1 | Code identifying a banking institution | Review in a later batch |
| bank_routing_code | Banking Information | banking | 1 | Code used to route payments through the banking system | Review in a later batch |
| banking_account_id | Bank Account | account | 1 | Identifier assigned to a banking account | Review in a later batch |
| beneficiary_account_no | Bank Account | account, bank | 1 | Bank account number of the beneficiary | Review in a later batch |
| beneficiary_account_number | Bank Account | account, bank | 1 | Bank account number of the beneficiary | Review in a later batch |
| beneficiary_bank_number | Bank Account | bank | 1 | Bank-related number recorded for the beneficiary | Review in a later batch |
| beneficiary_policy_number | Insurance Identifier | insurance | 1 | Insurance policy number associated with the beneficiary | Review in a later batch |
| beneficiary_upi_address | UPI Identifier | upi | 1 | UPI payment address of the beneficiary | Review in a later batch |
| beneficiary_upi_id | UPI Identifier | identifier, upi | 1 | UPI identifier of the beneficiary | Review in a later batch |
| billing_contact_number | Mobile Number | number | 1 | Telephone number used for billing correspondence | Review in a later batch |
| billing_upi_reference | UPI Identifier | upi | 1 | UPI address associated with the billing payment | Review in a later batch |
| birth_date | Date of Birth | birth, date | 1 | Birth date recorded for the individual | Review in a later batch |
| birth_date_record | Date of Birth | birth, date | 1 | Recorded date of birth of the individual | Review in a later batch |
| birth_day_date | Date of Birth | date | 1 | Calendar date on which the individual was born | Review in a later batch |
| card_expiry | Payment Card Information | card, payment | 27 | Month and year when the payment card expires | Review in a later batch |
| card_number | Payment Card Information | card, payment | 27 | Number printed on the payment card | Review in a later batch |
| claim_approval_status | Insurance Information | insurance | 1 | Approval stage of the insurance claim | Review in a later batch |
| claim_reference_number | Insurance Identifier | insurance | 32 | Reference assigned to the submitted insurance claim | Review in a later batch |
| clinical_reference_code | Medical Reference Information | information, reference | 1 | Code used to reference clinical information | Review in a later batch |
| clinical_reference_range | Medical Reference Information | reference | 1 | Expected reference range for a clinical measurement | Review in a later batch |
| consent_id | Consent Information | consent | 28 | Reference assigned to the recorded consent decision | Review in a later batch |
| consent_manager_id | Consent Information | consent | 27 | Identifier associated with the consent manager | Review in a later batch |
| consent_purpose | Consent Information | consent | 24 | Purpose for which consent was requested | Review in a later batch |
| consent_timestamp | Consent Information | consent | 21 | Time associated with the recorded consent decision | Review in a later batch |
| contact_phone_number | Mobile Number | number | 33 | Telephone number provided for the emergency contact | Review in a later batch |
| cookie_id | Digital Identifier | identifier | 27 | Identifier stored in the browser cookie | Review in a later batch |
| coverage_certificate_id | Insurance Identifier | identifier, insurance | 1 | Identifier assigned to a certificate of insurance coverage | Review in a later batch |
| created_timestamp | Record Creation Timestamp | record, timestamp | 1 | Timestamp assigned when the record was created | Review in a later batch |
| customer_deposit_account | Bank Account | account | 1 | Deposit account associated with the customer | Review in a later batch |
| customer_upi_reference | UPI Identifier | upi | 1 | UPI reference associated with the customer | Review in a later batch |
| cvv | Payment Card Information | card, payment | 26 | Verification code associated with the payment card | Review in a later batch |
| date_of_birth | Date of Birth | date | 70 | Date on which the individual was born | Review in a later batch |
| date_of_birth_patient | Date of Birth | date | 1 | Date on which the patient was born | Review in a later batch |
| date_of_birth_verified | Date of Birth | birth, date | 1 | Date of birth recorded as verified | Review in a later batch |
| deductible_amount | Insurance Information | insurance | 1 | Amount payable before applicable insurance coverage takes effect | Review in a later batch |
| device_id | Digital Identifier | identifier | 27 | Identifier assigned to the connected device | Review in a later batch |
| diagnostic_assessment | Medical Diagnostic Information | diagnostic | 1 | Assessment recorded as part of diagnostic evaluation | Review in a later batch |
| diagnostic_comments | Medical Diagnostic Information | diagnostic | 34 | Observations recorded during diagnostic interpretation | Review in a later batch |
| diagnostic_conclusion | Medical Diagnostic Information | diagnostic | 1 | Conclusion documented following diagnostic evaluation | Review in a later batch |
| diagnostic_findings | Medical Diagnostic Information | diagnostic | 1 | Findings documented during diagnostic evaluation | Review in a later batch |
| diagnostic_order_reference | Medical Reference Information | reference | 1 | Reference identifying a diagnostic order | Review in a later batch |
| dob | Date of Birth | birth, date | 1 | Individual's birth date | Review in a later batch |
| dob_value | Date of Birth | birth, date | 1 | Recorded date of birth of the individual | Review in a later batch |
| doctor_contact_number | Mobile Number | number | 1 | Telephone number used to contact the doctor | Review in a later batch |
| doctor_name | Name | name | 29 | Name of the treating doctor | Review in a later batch |
| email_address | Email Address | address | 83 | Address used to contact the employee or patient electronically | Review in a later batch |
| email_contact_reference | Email Address | email | 1 | Reference associated with an email contact | Review in a later batch |
| emergency_contact_person_name | Name | name | 1 | Name of the person designated for emergency contact | Review in a later batch |
| emergency_mobile_number | Mobile Number | mobile, number | 1 | Mobile telephone number designated for emergencies | Review in a later batch |
| employee_account_number | Bank Account | account | 1 | Account number associated with the employee | Review in a later batch |
| employee_bank_account | Bank Account | account, bank | 1 | Bank account associated with the employee | Review in a later batch |
| employee_birth_date | Date of Birth | birth, date | 1 | Birth date recorded for the employee | Review in a later batch |
| employee_contact_number | Mobile Number | number | 1 | Telephone number used to contact the employee | Review in a later batch |
| employee_dob | Date of Birth | date | 1 | Date on which the employee was born | Review in a later batch |
| employee_mailing_address | Residential Address | address | 1 | Address used for employee correspondence | Review in a later batch |
| employee_pan_identifier | PAN | pan | 1 | PAN identifier associated with the employee | Review in a later batch |
| employee_passport_id | Passport | passport | 1 | Identifier associated with the employee's passport | Review in a later batch |
| employee_residential_location | Location Information | location | 1 | Residential location recorded for the employee | Review in a later batch |
| employee_upi_id | UPI Identifier | identifier, upi | 1 | UPI payment identifier associated with the employee | Review in a later batch |
| esic_number | Employee Benefits Identifier | employee, identifier | 26 | Identifier associated with employee state insurance | Review in a later batch |
| family_member_date_of_birth | Family Information | family | 1 | Date of birth of the family member | Review in a later batch |
| family_member_name | Family Information | family | 1 | Name of the family member | Review in a later batch |
| family_relationship | Family Information | family | 1 | Relationship between the individual and the family member | Review in a later batch |
| financial_asset_value | Financial Information | financial | 1 | Monetary value of financial assets | Review in a later batch |
| financial_liability_value | Financial Information | financial | 1 | Monetary value of financial liabilities | Review in a later batch |
| financial_transaction_id | Payment Transaction Identifier | identifier, transaction | 1 | Identifier assigned to a financial transaction | Review in a later batch |
| foreign_passport_number | Passport | passport | 1 | Number recorded on a foreign passport | Review in a later batch |
| fund_transfer_account | Bank Account | account | 1 | Account associated with a funds transfer | Review in a later batch |
| gateway_payment_id | Payment Transaction Identifier | identifier, payment | 1 | Payment identifier assigned by a payment gateway | Review in a later batch |
| geohash | Location Information | location | 17 | Encoded representation of a geographic location | Review in a later batch |
| health_id_number | Health Identifier | health, identifier | 1 | Identifier assigned to the individual's health profile | Review in a later batch |
| health_insurance_id | Insurance Identifier | identifier | 58 | Identifier associated with the individual's health coverage | Review in a later batch |
| health_insurance_policy_id | Insurance Identifier | identifier, insurance | 1 | Identifier assigned to a health insurance policy | Review in a later batch |
| health_plan_member_id | Insurance Identifier | identifier | 1 | Identifier assigned to a member of a health plan | Review in a later batch |
| health_policy_reference | Insurance Identifier | insurance | 1 | Reference associated with a health insurance policy | Review in a later batch |
| home_address_line | Residential Address | address | 1 | Address line associated with the individual's home | Review in a later batch |
| id | Internal Record Identifier | identifier, record | 93 | Row identifier assigned to an appointment, billing, employee, laboratory report or patient record. | Review in a later batch |
| imaging_findings_summary | Medical Diagnostic Information | medical | 1 | Summary of findings from medical imaging | Review in a later batch |
| imaging_report_conclusion | Medical Diagnostic Information | medical | 1 | Conclusion documented in a medical imaging report | Review in a later batch |
| individual_birth_date | Date of Birth | date | 1 | Date on which the individual was born | Review in a later batch |
| individual_birthdate | Date of Birth | birth, date | 1 | Recorded birth date of the individual | Review in a later batch |
| individual_demographic_profile | Demographic Information | demographic | 1 | Recorded demographic characteristics of the individual | Review in a later batch |
| individual_passport_reference | Passport | passport | 1 | Reference associated with the individual's passport | Review in a later batch |
| insurance_account_identifier | Insurance Identifier | identifier, insurance | 1 | Identifier associated with an insurance account | Review in a later batch |
| insurance_benefit_details | Insurance Information | insurance | 1 | Details of benefits available under insurance coverage | Review in a later batch |
| insurance_card_number | Insurance Identifier | insurance | 1 | Number recorded on an insurance card | Review in a later batch |
| insurance_certificate_number | Insurance Identifier | insurance | 1 | Number assigned to an insurance certificate | Review in a later batch |
| insurance_company | Insurance Information | insurance | 1 | Insurance company associated with the coverage | Review in a later batch |
| insurance_company_name | Insurance Information | insurance | 1 | Name of the insurance company associated with the coverage | Review in a later batch |
| insurance_contact_email | Email Address | address, email | 1 | Email address recorded for insurance correspondence | Review in a later batch |
| insurance_contact_number | Mobile Number | number | 1 | Telephone number recorded for insurance correspondence | Review in a later batch |
| insurance_contract_number | Insurance Identifier | insurance | 1 | Number identifying an insurance contract | Review in a later batch |
| insurance_plan_name | Insurance Information | insurance | 1 | Name of the insurance plan | Review in a later batch |
| insurance_premium_amount | Insurance Information | insurance | 1 | Monetary premium payable for insurance coverage | Review in a later batch |
| invoice_payment_date | Payment Timestamp | payment | 1 | Date when the invoice payment occurred | Review in a later batch |
| is_account_locked | Account Status | account | 1 | Indicates whether the account is locked | Review in a later batch |
| is_account_verified | Account Status | account | 1 | Indicates whether the account has been verified | Review in a later batch |
| is_active | Account Status | account | 47 | Indicates whether the account is active | Review in a later batch |
| is_transaction_reversed | Transaction Status | transaction | 1 | Indicates whether the transaction has been reversed | Review in a later batch |
| is_transaction_successful | Transaction Status | transaction | 1 | Indicates whether the transaction succeeded | Review in a later batch |
| laboratory_accession_reference | Medical Reference Information | reference | 1 | Reference assigned during laboratory specimen accession | Review in a later batch |
| laboratory_report_reference | Medical Reference Information | reference | 1 | Reference identifying a laboratory report | Review in a later batch |
| latitude | Location Information | location | 18 | Latitude coordinate of the recorded location | Review in a later batch |
| login_id | Digital Identifier | identifier | 28 | Identifier entered during account authentication | Review in a later batch |
| longitude | Location Information | location | 13 | Longitude coordinate of the recorded location | Review in a later batch |
| medical_archive_reference | Medical Reference Information | medical, reference | 1 | Reference associated with an archived medical record | Review in a later batch |
| medical_assessment_notes | Medical Diagnostic Information | medical | 1 | Notes documenting a medical assessment | Review in a later batch |
| medical_document_reference | Medical Reference Information | medical, reference | 1 | Reference identifying a medical document | Review in a later batch |
| medical_episode_identifier | Medical Reference Information | medical, reference | 1 | Reference assigned to the episode of medical care | Review in a later batch |
| medical_record_linkage_id | Medical Reference Information | medical | 1 | Identifier used to link related medical records | Review in a later batch |
| medical_report_impression | Medical Diagnostic Information | medical | 1 | Clinical impression documented in a medical report | Review in a later batch |
| medical_speciality | Professional Information | professional | 1 | Medical specialty associated with the professional role | Review in a later batch |
| member_coverage_identifier | Insurance Identifier | identifier, insurance | 1 | Identifier associated with a member's insurance coverage | Review in a later batch |
| member_date_of_birth | Date of Birth | birth, date | 1 | Date of birth of the member | Review in a later batch |
| member_dob | Date of Birth | birth, date | 1 | Recorded birth date of the member | Review in a later batch |
| member_policy_reference | Insurance Identifier | insurance | 1 | Reference associated with the member's insurance policy | Review in a later batch |
| membership_status | Account Status | status | 1 | Current status of the membership | Review in a later batch |
| merchant_transaction_reference | Payment Transaction Identifier | transaction | 1 | Transaction reference associated with the merchant | Review in a later batch |
| merchant_upi_identifier | UPI Identifier | identifier, upi | 1 | UPI payment identifier of the merchant | Review in a later batch |
| mpin | Authentication Credentials | authentication | 23 | Numeric passcode configured for mobile authentication | Review in a later batch |
| national_health_id | Health Identifier | health, identifier | 1 | Identifier assigned under the national health system | Review in a later batch |
| next_of_kin_phone | Mobile Number | number | 1 | Telephone number of the next of kin | Review in a later batch |
| nominee_contact_number | Mobile Number | number | 22 | Telephone number of the designated nominee | Review in a later batch |
| nominee_name | Name | name | 23 | Name of the designated nominee | Review in a later batch |
| normal_range | Medical Reference Information | reference | 1 | Expected reference interval for the laboratory measurement | Review in a later batch |
| official_email_id | Email Address | address, email | 1 | Email address used for official correspondence | Review in a later batch |
| otp_code | Authentication Credentials | authentication | 22 | Temporary verification code issued during authentication | Review in a later batch |
| pan_card_id | PAN | pan | 1 | Identifier associated with a PAN card | Review in a later batch |
| pan_card_reference | PAN | pan | 1 | Reference associated with a PAN card | Review in a later batch |
| pan_record_number | PAN | pan | 1 | Number identifying a PAN-related record | Review in a later batch |
| passport_card_reference | Passport | passport | 1 | Reference associated with a passport card | Review in a later batch |
| passport_document_reference | Passport | passport | 1 | Reference identifying a passport document | Review in a later batch |
| passport_enrollment_id | Passport | passport | 1 | Identifier associated with passport enrolment | Review in a later batch |
| passport_holder_identifier | Passport | passport | 1 | Identifier associated with the passport holder | Review in a later batch |
| passport_id | Passport | passport | 1 | Identifier associated with a passport | Review in a later batch |
| passport_identity_number | Passport | passport | 1 | Identity number associated with a passport | Review in a later batch |
| passport_record_number | Passport | passport | 1 | Number identifying a passport record | Review in a later batch |
| passport_registration_reference | Passport | passport | 1 | Reference associated with passport registration | Review in a later batch |
| patient_aadhaar_id | Aadhaar | aadhaar | 1 | Aadhaar identifier associated with the patient | Review in a later batch |
| patient_abha_number | Health Identifier | identifier | 1 | ABHA identifier associated with the patient | Review in a later batch |
| patient_account_reference | Bank Account | account | 1 | Reference associated with the patient's account | Review in a later batch |
| patient_allergy_information | Health Information | information | 1 | Recorded information about the patient's allergies | Review in a later batch |
| patient_alternate_phone | Mobile Number | number | 1 | Alternative telephone number for the patient | Review in a later batch |
| patient_area_code | Location Information | location | 1 | Area code associated with the patient's contact or location record | Review in a later batch |
| patient_bank_account | Bank Account | account, bank | 1 | Bank account associated with the patient | Review in a later batch |
| patient_birthdate | Date of Birth | birth, date | 1 | Birth date recorded for the patient | Review in a later batch |
| patient_coverage_category | Insurance Information | insurance | 1 | Category of insurance coverage recorded for the patient | Review in a later batch |
| patient_coverage_id | Insurance Identifier | identifier, insurance | 1 | Identifier associated with the patient's insurance coverage | Review in a later batch |
| patient_coverage_type | Insurance Information | insurance | 1 | Type of insurance coverage recorded for the patient | Review in a later batch |
| patient_encounter_reference | Medical Reference Information | reference | 1 | Reference identifying a patient encounter | Review in a later batch |
| patient_history_reference | Medical Reference Information | medical, reference | 1 | Reference associated with the patient's medical history | Review in a later batch |
| patient_insurance_reference | Insurance Identifier | insurance | 1 | Reference associated with the patient's insurance coverage | Review in a later batch |
| patient_local_address | Residential Address | address | 1 | Local address recorded for the patient | Review in a later batch |
| patient_location_coordinates | Location Information | location | 1 | Geographic coordinates associated with the patient's location | Review in a later batch |
| patient_notification_number | Mobile Number | number | 1 | Telephone number used to send patient notifications | Review in a later batch |
| patient_passport_no | Passport | passport | 1 | Number recorded on the patient's passport | Review in a later batch |
| patient_policy_number | Insurance Identifier | insurance | 1 | Insurance policy number associated with the patient | Review in a later batch |
| patient_postal_residence | Residential Address | address, residential | 1 | Residential address recorded for postal correspondence with the patient | Review in a later batch |
| patient_primary_phone | Mobile Number | number | 1 | Primary telephone number used to contact the patient | Review in a later batch |
| patient_registered_at | Registration Timestamp | registration | 1 | Time at which the patient's registration was completed | Review in a later batch |
| patient_registered_name | Name | name | 1 | Name recorded during patient registration | Review in a later batch |
| patient_residential_location | Location Information | location | 1 | Location of the patient's residence | Review in a later batch |
| patient_upi_address | UPI Identifier | upi | 1 | UPI payment address associated with the patient | Review in a later batch |
| payee_upi_reference | UPI Identifier | upi | 1 | UPI reference associated with the payee | Review in a later batch |
| payer_upi_id | UPI Identifier | identifier, upi | 1 | UPI payment identifier of the payer | Review in a later batch |
| payment_category | Payment Metadata | payment | 1 | Category assigned to the payment | Review in a later batch |
| payment_channel | Payment Metadata | payment | 1 | Channel through which the payment was made | Review in a later batch |
| payment_confirmation_id | Payment Transaction Identifier | identifier, payment | 1 | Identifier assigned to the payment confirmation | Review in a later batch |
| payment_currency | Payment Metadata | payment | 1 | Currency used for the payment | Review in a later batch |
| payment_date | Payment Timestamp | payment | 33 | Date when the payment was recorded | Review in a later batch |
| payment_gateway | Payment Metadata | payment | 1 | Gateway used to process the payment | Review in a later batch |
| payment_gateway_reference | Payment Transaction Identifier | payment | 1 | Reference assigned by the payment gateway | Review in a later batch |
| payment_gateway_timestamp | Payment Timestamp | payment | 1 | Time associated with the payment gateway event | Review in a later batch |
| payment_instrument | Payment Metadata | payment | 1 | Financial instrument used to make the payment | Review in a later batch |
| payment_mode | Payment Metadata | payment | 32 | Method used to complete the payment | Review in a later batch |
| payment_mode_code | Payment Metadata | payment | 1 | Code representing the payment method | Review in a later batch |
| payment_order_identifier | Payment Transaction Identifier | identifier, payment | 1 | Identifier assigned to the payment order | Review in a later batch |
| payment_order_reference | Payment Transaction Identifier | payment | 1 | Reference assigned to the payment order | Review in a later batch |
| payment_processing_status | Transaction Status | status | 1 | Current processing status of the payment | Review in a later batch |
| payment_provider | Payment Metadata | payment | 1 | Service provider used to process the payment | Review in a later batch |
| payment_receipt_reference | Payment Transaction Identifier | payment | 1 | Reference identifying the payment receipt | Review in a later batch |
| payment_reconciliation_date | Payment Timestamp | payment | 1 | Date when the payment was reconciled | Review in a later batch |
| payment_reference_id | Payment Transaction Identifier | payment | 1 | Reference assigned to the recorded payment | Review in a later batch |
| payment_request_identifier | Payment Transaction Identifier | identifier, payment | 1 | Identifier assigned to the payment request | Review in a later batch |
| payment_source | Payment Metadata | payment | 1 | Recorded source from which the payment originated | Review in a later batch |
| payment_status_code | Transaction Status | status | 1 | Code representing the payment status | Review in a later batch |
| payment_term | Payment Metadata | payment | 1 | Recorded term or condition applicable to payment | Review in a later batch |
| payment_timestamp | Payment Metadata | payment | 1 | Date and time associated with the payment | Review in a later batch |
| payment_type | Payment Metadata | payment | 1 | Type of payment recorded for the transaction | Review in a later batch |
| permanent_residential_address | Residential Address | address, residential | 1 | Permanent residential address of the individual | Review in a later batch |
| person_date_of_birth | Date of Birth | date | 1 | Date on which the individual was born | Review in a later batch |
| personal_email_id | Email Address | address, email | 1 | Email address used for personal correspondence | Review in a later batch |
| physician_registration_id | Professional Identifier | professional | 1 | Reference assigned to the physician's professional registration | Review in a later batch |
| policy_enrollment_number | Insurance Identifier | insurance | 1 | Number associated with enrolment in an insurance policy | Review in a later batch |
| policy_expiry_date | Insurance Information | insurance | 1 | Date when the insurance policy expires | Review in a later batch |
| policy_holder_name | Name | name | 24 | Full name of the holder of the insurance policy | Review in a later batch |
| policy_no | Insurance Identifier | insurance | 26 | Number assigned to the insurance policy | Review in a later batch |
| policy_reference_number | Insurance Identifier | insurance | 1 | Reference number associated with the insurance policy | Review in a later batch |
| policy_renewal_date | Insurance Information | insurance | 1 | Date associated with renewal of the insurance policy | Review in a later batch |
| policy_start_date | Insurance Information | insurance | 1 | Date when the insurance policy takes effect | Review in a later batch |
| policyholder_identifier | Insurance Identifier | identifier, insurance | 1 | Identifier associated with the holder of the insurance policy | Review in a later batch |
| practitioner_license_id | Professional Identifier | identifier, professional | 1 | Identifier of the practitioner's professional license | Review in a later batch |
| prescribing_doctor | Name | name | 33 | Name of the doctor who issued the prescription | Review in a later batch |
| primary_contact_email | Email Address | address, email | 1 | Primary email address used for correspondence | Review in a later batch |
| primary_upi_address | UPI Identifier | upi | 1 | Primary UPI payment address of the individual | Review in a later batch |
| processing_status | Transaction Status | status | 1 | Current status of the processing workflow | Review in a later batch |
| professional_designation | Professional Information | professional | 1 | Designation associated with the professional position | Review in a later batch |
| professional_role | Professional Information | professional | 1 | Professional role recorded in the staff profile | Review in a later batch |
| radiologist_impression | Medical Diagnostic Information | diagnostic | 1 | Diagnostic impression documented by the radiologist | Review in a later batch |
| razorpay_payment_id | Payment Transaction Identifier | payment | 34 | Reference returned by Razorpay for the payment | Review in a later batch |
| record_status | Operational Status | operational | 29 | Current operational state of the record | Review in a later batch |
| reference_interval | Medical Reference Information | reference | 1 | Expected reference interval for the measurement | Review in a later batch |
| reference_range | Medical Reference Information | reference | 20 | Expected reference interval for the laboratory test | Review in a later batch |
| referrer_name | Name | name | 20 | Name of the person who made the referral | Review in a later batch |
| referring_doctor_name | Name | name | 1 | Name of the doctor who made the referral | Review in a later batch |
| refund_status | Transaction Status | status | 1 | Current status of the refund | Review in a later batch |
| registered_birth_date | Date of Birth | birth, date | 1 | Date of birth recorded during registration | Review in a later batch |
| registered_person_name | Name | name | 1 | Name of the individual recorded during registration | Review in a later batch |
| registered_residence_address | Residential Address | address, residential | 1 | Residential address recorded during registration | Review in a later batch |
| registered_upi_identifier | UPI Identifier | identifier, upi | 1 | UPI identifier recorded during payment registration | Review in a later batch |
| residential_building_address | Residential Address | address | 1 | Building address associated with the individual's residence | Review in a later batch |
| residential_street_address | Residential Address | address | 1 | Street address associated with the individual's residence | Review in a later batch |
| savings_account_number | Bank Account | account, bank | 1 | Number assigned to a savings bank account | Review in a later batch |
| school_id | Organizational Identifier | identifier | 21 | Identifier assigned to the educational institution | Review in a later batch |
| secondary_phone_number | Mobile Number | number | 1 | Secondary telephone number used for contact | Review in a later batch |
| secondary_upi_identifier | UPI Identifier | identifier, upi | 1 | Secondary UPI payment identifier | Review in a later batch |
| settlement_status | Transaction Status | status | 1 | Current status of the financial settlement | Review in a later batch |
| settlement_transaction_id | Payment Transaction Identifier | identifier, transaction | 1 | Identifier assigned to the settlement transaction | Review in a later batch |
| sexual_orientation | Sexual Orientation | orientation, sexual | 21 | Sexual orientation declared by the individual | Review in a later batch |
| staff_joining_date | Employment Personal Information | employment | 30 | Date on which the staff member began employment | Review in a later batch |
| staff_personal_phone | Mobile Number | number | 1 | Personal telephone number of the staff member | Review in a later batch |
| staff_phone | Mobile Number | number | 29 | Telephone number used to contact the staff member | Review in a later batch |
| status | Operational Status | status | 24 | Current processing status of the record | Review in a later batch |
| subscription_status | Account Status | status | 1 | Current status of the subscription | Review in a later batch |
| test_normal_range | Medical Reference Information | reference | 1 | Expected normal reference range for the test | Review in a later batch |
| test_result | Medical Diagnostic Information | diagnostic | 26 | Result documented for a diagnostic or laboratory test | Review in a later batch |
| time_slot | Appointment Schedule | appointment | 29 | Time interval reserved for the appointment | Review in a later batch |
| transaction_cancelled | Transaction Status | transaction | 1 | Indicates whether the transaction was cancelled | Review in a later batch |
| transaction_completed | Transaction Status | transaction | 1 | Indicates whether the transaction was completed | Review in a later batch |
| transaction_reference | Payment Transaction Identifier | transaction | 1 | Reference assigned to the transaction | Review in a later batch |
| transaction_rejected | Transaction Status | status, transaction | 1 | Recorded rejection status of the transaction | Review in a later batch |
| transaction_result | Transaction Status | transaction | 1 | Outcome recorded for the transaction | Review in a later batch |
| transaction_state | Transaction Status | transaction | 1 | Current state of the transaction | Review in a later batch |
| transaction_status_code | Transaction Status | status, transaction | 1 | Code representing the transaction status | Review in a later batch |
| transaction_type_status | Transaction Status | status, transaction | 1 | Recorded transaction type or status designation | Review in a later batch |
| transaction_upi_identifier | UPI Identifier | identifier, upi | 1 | UPI identifier associated with the transaction | Review in a later batch |
| treatment_record_reference | Medical Reference Information | reference | 1 | Reference identifying a treatment record | Review in a later batch |
| uan_number | Employee Benefits Identifier | employee, identifier | 25 | Account identifier associated with employee provident fund records | Review in a later batch |
| upi_account_address | UPI Identifier | upi | 1 | UPI payment address associated with an account | Review in a later batch |
| upi_handle | UPI Identifier | upi | 1 | Handle used to identify a UPI payment address | Review in a later batch |
| upi_id | UPI Identifier | upi | 48 | UPI address supplied for payment transactions | Review in a later batch |
| upi_payment_address | UPI Identifier | upi | 1 | Virtual address used for UPI payments | Review in a later batch |
| user_account_status | Account Status | account, status | 1 | Current status of the user account | Review in a later batch |
| user_email_identifier | Email Address | email | 1 | Email identifier associated with the user | Review in a later batch |
| verified_email_address | Email Address | address, email | 1 | Email address recorded as verified | Review in a later batch |
| verified_upi_id | UPI Identifier | identifier, upi | 1 | UPI payment identifier recorded as verified | Review in a later batch |
| vpa_address | UPI Identifier | upi | 1 | Virtual payment address used for UPI transactions | Review in a later batch |
| email_template_id | Internal Record Identifier | internal | 5 | Internal key of the reusable notification template | Review in a later batch |
| company_contact_email | Organizational Contact Information | contact | 5 | An email for customers to contact the company | Review in a later batch |
| reminder_email_template | Internal Record Identifier | internal | 2 | Internal key of the reusable reminder template | Review in a later batch |
| birth_year_code | Date of Birth | birth | 2 | year of birth of the policy holder | Review in a later batch |
| device_ref | Digital Identifier | identifier | 2 | Advertising identifier assigned to the customer’s mobile device | Review in a later batch |
| intake_tag | Sexual Orientation | orientation, sexual | 2 | sexual orientation, self-declared on intake form | Review in a later batch |
| emp_misc_code | Employee Benefits Identifier | employee | 2 | employee's UAN (EPF) number | Review in a later batch |
| orientation_self_description | Sexual Orientation | orientation, sexual | 1 | How the individual describes their sexual orientation | Review in a later batch |
