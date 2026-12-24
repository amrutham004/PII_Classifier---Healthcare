# Review of spellings under id

Five generic keys were confirmed. The 88 spellings below retain their existing rows pending evidence of the source table, key role, and referenced record.

## Confirmed generic keys

`id`, `rec_id`, `row_id`, `row_key`, `row_pk`

## Approved moves and consolidations

| Spelling | Destination | Applied change |
|---|---|---|
| `appoint_id` | `appointment_id` | Kept the existing exact destination row and removed its broad id assignment |
| `appointment_id` | `appointment_id` | Kept the existing exact destination row and removed its broad id assignment |
| `APPOINTMENT_ID` | `appointment_id` | Kept the existing exact destination row and removed its broad id assignment |
| `appointmentId` | `appointment_id` | Kept the existing exact destination row and removed its broad id assignment |
| `AppointmentId` | `appointment_id` | Kept the existing exact destination row and removed its broad id assignment |
| `appointmentID` | `appointment_id` | Kept the existing exact destination row and removed its broad id assignment |
| `AppointmentID` | `appointment_id` | Kept the existing exact destination row and removed its broad id assignment |
| `appt_id` | `appointment_id` | Kept the existing exact destination row and removed its broad id assignment |
| `appt_key` | `appointment_id` | Kept the existing exact destination row and removed its broad id assignment |
| `col_appointment_id` | `appointment_id` | Kept the existing exact destination row and removed its broad id assignment |
| `col_patient_id` | `patient_id` | Kept the existing exact destination row and removed its broad id assignment |
| `fld_appointment_id` | `appointment_id` | Kept the existing exact destination row and removed its broad id assignment |
| `fld_patient_id` | `patient_id` | Kept the existing exact destination row and removed its broad id assignment |
| `pat_id` | `patient_id` | Kept the existing exact destination row and removed its broad id assignment |
| `patient_id` | `patient_id` | Kept the existing exact destination row and removed its broad id assignment |
| `patientId` | `patient_id` | Kept the existing exact destination row and removed its broad id assignment |
| `PatientId` | `patient_id` | Kept the existing exact destination row and removed its broad id assignment |
| `patientID` | `patient_id` | Kept the existing exact destination row and removed its broad id assignment |
| `PatientID` | `patient_id` | Kept the existing exact destination row and removed its broad id assignment |
| `patientid` | `patient_id` | Kept the existing exact destination row and removed its broad id assignment |
| `apmt_id` | `appointment_id` | Moved with the appointment reference description and labels |

## Spellings awaiting source context

| Group | Count | Spellings |
|---|---:|---|
| Appointment or patient record keys | 4 | `appointmentrowid`, `appt_rec_id`, `PATIENT_RECORD_KEY`, `PATIENT_ROW_ID` |
| Billing keys | 18 | `b_id`, `bi`, `bi_id`, `bil_id`, `bill_id`, `bill_key`, `bill_rec_id`, `billing_id`, `billing_rec_id`, `BILLING_ROW_ID`, `billingRowId`, `BillingRowId`, `billingRowID`, `BillingRowID`, `billingrowid`, `bk`, `col_billing_id`, `fld_billing_id` |
| Employee keys | 20 | `col_employee_row_id`, `e_id`, `ei`, `em_id`, `emp_rec_id`, `emp_row_id`, `empl_row_id`, `employ_id`, `employee_id`, `EMPLOYEE_RECORD_KEY`, `EMPLOYEE_ROW_ID`, `employeeRecordKey`, `EmployeeRecordKey`, `employeerecordkey`, `employeeRowId`, `EmployeeRowId`, `employeeRowID`, `EmployeeRowID`, `employeerowid`, `fld_employee_row_id` |
| Laboratory or report keys | 22 | `col_lab_report_id`, `fld_lab_report_id`, `l_r_id`, `la_repo_id`, `lab_report_id`, `LAB_REPORT_ROW_ID`, `lab_rpt_id`, `lab_rpt_key`, `labReportRowId`, `LabReportRowId`, `labReportRowID`, `LabReportRowID`, `labreportrowid`, `lb_rep_id`, `li`, `lr`, `lr_id`, `lrd`, `lrid`, `lrpt_id`, `report_id`, `rpt_id` |
| Customer or user identifiers | 6 | `cu_id`, `cus_id`, `cust_id`, `customer_id`, `u_id`, `user_id` |
| Other ambiguous spellings | 18 | `ai`, `ap`, `ap_id`, `app_id`, `c_id`, `cd`, `i`, `p_id`, `pa_id`, `pd`, `pehchan`, `pehchan_sankhya`, `pehchansankhya`, `pi`, `pid`, `pt_id`, `ri`, `rk` |

For each spelling, confirm whether the field identifies the current row or references a distinct person, account, appointment, or other record. The master contains 93 rows under id after the approved corrections.
