# Variation proposals for names with one recorded spelling

Review only. The master CSV still contains its original spellings.

| Recommendation | Original names | Casing additions | Optional shorthand |
|---|---:|---:|---:|
| First pass | 209 | 409 | 53 |
| Second pass | 175 | 350 | 0 |
| Defer | 150 | 0 | 0 |

Start with the first-pass casing additions. They keep every word and cover names with an explicit entity, identifier family or role. The second pass covers workflow and record names. Deferred rows are generic, lower-priority, or have both casing proposals blocked.

The existing multi-variation groups contain the exact generated lower camelCase form for 141 of 167 originals and the uppercase snake_case form for 141 of 167. The suggested spellings are generated from the original names. Their use in actual schemas has not been established.

Optional shorthand changes only the final word on first-pass names with at least three components. The substitutions are number to no, reference to ref, and identifier to id. Review these separately from casing changes.

Candidates were compared case-insensitively against all existing spellings and the other proposed spellings. A match owned by a different original name was blocked. The review does not resolve existing shared spellings or establish that similarly named fields are interchangeable.

## Proposed additions by original name

### First pass

| Original name | Type | Casing additions | Optional shorthand | Blocked candidate and other owner | Reason |
|---|---|---|---|---|---|
| `aadhaar_card_id` | VARCHAR | `aadhaarCardId`, `AADHAAR_CARD_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `aadhaar_document_number` | VARCHAR | `aadhaarDocumentNumber`, `AADHAAR_DOCUMENT_NUMBER` | `aadhaar_document_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `aadhaar_enrolment_id` | VARCHAR | `aadhaarEnrolmentId`, `AADHAAR_ENROLMENT_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `aadhaar_reference` | VARCHAR | `aadhaarReference`, `AADHAAR_REFERENCE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `aadhaar_reference_id` | VARCHAR | `aadhaarReferenceId`, `AADHAAR_REFERENCE_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `aadhaar_reference_no` | VARCHAR | `aadhaarReferenceNo`, `AADHAAR_REFERENCE_NO` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `aadhaar_uid` | VARCHAR | `aadhaarUid`, `AADHAAR_UID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `aadhaar_verification_number` | VARCHAR | `aadhaarVerificationNumber`, `AADHAAR_VERIFICATION_NUMBER` | `aadhaar_verification_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `bank_branch_ifsc` | VARCHAR | `bankBranchIfsc`, `BANK_BRANCH_IFSC` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `bank_branch_ifsc_code` | VARCHAR | `bankBranchIfscCode`, `BANK_BRANCH_IFSC_CODE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `bank_ifsc` | VARCHAR | `bankIfsc`, `BANK_IFSC` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `beneficiary_account_no` | VARCHAR | `beneficiaryAccountNo` | — | `BENEFICIARY_ACCOUNT_NO` (`beneficiary_account_number`) | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `beneficiary_account_number` | VARCHAR | `beneficiaryAccountNumber`, `BENEFICIARY_ACCOUNT_NUMBER` | — | `beneficiary_account_no` (`beneficiary_account_no`) | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `beneficiary_bank_ifsc` | VARCHAR | `beneficiaryBankIfsc`, `BENEFICIARY_BANK_IFSC` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `beneficiary_bank_number` | VARCHAR | `beneficiaryBankNumber`, `BENEFICIARY_BANK_NUMBER` | `beneficiary_bank_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `beneficiary_full_name` | VARCHAR | `beneficiaryFullName`, `BENEFICIARY_FULL_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `beneficiary_ifsc` | VARCHAR | `beneficiaryIfsc`, `BENEFICIARY_IFSC` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `beneficiary_policy_number` | VARCHAR | `beneficiaryPolicyNumber`, `BENEFICIARY_POLICY_NUMBER` | `beneficiary_policy_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `beneficiary_upi_address` | VARCHAR | `beneficiaryUpiAddress`, `BENEFICIARY_UPI_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `beneficiary_upi_id` | VARCHAR | `beneficiaryUpiId`, `BENEFICIARY_UPI_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `billing_upi_reference` | VARCHAR | `billingUpiReference`, `BILLING_UPI_REFERENCE` | `billing_upi_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `branch_ifsc_code` | VARCHAR | `branchIfscCode`, `BRANCH_IFSC_CODE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `customer_upi_reference` | VARCHAR | `customerUpiReference`, `CUSTOMER_UPI_REFERENCE` | `customer_upi_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `date_of_birth_patient` | DATE | `dateOfBirthPatient`, `DATE_OF_BIRTH_PATIENT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `dependent_full_name` | VARCHAR | `dependentFullName`, `DEPENDENT_FULL_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `dependent_relationship` | VARCHAR | `dependentRelationship`, `DEPENDENT_RELATIONSHIP` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `doctor_contact_number` | VARCHAR | `doctorContactNumber`, `DOCTOR_CONTACT_NUMBER` | `doctor_contact_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `doctor_email_address` | VARCHAR | `doctorEmailAddress`, `DOCTOR_EMAIL_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `doctor_registration_number` | VARCHAR | `doctorRegistrationNumber`, `DOCTOR_REGISTRATION_NUMBER` | `doctor_registration_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `doctor_specialisation` | VARCHAR | `doctorSpecialisation`, `DOCTOR_SPECIALISATION` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `emergency_contact_person_name` | VARCHAR | `emergencyContactPersonName`, `EMERGENCY_CONTACT_PERSON_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_account_number` | VARCHAR | `employeeAccountNumber`, `EMPLOYEE_ACCOUNT_NUMBER` | `employee_account_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_allowance_amount` | DECIMAL | `employeeAllowanceAmount`, `EMPLOYEE_ALLOWANCE_AMOUNT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_annual_income` | DECIMAL | `employeeAnnualIncome`, `EMPLOYEE_ANNUAL_INCOME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_bank_account` | VARCHAR | `employeeBankAccount`, `EMPLOYEE_BANK_ACCOUNT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_bonus_amount` | DECIMAL | `employeeBonusAmount`, `EMPLOYEE_BONUS_AMOUNT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_contact_number` | VARCHAR | `employeeContactNumber`, `EMPLOYEE_CONTACT_NUMBER` | `employee_contact_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_current_address` | VARCHAR | `employeeCurrentAddress`, `EMPLOYEE_CURRENT_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_dob` | DATE | `employeeDob` | — | `EMPLOYEE_DOB` (`date_of_birth`) | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_engagement_date` | DATE | `employeeEngagementDate`, `EMPLOYEE_ENGAGEMENT_DATE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_first_name` | VARCHAR | `employeeFirstName`, `EMPLOYEE_FIRST_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_last_name` | VARCHAR | `employeeLastName`, `EMPLOYEE_LAST_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_last_working_date` | DATE | `employeeLastWorkingDate`, `EMPLOYEE_LAST_WORKING_DATE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_mailing_address` | VARCHAR | `employeeMailingAddress`, `EMPLOYEE_MAILING_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_mobile_contact` | VARCHAR | `employeeMobileContact`, `EMPLOYEE_MOBILE_CONTACT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_pan` | VARCHAR | `employeePan`, `EMPLOYEE_PAN` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_pan_identifier` | VARCHAR | `employeePanIdentifier`, `EMPLOYEE_PAN_IDENTIFIER` | `employee_pan_id` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_passport_id` | VARCHAR | `employeePassportId`, `EMPLOYEE_PASSPORT_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_passport_number` | VARCHAR | `employeePassportNumber` | — | `EMPLOYEE_PASSPORT_NUMBER` (`passport_number`)<br>`employee_passport_no` (`passport_number`) | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_permanent_address` | VARCHAR | `employeePermanentAddress`, `EMPLOYEE_PERMANENT_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_permanent_residence` | VARCHAR | `employeePermanentResidence`, `EMPLOYEE_PERMANENT_RESIDENCE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_position` | VARCHAR | `employeePosition`, `EMPLOYEE_POSITION` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_residential_city` | VARCHAR | `employeeResidentialCity`, `EMPLOYEE_RESIDENTIAL_CITY` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_residential_location` | VARCHAR | `employeeResidentialLocation`, `EMPLOYEE_RESIDENTIAL_LOCATION` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_travel_document_number` | VARCHAR | `employeeTravelDocumentNumber`, `EMPLOYEE_TRAVEL_DOCUMENT_NUMBER` | `employee_travel_document_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_upi_id` | VARCHAR | `employeeUpiId`, `EMPLOYEE_UPI_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `employee_work_email` | VARCHAR | `employeeWorkEmail`, `EMPLOYEE_WORK_EMAIL` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `family_member_date_of_birth` | DATE | `familyMemberDateOfBirth`, `FAMILY_MEMBER_DATE_OF_BIRTH` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `family_member_name` | VARCHAR | `familyMemberName`, `FAMILY_MEMBER_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `family_relationship` | VARCHAR | `familyRelationship`, `FAMILY_RELATIONSHIP` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `father_contact_number` | VARCHAR | `fatherContactNumber`, `FATHER_CONTACT_NUMBER` | `father_contact_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `foreign_passport_number` | VARCHAR | `foreignPassportNumber`, `FOREIGN_PASSPORT_NUMBER` | `foreign_passport_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `identity_uid` | VARCHAR | `identityUid`, `IDENTITY_UID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `ifsc_reference` | VARCHAR | `ifscReference`, `IFSC_REFERENCE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `ifsc_reference_code` | VARCHAR | `ifscReferenceCode`, `IFSC_REFERENCE_CODE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `individual_age_years` | INTEGER | `individualAgeYears`, `INDIVIDUAL_AGE_YEARS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `individual_birth_date` | DATE | `INDIVIDUAL_BIRTH_DATE` | — | `individualBirthDate` (`individual_birthdate`) | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `individual_birthdate` | DATE | `INDIVIDUAL_BIRTHDATE` | — | `individualBirthdate` (`individual_birth_date`) | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `individual_demographic_profile` | VARCHAR | `individualDemographicProfile`, `INDIVIDUAL_DEMOGRAPHIC_PROFILE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `individual_home_location` | VARCHAR | `individualHomeLocation`, `INDIVIDUAL_HOME_LOCATION` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `individual_occupation` | VARCHAR | `individualOccupation`, `INDIVIDUAL_OCCUPATION` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `individual_pan_id` | VARCHAR | `individualPanId`, `INDIVIDUAL_PAN_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `individual_passport_reference` | VARCHAR | `individualPassportReference`, `INDIVIDUAL_PASSPORT_REFERENCE` | `individual_passport_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `individual_residential_status` | VARCHAR | `individualResidentialStatus`, `INDIVIDUAL_RESIDENTIAL_STATUS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `individual_tax_pan` | VARCHAR | `individualTaxPan`, `INDIVIDUAL_TAX_PAN` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `insurance_provider_name` | VARCHAR | `insuranceProviderName`, `INSURANCE_PROVIDER_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `merchant_transaction_reference` | VARCHAR | `merchantTransactionReference`, `MERCHANT_TRANSACTION_REFERENCE` | `merchant_transaction_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `merchant_upi_identifier` | VARCHAR | `merchantUpiIdentifier`, `MERCHANT_UPI_IDENTIFIER` | `merchant_upi_id` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `mother_contact_number` | VARCHAR | `motherContactNumber`, `MOTHER_CONTACT_NUMBER` | `mother_contact_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `pan_card_id` | VARCHAR | `panCardId`, `PAN_CARD_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `pan_card_number` | VARCHAR | `panCardNumber`, `PAN_CARD_NUMBER` | `pan_card_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `pan_card_reference` | VARCHAR | `panCardReference`, `PAN_CARD_REFERENCE` | `pan_card_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `pan_document_number` | VARCHAR | `panDocumentNumber`, `PAN_DOCUMENT_NUMBER` | `pan_document_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `pan_enrollment_reference` | VARCHAR | `panEnrollmentReference`, `PAN_ENROLLMENT_REFERENCE` | `pan_enrollment_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `pan_record_number` | VARCHAR | `panRecordNumber`, `PAN_RECORD_NUMBER` | `pan_record_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `pan_verification_number` | VARCHAR | `panVerificationNumber`, `PAN_VERIFICATION_NUMBER` | `pan_verification_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `passport_application_number` | VARCHAR | `passportApplicationNumber`, `PASSPORT_APPLICATION_NUMBER` | `passport_application_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `passport_card_reference` | VARCHAR | `passportCardReference`, `PASSPORT_CARD_REFERENCE` | `passport_card_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `passport_document_reference` | VARCHAR | `passportDocumentReference`, `PASSPORT_DOCUMENT_REFERENCE` | `passport_document_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `passport_enrollment_id` | VARCHAR | `passportEnrollmentId`, `PASSPORT_ENROLLMENT_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `passport_holder_identifier` | VARCHAR | `passportHolderIdentifier`, `PASSPORT_HOLDER_IDENTIFIER` | `passport_holder_id` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `passport_id` | VARCHAR | `passportId`, `PASSPORT_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `passport_identity_number` | VARCHAR | `passportIdentityNumber`, `PASSPORT_IDENTITY_NUMBER` | `passport_identity_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `passport_record_number` | VARCHAR | `passportRecordNumber`, `PASSPORT_RECORD_NUMBER` | `passport_record_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `passport_registration_reference` | VARCHAR | `passportRegistrationReference`, `PASSPORT_REGISTRATION_REFERENCE` | `passport_registration_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `passport_verification_id` | VARCHAR | `passportVerificationId`, `PASSPORT_VERIFICATION_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_aadhaar_id` | VARCHAR | `patientAadhaarId`, `PATIENT_AADHAAR_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_account_reference` | VARCHAR | `patientAccountReference`, `PATIENT_ACCOUNT_REFERENCE` | `patient_account_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_age_group` | INTEGER | `patientAgeGroup`, `PATIENT_AGE_GROUP` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_allergy_information` | VARCHAR | `patientAllergyInformation`, `PATIENT_ALLERGY_INFORMATION` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_alternate_phone` | VARCHAR | `patientAlternatePhone`, `PATIENT_ALTERNATE_PHONE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_area_code` | VARCHAR | `patientAreaCode`, `PATIENT_AREA_CODE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_bank_account` | VARCHAR | `patientBankAccount`, `PATIENT_BANK_ACCOUNT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_birth_country` | VARCHAR | `patientBirthCountry`, `PATIENT_BIRTH_COUNTRY` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_birthdate` | DATE | `PATIENT_BIRTHDATE` | — | `patientBirthdate` (`date_of_birth`) | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_city_name` | VARCHAR | `patientCityName`, `PATIENT_CITY_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_contact_email` | VARCHAR | `patientContactEmail`, `PATIENT_CONTACT_EMAIL` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_copayment_amount` | DECIMAL | `patientCopaymentAmount`, `PATIENT_COPAYMENT_AMOUNT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_country_name` | VARCHAR | `patientCountryName`, `PATIENT_COUNTRY_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_coverage_category` | VARCHAR | `patientCoverageCategory`, `PATIENT_COVERAGE_CATEGORY` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_coverage_id` | VARCHAR | `patientCoverageId`, `PATIENT_COVERAGE_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_coverage_type` | VARCHAR | `patientCoverageType`, `PATIENT_COVERAGE_TYPE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_credit_limit` | DECIMAL | `patientCreditLimit`, `PATIENT_CREDIT_LIMIT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_district_name` | VARCHAR | `patientDistrictName`, `PATIENT_DISTRICT_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_encounter_reference` | VARCHAR | `patientEncounterReference`, `PATIENT_ENCOUNTER_REFERENCE` | `patient_encounter_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_family_status` | VARCHAR | `patientFamilyStatus`, `PATIENT_FAMILY_STATUS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_first_name` | VARCHAR | `patientFirstName`, `PATIENT_FIRST_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_flat_address` | VARCHAR | `patientFlatAddress`, `PATIENT_FLAT_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_gender_identity` | VARCHAR | `patientGenderIdentity`, `PATIENT_GENDER_IDENTITY` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_geographical_region` | VARCHAR | `patientGeographicalRegion`, `PATIENT_GEOGRAPHICAL_REGION` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_history_recorded_at` | TIMESTAMP | `patientHistoryRecordedAt`, `PATIENT_HISTORY_RECORDED_AT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_history_reference` | TEXT | `patientHistoryReference`, `PATIENT_HISTORY_REFERENCE` | `patient_history_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_history_updated_at` | TIMESTAMP | `patientHistoryUpdatedAt`, `PATIENT_HISTORY_UPDATED_AT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_house_address` | VARCHAR | `patientHouseAddress`, `PATIENT_HOUSE_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_house_number` | VARCHAR | `patientHouseNumber`, `PATIENT_HOUSE_NUMBER` | `patient_house_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_insurance_reference` | VARCHAR | `patientInsuranceReference`, `PATIENT_INSURANCE_REFERENCE` | `patient_insurance_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_insurer` | VARCHAR | `patientInsurer`, `PATIENT_INSURER` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_landmark` | VARCHAR | `patientLandmark`, `PATIENT_LANDMARK` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_last_name` | VARCHAR | `patientLastName`, `PATIENT_LAST_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_local_address` | VARCHAR | `patientLocalAddress`, `PATIENT_LOCAL_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_locality` | VARCHAR | `patientLocality`, `PATIENT_LOCALITY` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_location_coordinates` | VARCHAR | `patientLocationCoordinates`, `PATIENT_LOCATION_COORDINATES` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_mailing_address` | VARCHAR | `patientMailingAddress`, `PATIENT_MAILING_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_medical_history` | TEXT | `patientMedicalHistory`, `PATIENT_MEDICAL_HISTORY` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_net_worth` | DECIMAL | `patientNetWorth`, `PATIENT_NET_WORTH` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_notification_email` | VARCHAR | `patientNotificationEmail`, `PATIENT_NOTIFICATION_EMAIL` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_notification_number` | VARCHAR | `patientNotificationNumber`, `PATIENT_NOTIFICATION_NUMBER` | `patient_notification_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_outstanding_balance` | DECIMAL | `patientOutstandingBalance`, `PATIENT_OUTSTANDING_BALANCE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_pan_reference` | VARCHAR | `patientPanReference`, `PATIENT_PAN_REFERENCE` | `patient_pan_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_passport_number` | VARCHAR | `patientPassportNumber`, `PATIENT_PASSPORT_NUMBER` | — | `patient_passport_no` (`passport_number`, `patient_passport_no`) | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_phone_reference` | VARCHAR | `patientPhoneReference`, `PATIENT_PHONE_REFERENCE` | `patient_phone_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_policy_number` | VARCHAR | `patientPolicyNumber`, `PATIENT_POLICY_NUMBER` | `patient_policy_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_postal_address` | VARCHAR | `patientPostalAddress`, `PATIENT_POSTAL_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_postal_residence` | VARCHAR | `patientPostalResidence`, `PATIENT_POSTAL_RESIDENCE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_primary_phone` | VARCHAR | `patientPrimaryPhone`, `PATIENT_PRIMARY_PHONE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_record_last_updated` | TIMESTAMP | `patientRecordLastUpdated`, `PATIENT_RECORD_LAST_UPDATED` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_record_verified_at` | TIMESTAMP | `patientRecordVerifiedAt`, `PATIENT_RECORD_VERIFIED_AT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_registered_at` | TIMESTAMP | `patientRegisteredAt` | — | `PATIENT_REGISTERED_AT` (`registered_at`) | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_registered_name` | VARCHAR | `patientRegisteredName`, `PATIENT_REGISTERED_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_reimbursement_amount` | DECIMAL | `patientReimbursementAmount`, `PATIENT_REIMBURSEMENT_AMOUNT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_report_accessed_at` | TIMESTAMP | `patientReportAccessedAt`, `PATIENT_REPORT_ACCESSED_AT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_report_signed_at` | TIMESTAMP | `patientReportSignedAt`, `PATIENT_REPORT_SIGNED_AT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_residence_zone` | VARCHAR | `patientResidenceZone`, `PATIENT_RESIDENCE_ZONE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_residential_location` | VARCHAR | `patientResidentialLocation`, `PATIENT_RESIDENTIAL_LOCATION` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_salary_amount` | DECIMAL | `patientSalaryAmount`, `PATIENT_SALARY_AMOUNT` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_sample_collection_time` | TIMESTAMP | `patientSampleCollectionTime`, `PATIENT_SAMPLE_COLLECTION_TIME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_social_background` | VARCHAR | `patientSocialBackground`, `PATIENT_SOCIAL_BACKGROUND` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_state_name` | VARCHAR | `patientStateName`, `PATIENT_STATE_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_street_name` | VARCHAR | `patientStreetName`, `PATIENT_STREET_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_travel_document_id` | VARCHAR | `patientTravelDocumentId`, `PATIENT_TRAVEL_DOCUMENT_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_uid_number` | VARCHAR | `patientUidNumber`, `PATIENT_UID_NUMBER` | `patient_uid_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `patient_upi_address` | VARCHAR | `patientUpiAddress`, `PATIENT_UPI_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `payee_bank_ifsc_code` | VARCHAR | `payeeBankIfscCode`, `PAYEE_BANK_IFSC_CODE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `payee_upi_reference` | VARCHAR | `payeeUpiReference`, `PAYEE_UPI_REFERENCE` | `payee_upi_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `payer_upi_id` | VARCHAR | `payerUpiId`, `PAYER_UPI_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `payment_provider` | VARCHAR | `paymentProvider`, `PAYMENT_PROVIDER` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `payment_vpa` | VARCHAR | `paymentVpa`, `PAYMENT_VPA` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `person_citizenship_status` | VARCHAR | `personCitizenshipStatus`, `PERSON_CITIZENSHIP_STATUS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `person_date_of_birth` | DATE | `personDateOfBirth`, `PERSON_DATE_OF_BIRTH` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `person_language_preference` | VARCHAR | `personLanguagePreference`, `PERSON_LANGUAGE_PREFERENCE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `person_marital_status` | VARCHAR | `personMaritalStatus`, `PERSON_MARITAL_STATUS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `person_pan_reference` | VARCHAR | `personPanReference`, `PERSON_PAN_REFERENCE` | `person_pan_ref` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `person_place_of_birth` | VARCHAR | `personPlaceOfBirth`, `PERSON_PLACE_OF_BIRTH` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `physician_registration_id` | VARCHAR | `physicianRegistrationId`, `PHYSICIAN_REGISTRATION_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `physician_specialty` | VARCHAR | `physicianSpecialty`, `PHYSICIAN_SPECIALTY` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `policyholder_full_name` | VARCHAR | `POLICYHOLDER_FULL_NAME` | — | `policyholderFullName` (`policy_holder_name`) | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `policyholder_identifier` | VARCHAR | `policyholderIdentifier`, `POLICYHOLDER_IDENTIFIER` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `practitioner_license_id` | VARCHAR | `practitionerLicenseId`, `PRACTITIONER_LICENSE_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `primary_upi_address` | VARCHAR | `primaryUpiAddress`, `PRIMARY_UPI_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `provider_name` | VARCHAR | `providerName`, `PROVIDER_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `provider_speciality` | VARCHAR | `providerSpeciality`, `PROVIDER_SPECIALITY` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `provider_type` | VARCHAR | `providerType`, `PROVIDER_TYPE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `radiologist_impression` | TEXT | `radiologistImpression`, `RADIOLOGIST_IMPRESSION` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `referring_doctor_name` | VARCHAR | `referringDoctorName`, `REFERRING_DOCTOR_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `registered_pan_identifier` | VARCHAR | `registeredPanIdentifier`, `REGISTERED_PAN_IDENTIFIER` | `registered_pan_id` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `registered_person_name` | VARCHAR | `registeredPersonName`, `REGISTERED_PERSON_NAME` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `registered_upi_identifier` | VARCHAR | `registeredUpiIdentifier`, `REGISTERED_UPI_IDENTIFIER` | `registered_upi_id` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `resident_uid_number` | VARCHAR | `residentUidNumber`, `RESIDENT_UID_NUMBER` | `resident_uid_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `secondary_upi_identifier` | VARCHAR | `secondaryUpiIdentifier`, `SECONDARY_UPI_IDENTIFIER` | `secondary_upi_id` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `spouse_contact_number` | VARCHAR | `spouseContactNumber`, `SPOUSE_CONTACT_NUMBER` | `spouse_contact_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `staff_category` | VARCHAR | `staffCategory`, `STAFF_CATEGORY` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `staff_designation` | VARCHAR | `staffDesignation` | — | `STAFF_DESIGNATION` (`designation`) | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `staff_personal_phone` | VARCHAR | `staffPersonalPhone`, `STAFF_PERSONAL_PHONE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `tax_identity_pan` | VARCHAR | `taxIdentityPan`, `TAX_IDENTITY_PAN` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `tax_pan_number` | VARCHAR | `taxPanNumber`, `TAX_PAN_NUMBER` | `tax_pan_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `taxpayer_pan_number` | VARCHAR | `taxpayerPanNumber`, `TAXPAYER_PAN_NUMBER` | `taxpayer_pan_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `transaction_upi_identifier` | VARCHAR | `transactionUpiIdentifier`, `TRANSACTION_UPI_IDENTIFIER` | `transaction_upi_id` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `transfer_ifsc_code` | VARCHAR | `transferIfscCode`, `TRANSFER_IFSC_CODE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `uid_card_number` | VARCHAR | `uidCardNumber`, `UID_CARD_NUMBER` | `uid_card_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `uid_number` | VARCHAR | `uidNumber`, `UID_NUMBER` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `uid_reference` | VARCHAR | `uidReference`, `UID_REFERENCE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `uidai_number` | VARCHAR | `uidaiNumber`, `UIDAI_NUMBER` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `uidai_reference` | VARCHAR | `uidaiReference`, `UIDAI_REFERENCE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `upi_account_address` | VARCHAR | `upiAccountAddress`, `UPI_ACCOUNT_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `upi_handle` | VARCHAR | `upiHandle`, `UPI_HANDLE` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `upi_payment_address` | VARCHAR | `upiPaymentAddress`, `UPI_PAYMENT_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `verified_pan_number` | VARCHAR | `verifiedPanNumber`, `VERIFIED_PAN_NUMBER` | `verified_pan_no` | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `verified_upi_id` | VARCHAR | `verifiedUpiId`, `VERIFIED_UPI_ID` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |
| `vpa_address` | VARCHAR | `vpaAddress`, `VPA_ADDRESS` | — | — | Explicit entity, identifier family or role. Keep every word in the spelling. |

