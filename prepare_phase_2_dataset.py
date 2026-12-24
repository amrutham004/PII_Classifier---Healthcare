"""Create the approved Phase 2 candidates from the grouped RegulationFlow master."""

import io
from collections import defaultdict
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent
FOLDER = ROOT / 'pii_classification - training dataset'
ORIGINAL, NAME, TYPE, DESCRIPTION = (
    'original_column_name', 'variation', 'data_type', 'schema_text',
)
LABELS = ['pii_category', 'pii_status', 'sensitivity_level', 'confidentiality_level']
CATEGORY = LABELS[0]
INPUT = [NAME, TYPE, DESCRIPTION]
COLUMNS = [ORIGINAL, *INPUT, *LABELS]
REWRITES = {
    'email_address': 'Address used to contact the employee or patient electronically',
    'alternate_email': 'Secondary address for electronic correspondence',
    'full_name': 'Given and family names of the individual in full',
    'mobile_number': 'Individual’s cellular telephone no.',
    'aadhaar_number': '12-digit UIDAI identifier assigned to the individual',
    'passport_number': 'Travel document no. recorded for the individual',
    'emergency_contact_number': 'Telephone no. to call in an emergency',
}
CLARIFICATIONS = {
    'company_pan_ref': 'PAN of the incorporated company issuing the tax invoice',
    'merchant_collection_vpa': 'VPA of the incorporated company shown on the collection QR',
    'reminder_email_template': 'Internal key of the reusable reminder template',
    'referring_doctor_email': 'Work inbox assigned to the individual referring doctor',
}
GENERIC_NAMES = {
    'attr_1', 'attr1', 'field_1', 'ref_code', 'ref_cd', 'remarks', 'notes',
    'comments', 'misc', 'value_1',
}
NEW_CASES = [
    ('booking_rejection_remarks', 'remarks', 'TEXT',
     'Reason the booking request was rejected', 'Operational Status'),
    ('template_key_ref_code', 'ref_code', 'VARCHAR',
     'Key of the reusable reminder template', 'Internal Record Identifier'),
    ('import_job_attr', 'attr_1', 'VARCHAR',
     'State of this import job', 'Operational Status'),
    ('qualification_level', 'qualification_level', 'VARCHAR',
     'Highest credential completed by the applicant', 'Educational Information'),
    ('qualification_award_year', 'qualification_award_year', 'INTEGER',
     'Year the applicant received their qualification', 'Educational Information'),
    ('orientation_self_description', 'orientation_self_description', 'TEXT',
     'How the individual describes their sexual orientation', 'Sexual Orientation'),
    ('contracted_provider_org_code', 'contracted_provider_org_code', 'VARCHAR',
     'Internal code for the incorporated provider named in the contract', 'Organizational Identifier'),
    ('company_billing_helpdesk_email', 'company_billing_helpdesk_email', 'VARCHAR',
     'Shared billing helpdesk inbox of the incorporated provider', 'Organizational Contact Information'),
    ('corporate_refund_account_no', 'corporate_refund_account_no', 'VARCHAR',
     'Account to which refunds owed to the incorporated provider are paid', 'Organizational Financial Identifier'),
    ('portal_last_export_at', 'portal_last_export_at', 'TIMESTAMP',
     'Time when the identified portal user last exported a report', 'Digital Activity Information'),
]


def read(path):
    return pd.read_csv(path, dtype=str, keep_default_na=False, encoding='utf-8-sig')


def rebuild_flat_baseline(grouped_path):
    """Expand each original's spellings in stored row and spelling order."""
    grouped = read(grouped_path)
    assert list(grouped) == COLUMNS and grouped.shape == (701, 8)
    assert grouped[ORIGINAL].is_unique
    spellings = grouped[NAME].str.split(', ', regex=False)
    baseline = grouped.assign(**{NAME: spellings}).explode(NAME, ignore_index=True)
    assert baseline.shape == (5774, 8)
    assert baseline[NAME].str.strip().ne('').all()
    assert not baseline[NAME].str.contains(',', regex=False).any()
    assert not baseline.duplicated([ORIGINAL, NAME]).any()
    return baseline


def prepare():
    # 1. Rebuild the flat baseline and recover the approved taxonomy tuples.
    baseline = rebuild_flat_baseline(FOLDER / 'pii_training_dataset_restructured.csv')
    taxonomy = read(FOLDER / 'regulationflow_final_dataset' / 'pii_category_taxonomy_final.csv')
    audit = read(FOLDER / 'pii_label_review.csv').set_index(ORIGINAL)
    assert len(taxonomy) == taxonomy[CATEGORY].nunique() == 53
    by_category = taxonomy.set_index(CATEGORY)
    labels = set(taxonomy[LABELS].itertuples(index=False, name=None))
    assert set(baseline[LABELS].itertuples(index=False, name=None)) == labels
    assert set(REWRITES) <= set(baseline[ORIGINAL])
    # 2. Revise baseline descriptions and expand only the explicit draft spellings.
    revised = baseline.copy()
    revised[DESCRIPTION] = revised[ORIGINAL].map(REWRITES).fillna(revised[DESCRIPTION])
    draft = read(ROOT / 'pii_negative_cases_draft.csv')
    assert len(draft) == 32 and draft[ORIGINAL].is_unique
    draft[DESCRIPTION] = draft[ORIGINAL].map(CLARIFICATIONS).fillna(draft[DESCRIPTION])
    draft.loc[draft[ORIGINAL].eq('slot_booking_date'), NAME] = 'slot_booking_date'
    draft.loc[draft[ORIGINAL].eq('login_ref'), NAME] = 'login_email'
    draft[NAME] = draft[NAME].str.split(', ', regex=False)
    draft = draft.explode(NAME, ignore_index=True)
    # 3. Restore two historical fields and add the contextual and category proposals.
    reference = read(FOLDER / 'regulationflow_final_dataset' / 'pii_training_dataset_final.csv')
    restored = reference.loc[reference[ORIGINAL].isin(['is_minor', 'email_template_id'])].copy()
    restored[DESCRIPTION] = restored[ORIGINAL].map({
        'is_minor': 'Age flag indicating whether the person is under 18',
        'email_template_id': 'Internal key of the reusable notification template',
    })
    restored = restored.rename(columns={'column_name': NAME})[COLUMNS].drop_duplicates()
    assert restored.groupby(ORIGINAL).size().to_dict() == {'email_template_id': 5, 'is_minor': 11}
    assert not set(restored[NAME]) & set(baseline[NAME])
    extra = pd.DataFrame(NEW_CASES, columns=[ORIGINAL, *INPUT, CATEGORY])
    extra = extra.join(by_category[LABELS[1:]], on=CATEGORY)[COLUMNS]
    candidate = pd.concat([revised, draft, restored, extra], ignore_index=True)
    for field in COLUMNS:
        assert candidate[field].str.strip().ne('').all()
    assert not candidate[NAME].str.contains(',', regex=False).any()
    assert candidate[TYPE].ne('UNKNOWN').all() and not candidate.duplicated().any()
    assert set(candidate[LABELS].itertuples(index=False, name=None)) == labels
    unchanged_fields = [field for field in COLUMNS if field != DESCRIPTION]
    pd.testing.assert_frame_equal(candidate.iloc[:len(baseline)][unchanged_fields], baseline[unchanged_fields])
    # 4. Generate blank descriptions, retain source names and group connected inputs.
    owners = defaultdict(set)
    categories = defaultdict(set)
    for spelling, original, category in candidate[[NAME, ORIGINAL, CATEGORY]].itertuples(index=False, name=None):
        owners[spelling.casefold()].add(original)
        categories[spelling.casefold()].add(category)
    parents = {name: name for name in candidate[ORIGINAL]}

    def parent(name):
        while name != parents[name]:
            name = parents[name]
        return name

    for names in owners.values():
        roots = sorted({parent(name) for name in names})
        for name in roots[1:]:
            parents[name] = roots[0]

    draft_names = set(draft[ORIGINAL])
    restored_names = set(restored[ORIGINAL])
    records = {}
    for row in candidate.to_dict('records'):
        spelling, original = row[NAME], row[ORIGINAL]
        normalized = spelling.casefold()
        reason = []
        if len(spelling) <= 2:
            reason.append('Short spelling')
        if len(categories[normalized]) > 1:
            reason.append('Multiple categories')
        if normalized in GENERIC_NAMES:
            reason.append('Generic spelling')
        review_flag = 'New example'
        if original in audit.index:
            review_flag = audit.at[original, 'master_action']
            if audit.at[original, 'type_check'] != 'Matched':
                review_flag += ' / ' + audit.at[original, 'type_check']
        elif original in draft_names:
            review_flag = 'Contextual draft'
        elif original in restored_names:
            review_flag = 'Historical restoration'
        for description in (row[DESCRIPTION], ''):
            label_tuple = ('Unresolved', '', '', '') if not description and reason else tuple(row[k] for k in LABELS)
            key = (spelling, row[TYPE], description)
            if key not in records:
                records[key] = (label_tuple, set(), set(), parent(original), '' if description else ', '.join(reason))
            saved_labels, sources, review_flags, group, _ = records[key]
            if saved_labels != label_tuple:
                raise ValueError(f'Conflicting categories for {spelling} ({row[TYPE]})')
            assert group == parent(original)
            sources.add(original)
            review_flags.add(review_flag)

    output = []
    for key, (values, sources, flags, group, reason) in records.items():
        output.append([*key, *values, ' | '.join(sorted(sources)), group,
                       ' | '.join(sorted(flags)), reason])
    examples = pd.DataFrame(output, columns=[
        *INPUT, *LABELS, 'source_original_names', 'evaluation_group', 'source_review_flags',
        'unresolved_reason',
    ])
    assert not examples.duplicated(INPUT).any()
    assert examples.groupby(examples[NAME].str.casefold()).evaluation_group.nunique().eq(1).all()
    assert examples.loc[examples[CATEGORY].eq('Unresolved'), DESCRIPTION].eq('').all()
    assert examples.loc[examples[CATEGORY].eq('Unresolved'), LABELS[1:]].eq('').all().all()
    assert set(examples.loc[examples[DESCRIPTION].ne(''), INPUT].itertuples(index=False, name=None)) == set(
        candidate[INPUT].itertuples(index=False, name=None)
    )
    # 5. Validate the serialized outputs before writing and reload both exports.
    for suffix, frame in [('candidate', candidate), ('training_examples', examples)]:
        path = FOLDER / f'pii_phase_2_{suffix}.csv'
        payload = frame.to_csv(index=False, lineterminator='\r\n').encode('utf-8')
        pd.testing.assert_frame_equal(read(io.BytesIO(payload)), frame)
        if path.exists():
            if path.read_bytes() != payload:
                raise FileExistsError(path)
        else:
            with path.open('xb') as handle:
                handle.write(payload)
        pd.testing.assert_frame_equal(read(path), frame)
    print('Baseline, contextual draft, restored, new:', len(baseline), len(draft), len(restored), len(extra))
    print('Candidate shape:', candidate.shape, 'original names:', candidate[ORIGINAL].nunique())
    print('Candidate label totals:', candidate['pii_status'].value_counts().to_dict())
    print('Training examples:', len(examples), 'described:', examples[DESCRIPTION].ne('').sum(),
          'blank:', examples[DESCRIPTION].eq('').sum(), 'Unresolved:', examples[CATEGORY].eq('Unresolved').sum())
    print('Groups:', examples.evaluation_group.nunique(), 'largest group:', examples.evaluation_group.value_counts().max())
    print('Candidate rows for the six priority categories:',
          candidate[CATEGORY].value_counts().reindex(sorted(set(extra[CATEGORY]) - {
              'Operational Status', 'Internal Record Identifier'
          })).to_dict())


if __name__ == '__main__':
    prepare()