### Second pass

| Original name | Type | Casing additions | Optional shorthand | Blocked candidate and other owner | Reason |
|---|---|---|---|---|---|
| `appointment_type` | VARCHAR | `appointmentType`, `APPOINTMENT_TYPE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `bank_branch_code` | VARCHAR | `bankBranchCode`, `BANK_BRANCH_CODE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `bank_branch_identifier` | VARCHAR | `bankBranchIdentifier`, `BANK_BRANCH_IDENTIFIER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `bank_identifier_code` | VARCHAR | `bankIdentifierCode`, `BANK_IDENTIFIER_CODE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `bank_routing_code` | VARCHAR | `bankRoutingCode`, `BANK_ROUTING_CODE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `bank_transfer_code` | VARCHAR | `bankTransferCode`, `BANK_TRANSFER_CODE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `billing_contact_email` | VARCHAR | `billingContactEmail`, `BILLING_CONTACT_EMAIL` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `billing_contact_number` | VARCHAR | `billingContactNumber`, `BILLING_CONTACT_NUMBER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `billing_method` | VARCHAR | `billingMethod`, `BILLING_METHOD` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `billing_transaction_date` | DATE | `billingTransactionDate`, `BILLING_TRANSACTION_DATE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `billing_transaction_reference` | VARCHAR | `billingTransactionReference`, `BILLING_TRANSACTION_REFERENCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `biopsy_collection_datetime` | TIMESTAMP | `biopsyCollectionDatetime`, `BIOPSY_COLLECTION_DATETIME` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `blood_sample_collected_at` | TIMESTAMP | `bloodSampleCollectedAt`, `BLOOD_SAMPLE_COLLECTED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `claim_approval_status` | VARCHAR | `claimApprovalStatus`, `CLAIM_APPROVAL_STATUS` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_case_number` | VARCHAR | `clinicalCaseNumber`, `CLINICAL_CASE_NUMBER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_department` | VARCHAR | `clinicalDepartment`, `CLINICAL_DEPARTMENT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_document_modified_at` | TIMESTAMP | `clinicalDocumentModifiedAt`, `CLINICAL_DOCUMENT_MODIFIED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_document_number` | VARCHAR | `clinicalDocumentNumber`, `CLINICAL_DOCUMENT_NUMBER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_entry_timestamp` | TIMESTAMP | `clinicalEntryTimestamp`, `CLINICAL_ENTRY_TIMESTAMP` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_event_identifier` | VARCHAR | `clinicalEventIdentifier`, `CLINICAL_EVENT_IDENTIFIER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_notes_entered_at` | TIMESTAMP | `clinicalNotesEnteredAt`, `CLINICAL_NOTES_ENTERED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_observation` | TEXT | `clinicalObservation`, `CLINICAL_OBSERVATION` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_record_reviewed_at` | TIMESTAMP | `clinicalRecordReviewedAt`, `CLINICAL_RECORD_REVIEWED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_record_updated_at` | TIMESTAMP | `clinicalRecordUpdatedAt`, `CLINICAL_RECORD_UPDATED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_reference_code` | VARCHAR | `clinicalReferenceCode`, `CLINICAL_REFERENCE_CODE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_reference_range` | VARCHAR | `clinicalReferenceRange`, `CLINICAL_REFERENCE_RANGE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_report_published_at` | TIMESTAMP | `clinicalReportPublishedAt`, `CLINICAL_REPORT_PUBLISHED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_report_submitted_at` | TIMESTAMP | `clinicalReportSubmittedAt`, `CLINICAL_REPORT_SUBMITTED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_result_summary` | TEXT | `clinicalResultSummary`, `CLINICAL_RESULT_SUMMARY` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_role` | VARCHAR | `clinicalRole`, `CLINICAL_ROLE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_sample_collection_date` | DATE | `clinicalSampleCollectionDate`, `CLINICAL_SAMPLE_COLLECTION_DATE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_significance` | VARCHAR | `clinicalSignificance`, `CLINICAL_SIGNIFICANCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `clinical_specialty` | VARCHAR | `clinicalSpecialty`, `CLINICAL_SPECIALTY` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `collection_datetime` | TIMESTAMP | `collectionDatetime`, `COLLECTION_DATETIME` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `collection_event_timestamp` | TIMESTAMP | `collectionEventTimestamp`, `COLLECTION_EVENT_TIMESTAMP` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `diagnostic_assessment` | TEXT | `diagnosticAssessment`, `DIAGNOSTIC_ASSESSMENT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `diagnostic_conclusion` | TEXT | `diagnosticConclusion`, `DIAGNOSTIC_CONCLUSION` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `diagnostic_file_identifier` | VARCHAR | `diagnosticFileIdentifier`, `DIAGNOSTIC_FILE_IDENTIFIER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `diagnostic_findings` | TEXT | `diagnosticFindings`, `DIAGNOSTIC_FINDINGS` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `diagnostic_order_reference` | VARCHAR | `diagnosticOrderReference`, `DIAGNOSTIC_ORDER_REFERENCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `diagnostic_report_reviewed_at` | TIMESTAMP | `diagnosticReportReviewedAt`, `DIAGNOSTIC_REPORT_REVIEWED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `diagnostic_sample_received_at` | TIMESTAMP | `diagnosticSampleReceivedAt`, `DIAGNOSTIC_SAMPLE_RECEIVED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `enrollment_timestamp` | TIMESTAMP | `enrollmentTimestamp`, `ENROLLMENT_TIMESTAMP` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `financial_transaction_id` | VARCHAR | `financialTransactionId`, `FINANCIAL_TRANSACTION_ID` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `gateway_payment_id` | VARCHAR | `gatewayPaymentId`, `GATEWAY_PAYMENT_ID` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `gateway_transaction_reference` | VARCHAR | `gatewayTransactionReference`, `GATEWAY_TRANSACTION_REFERENCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `health_insurance_policy_id` | VARCHAR | `healthInsurancePolicyId`, `HEALTH_INSURANCE_POLICY_ID` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `health_policy_reference` | VARCHAR | `healthPolicyReference`, `HEALTH_POLICY_REFERENCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `imaging_findings_summary` | TEXT | `imagingFindingsSummary`, `IMAGING_FINDINGS_SUMMARY` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `imaging_report_conclusion` | TEXT | `imagingReportConclusion`, `IMAGING_REPORT_CONCLUSION` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `insurance_account_identifier` | VARCHAR | `insuranceAccountIdentifier`, `INSURANCE_ACCOUNT_IDENTIFIER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `insurance_benefit_details` | TEXT | `insuranceBenefitDetails`, `INSURANCE_BENEFIT_DETAILS` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `insurance_card_number` | VARCHAR | `insuranceCardNumber`, `INSURANCE_CARD_NUMBER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `insurance_certificate_number` | VARCHAR | `insuranceCertificateNumber`, `INSURANCE_CERTIFICATE_NUMBER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `insurance_company` | VARCHAR | `insuranceCompany`, `INSURANCE_COMPANY` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `insurance_company_name` | VARCHAR | `insuranceCompanyName`, `INSURANCE_COMPANY_NAME` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `insurance_contact_email` | VARCHAR | `insuranceContactEmail`, `INSURANCE_CONTACT_EMAIL` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `insurance_contact_number` | VARCHAR | `insuranceContactNumber`, `INSURANCE_CONTACT_NUMBER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `insurance_contract_number` | VARCHAR | `insuranceContractNumber`, `INSURANCE_CONTRACT_NUMBER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `insurance_member_identifier` | VARCHAR | `insuranceMemberIdentifier`, `INSURANCE_MEMBER_IDENTIFIER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `insurance_member_name` | VARCHAR | `insuranceMemberName`, `INSURANCE_MEMBER_NAME` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `insurance_plan_name` | VARCHAR | `insurancePlanName`, `INSURANCE_PLAN_NAME` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `insurance_premium_amount` | DECIMAL | `insurancePremiumAmount`, `INSURANCE_PREMIUM_AMOUNT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `invoice_payment_date` | DATE | `invoicePaymentDate`, `INVOICE_PAYMENT_DATE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `lab_report_date` | DATE | `labReportDate`, `LAB_REPORT_DATE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `lab_report_generated_at` | TIMESTAMP | `labReportGeneratedAt`, `LAB_REPORT_GENERATED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `lab_result_reported_at` | TIMESTAMP | `labResultReportedAt`, `LAB_RESULT_REPORTED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `lab_sample_timestamp` | TIMESTAMP | `labSampleTimestamp`, `LAB_SAMPLE_TIMESTAMP` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `laboratory_accession_reference` | VARCHAR | `laboratoryAccessionReference`, `LABORATORY_ACCESSION_REFERENCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `laboratory_observation` | TEXT | `laboratoryObservation`, `LABORATORY_OBSERVATION` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `laboratory_report_reference` | VARCHAR | `laboratoryReportReference`, `LABORATORY_REPORT_REFERENCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `laboratory_report_verified_at` | TIMESTAMP | `laboratoryReportVerifiedAt`, `LABORATORY_REPORT_VERIFIED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `laboratory_result_interpretation` | TEXT | `laboratoryResultInterpretation`, `LABORATORY_RESULT_INTERPRETATION` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `laboratory_sample_collected_at` | TIMESTAMP | `laboratorySampleCollectedAt`, `LABORATORY_SAMPLE_COLLECTED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_archive_reference` | VARCHAR | `medicalArchiveReference`, `MEDICAL_ARCHIVE_REFERENCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_assessment_notes` | TEXT | `medicalAssessmentNotes`, `MEDICAL_ASSESSMENT_NOTES` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_department` | VARCHAR | `medicalDepartment`, `MEDICAL_DEPARTMENT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_document_reference` | VARCHAR | `medicalDocumentReference`, `MEDICAL_DOCUMENT_REFERENCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_document_released_at` | TIMESTAMP | `medicalDocumentReleasedAt`, `MEDICAL_DOCUMENT_RELEASED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_document_signed_at` | TIMESTAMP | `medicalDocumentSignedAt`, `MEDICAL_DOCUMENT_SIGNED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_episode_identifier` | VARCHAR | `medicalEpisodeIdentifier`, `MEDICAL_EPISODE_IDENTIFIER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_file_modified_at` | TIMESTAMP | `medicalFileModifiedAt`, `MEDICAL_FILE_MODIFIED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_file_uploaded_at` | TIMESTAMP | `medicalFileUploadedAt`, `MEDICAL_FILE_UPLOADED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_license_number` | VARCHAR | `medicalLicenseNumber`, `MEDICAL_LICENSE_NUMBER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_record_accessed_at` | TIMESTAMP | `medicalRecordAccessedAt`, `MEDICAL_RECORD_ACCESSED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_record_archived_at` | TIMESTAMP | `medicalRecordArchivedAt`, `MEDICAL_RECORD_ARCHIVED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_record_linkage_id` | VARCHAR | `medicalRecordLinkageId`, `MEDICAL_RECORD_LINKAGE_ID` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_report_impression` | TEXT | `medicalReportImpression`, `MEDICAL_REPORT_IMPRESSION` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_report_issued_at` | TIMESTAMP | `medicalReportIssuedAt`, `MEDICAL_REPORT_ISSUED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_report_uploaded_at` | TIMESTAMP | `medicalReportUploadedAt`, `MEDICAL_REPORT_UPLOADED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `medical_speciality` | VARCHAR | `medicalSpeciality`, `MEDICAL_SPECIALITY` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `member_policy_reference` | VARCHAR | `memberPolicyReference`, `MEMBER_POLICY_REFERENCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `pathology_interpretation` | TEXT | `pathologyInterpretation`, `PATHOLOGY_INTERPRETATION` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `pathology_report_timestamp` | TIMESTAMP | `pathologyReportTimestamp`, `PATHOLOGY_REPORT_TIMESTAMP` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_authorized_at` | TIMESTAMP | `paymentAuthorizedAt`, `PAYMENT_AUTHORIZED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_captured_at` | TIMESTAMP | `paymentCapturedAt`, `PAYMENT_CAPTURED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_category` | VARCHAR | `paymentCategory`, `PAYMENT_CATEGORY` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_channel` | VARCHAR | `paymentChannel`, `PAYMENT_CHANNEL` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_completed_at` | TIMESTAMP | `paymentCompletedAt`, `PAYMENT_COMPLETED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_confirmation_id` | VARCHAR | `paymentConfirmationId`, `PAYMENT_CONFIRMATION_ID` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_confirmation_timestamp` | TIMESTAMP | `paymentConfirmationTimestamp`, `PAYMENT_CONFIRMATION_TIMESTAMP` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_currency` | VARCHAR | `paymentCurrency`, `PAYMENT_CURRENCY` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_expiry_timestamp` | TIMESTAMP | `paymentExpiryTimestamp`, `PAYMENT_EXPIRY_TIMESTAMP` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_failure_timestamp` | TIMESTAMP | `paymentFailureTimestamp`, `PAYMENT_FAILURE_TIMESTAMP` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_frequency` | VARCHAR | `paymentFrequency`, `PAYMENT_FREQUENCY` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_gateway` | VARCHAR | `paymentGateway`, `PAYMENT_GATEWAY` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_gateway_reference` | VARCHAR | `paymentGatewayReference`, `PAYMENT_GATEWAY_REFERENCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_gateway_timestamp` | TIMESTAMP | `paymentGatewayTimestamp`, `PAYMENT_GATEWAY_TIMESTAMP` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_initiated_at` | TIMESTAMP | `paymentInitiatedAt`, `PAYMENT_INITIATED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_instrument` | VARCHAR | `paymentInstrument`, `PAYMENT_INSTRUMENT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_mode_code` | VARCHAR | `paymentModeCode`, `PAYMENT_MODE_CODE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_order_identifier` | VARCHAR | `paymentOrderIdentifier`, `PAYMENT_ORDER_IDENTIFIER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_order_reference` | VARCHAR | `paymentOrderReference`, `PAYMENT_ORDER_REFERENCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_processed_at` | TIMESTAMP | `paymentProcessedAt`, `PAYMENT_PROCESSED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_processing_status` | VARCHAR | `paymentProcessingStatus`, `PAYMENT_PROCESSING_STATUS` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_receipt_reference` | VARCHAR | `paymentReceiptReference`, `PAYMENT_RECEIPT_REFERENCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_received_at` | TIMESTAMP | `paymentReceivedAt`, `PAYMENT_RECEIVED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_reconciliation_date` | DATE | `paymentReconciliationDate`, `PAYMENT_RECONCILIATION_DATE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_reference_id` | VARCHAR | `paymentReferenceId`, `PAYMENT_REFERENCE_ID` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_request_identifier` | VARCHAR | `paymentRequestIdentifier`, `PAYMENT_REQUEST_IDENTIFIER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_settled_at` | TIMESTAMP | `paymentSettledAt`, `PAYMENT_SETTLED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_source` | VARCHAR | `paymentSource`, `PAYMENT_SOURCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_status_code` | VARCHAR | `paymentStatusCode`, `PAYMENT_STATUS_CODE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_term` | VARCHAR | `paymentTerm`, `PAYMENT_TERM` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_timestamp` | TIMESTAMP | `paymentTimestamp`, `PAYMENT_TIMESTAMP` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_transaction_number` | VARCHAR | `paymentTransactionNumber`, `PAYMENT_TRANSACTION_NUMBER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `payment_verified_at` | TIMESTAMP | `paymentVerifiedAt`, `PAYMENT_VERIFIED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `policy_enrollment_number` | VARCHAR | `policyEnrollmentNumber`, `POLICY_ENROLLMENT_NUMBER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `policy_expiry_date` | DATE | `policyExpiryDate`, `POLICY_EXPIRY_DATE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `policy_reference_number` | VARCHAR | `policyReferenceNumber`, `POLICY_REFERENCE_NUMBER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `policy_renewal_date` | DATE | `policyRenewalDate`, `POLICY_RENEWAL_DATE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `policy_start_date` | DATE | `policyStartDate`, `POLICY_START_DATE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `radiology_findings` | TEXT | `radiologyFindings`, `RADIOLOGY_FINDINGS` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `radiology_report_datetime` | TIMESTAMP | `radiologyReportDatetime`, `RADIOLOGY_REPORT_DATETIME` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `refund_initiated_at` | TIMESTAMP | `refundInitiatedAt`, `REFUND_INITIATED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `refund_processed_at` | TIMESTAMP | `refundProcessedAt`, `REFUND_PROCESSED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `refund_processed_flag` | BOOLEAN | `refundProcessedFlag`, `REFUND_PROCESSED_FLAG` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `refund_reference_number` | VARCHAR | `refundReferenceNumber`, `REFUND_REFERENCE_NUMBER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `refund_status` | VARCHAR | `refundStatus`, `REFUND_STATUS` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `refund_transaction_id` | VARCHAR | `refundTransactionId`, `REFUND_TRANSACTION_ID` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `report_generated_at` | TIMESTAMP | `reportGeneratedAt`, `REPORT_GENERATED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `report_release_timestamp` | TIMESTAMP | `reportReleaseTimestamp`, `REPORT_RELEASE_TIMESTAMP` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `sample_collection_date` | DATE | `sampleCollectionDate`, `SAMPLE_COLLECTION_DATE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `sample_collection_time` | TIMESTAMP | `sampleCollectionTime`, `SAMPLE_COLLECTION_TIME` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `sample_drawn_at` | TIMESTAMP | `sampleDrawnAt`, `SAMPLE_DRAWN_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `settlement_date` | DATE | `settlementDate`, `SETTLEMENT_DATE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `settlement_method` | VARCHAR | `settlementMethod`, `SETTLEMENT_METHOD` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `settlement_status` | VARCHAR | `settlementStatus`, `SETTLEMENT_STATUS` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `settlement_transaction_id` | VARCHAR | `settlementTransactionId`, `SETTLEMENT_TRANSACTION_ID` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `specimen_acquisition_date` | DATE | `specimenAcquisitionDate`, `SPECIMEN_ACQUISITION_DATE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `specimen_collection_datetime` | TIMESTAMP | `specimenCollectionDatetime`, `SPECIMEN_COLLECTION_DATETIME` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `specimen_pickup_datetime` | TIMESTAMP | `specimenPickupDatetime`, `SPECIMEN_PICKUP_DATETIME` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `subscription_status` | VARCHAR | `subscriptionStatus`, `SUBSCRIPTION_STATUS` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `swab_collection_timestamp` | TIMESTAMP | `swabCollectionTimestamp`, `SWAB_COLLECTION_TIMESTAMP` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `test_report_finalized_at` | TIMESTAMP | `testReportFinalizedAt`, `TEST_REPORT_FINALIZED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `test_specimen_received_at` | TIMESTAMP | `testSpecimenReceivedAt`, `TEST_SPECIMEN_RECEIVED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_approved` | BOOLEAN | `transactionApproved`, `TRANSACTION_APPROVED` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_cancelled` | BOOLEAN | `transactionCancelled`, `TRANSACTION_CANCELLED` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_channel` | VARCHAR | `transactionChannel`, `TRANSACTION_CHANNEL` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_completed` | BOOLEAN | `transactionCompleted`, `TRANSACTION_COMPLETED` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_datetime` | TIMESTAMP | `transactionDatetime`, `TRANSACTION_DATETIME` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_failed` | BOOLEAN | `transactionFailed`, `TRANSACTION_FAILED` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_final_status` | VARCHAR | `transactionFinalStatus`, `TRANSACTION_FINAL_STATUS` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_pending` | VARCHAR | `transactionPending`, `TRANSACTION_PENDING` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_processed_at` | TIMESTAMP | `transactionProcessedAt`, `TRANSACTION_PROCESSED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_recorded_at` | TIMESTAMP | `transactionRecordedAt`, `TRANSACTION_RECORDED_AT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_reference_id` | VARCHAR | `transactionReferenceId`, `TRANSACTION_REFERENCE_ID` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_rejected` | VARCHAR | `transactionRejected`, `TRANSACTION_REJECTED` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_result` | VARCHAR | `transactionResult`, `TRANSACTION_RESULT` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_status_code` | VARCHAR | `transactionStatusCode`, `TRANSACTION_STATUS_CODE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_tracking_number` | VARCHAR | `transactionTrackingNumber`, `TRANSACTION_TRACKING_NUMBER` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `transaction_type_status` | VARCHAR | `transactionTypeStatus`, `TRANSACTION_TYPE_STATUS` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `treatment_record_reference` | VARCHAR | `treatmentRecordReference`, `TREATMENT_RECORD_REFERENCE` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `urine_collection_timestamp` | TIMESTAMP | `urineCollectionTimestamp`, `URINE_COLLECTION_TIMESTAMP` | — | — | Workflow or record context. Add casing variants after the first pass. |
| `urine_protein_result` | VARCHAR | `urineProteinResult`, `URINE_PROTEIN_RESULT` | — | — | Workflow or record context. Add casing variants after the first pass. |

### Defer

| Original name | Type | Casing additions | Optional shorthand | Blocked candidate and other owner | Reason |
|---|---|---|---|---|---|
| `abha_number` | VARCHAR | — | — | `abhaNumber` (`abha_id`)<br>`ABHA_NUMBER` (`abha_id`) | Both casing candidates collide with another original name. |
| `access_enabled` | BOOLEAN | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_active` | BOOLEAN | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_deactivated` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_disabled` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_enabled` | BOOLEAN | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_expired` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_holder_number` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_identifier` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_locked` | BOOLEAN | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_no` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_reference_number` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_registration_email` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_status_code` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_suspended` | BOOLEAN | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_validity_status` | BOOLEAN | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `account_verified` | BOOLEAN | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `annual_compensation_value` | DECIMAL | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `banking_account_id` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `bilirubin_result` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `birth_date` | DATE | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `birth_date_record` | DATE | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `birth_day_date` | DATE | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `blood_glucose_value` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `blood_pressure_reading` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `branch_identification_code` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `branch_routing_number` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `cholesterol_result` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `chronic_condition_details` | TEXT | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `coverage_certificate_id` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `coverage_limit_amount` | DECIMAL | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `coverage_percentage` | DECIMAL | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `created_on` | TIMESTAMP | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `created_timestamp` | TIMESTAMP | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `current_account_number` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `current_residential_address` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `customer_deposit_account` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `date_of_birth_verified` | DATE | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `declared_income_amount` | DECIMAL | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `deductible_amount` | DECIMAL | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `deposit_account_number` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `dob` | DATE | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `dob_value` | DATE | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `electrolyte_test_result` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `email_contact_reference` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `emergency_contact_email` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `emergency_mobile_number` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `employee_birth_date` | DATE | — | — | `employeeBirthDate` (`date_of_birth`)<br>`EMPLOYEE_BIRTH_DATE` (`date_of_birth`) | Both casing candidates collide with another original name. |
| `employment_role` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `financial_asset_value` | DECIMAL | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `financial_institution_code` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `financial_liability_value` | DECIMAL | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `fund_transfer_account` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `haematocrit_value` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `haemoglobin_result` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `health_id_number` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `health_plan_member_id` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `home_address_line` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `household_income_amount` | DECIMAL | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `institution_branch_code` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `is_account_locked` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_account_verified` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_approved` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_archived` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_available` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_cancelled` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_completed` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_current` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_deleted` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_enabled` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_locked` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_processed` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_reversed` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_subscription_active` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_suspended` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_transaction_reversed` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_transaction_successful` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_valid` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `is_verified` | BOOLEAN | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `job_role` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `job_title` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `kidney_function_result` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `liver_function_result` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `login_enabled` | BOOLEAN | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `member_coverage_identifier` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `member_created_at` | TIMESTAMP | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `member_date_of_birth` | DATE | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `member_dob` | DATE | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `membership_registration_date` | DATE | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `membership_status` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `monthly_income_value` | DECIMAL | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `national_health_id` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `national_identity_number` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `next_of_kin_name` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `next_of_kin_phone` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `next_of_kin_relationship` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `normal_range` | VARCHAR | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `official_email_id` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `oxygen_saturation_value` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `pathologist_comments` | TEXT | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `patient_abha_number` | VARCHAR | — | — | `patientAbhaNumber` (`abha_id`)<br>`PATIENT_ABHA_NUMBER` (`abha_id`) | Both casing candidates collide with another original name. |
| `patient_passport_no` | VARCHAR | — | — | `patientPassportNo` (`passport_number`)<br>`PATIENT_PASSPORT_NO` (`passport_number`, `patient_passport_number`) | Both casing candidates collide with another original name. |
| `payment_type` | VARCHAR | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `permanent_account_no` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `permanent_residential_address` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `personal_email_id` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `platelet_count_value` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `primary_contact_email` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `processing_state` | VARCHAR | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `processing_status` | VARCHAR | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `professional_designation` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `professional_role` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `profile_active` | BOOLEAN | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `record_created_at` | TIMESTAMP | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `record_is_enabled` | BOOLEAN | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `red_blood_cell_count` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `reference_interval` | VARCHAR | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `registered_birth_date` | DATE | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `registered_email_address` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `registered_mobile_number` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `registered_residence_address` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `registration_date` | DATE | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `residential_address_line_1` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `residential_address_line_2` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `residential_building_address` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `residential_street_address` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `result_published_at` | TIMESTAMP | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `salary_account_number` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `savings_account_number` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `secondary_contact_email` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `secondary_phone_number` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `serum_creatinine_level` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `specimen_collected_at` | TIMESTAMP | — | — | `specimenCollectedAt` (`collected_at`)<br>`SPECIMEN_COLLECTED_AT` (`collected_at`) | Both casing candidates collide with another original name. |
| `test_interpretation_details` | TEXT | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `test_normal_range` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `test_result_comment` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `thyroid_stimulating_hormone` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `transaction_date` | DATE | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `transaction_reference` | VARCHAR | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `transaction_state` | VARCHAR | — | — | — | Generic name or flag. Require a concrete schema example before adding spellings. |
| `travel_document_number` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `uric_acid_level` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `user_account_status` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `user_email_identifier` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `verified_email_address` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `verified_mobile_number` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `vitamin_d_result` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `white_blood_cell_count` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `work_department` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
| `work_specialisation` | VARCHAR | — | — | — | Lower-priority for this pass. Look for usage in a future schema sample. |
