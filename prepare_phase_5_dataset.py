"""Generate Phase 5 examples and verify a grouped split without fitting a model."""

from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import unicodedata

import numpy as np
import pandas as pd

from prepare_phase_2_dataset import (
    CATEGORY, COLUMNS, DESCRIPTION, FOLDER, GENERIC_NAMES, INPUT,
    LABELS, NAME, ORIGINAL, TYPE, read,
)


PARTITIONS = ('train', 'validation', 'test')
DIAGNOSTIC = 'shared_spelling_diagnostic'
UNRESOLVED = 'Unresolved'
MASTER_DIGEST = 'f0505c6a437abda9d5a196e9e9adca291d143f667586deedb6870aed43e2e636'


def normalize_name(value):
    return ''.join(char for char in unicodedata.normalize('NFKC', value).casefold() if char.isalnum())


def normalize_description(value):
    return ' '.join(unicodedata.normalize('NFKC', value).casefold().split())


def source_metadata(master, audit):
    metadata = {}
    for original in master[ORIGINAL].unique():
        if original in audit.index:
            record = audit.loc[original]
            flag = record.master_action
            if record.type_check != 'Matched':
                flag += ' / ' + record.type_check
            requires_review = flag != 'Copied from reference'
        elif original in {'is_minor', 'email_template_id'}:
            flag, requires_review = 'Restored historical reference', False
        else:
            flag, requires_review = 'Reviewed Phase 4 case', False
        metadata[original] = (flag, requires_review)
    return metadata


def generate_examples(master, metadata):
    # 1. Derive ambiguity from the complete master before making any split.
    owners = master.groupby('_name')[ORIGINAL].agg(set)
    shared = set(owners[owners.str.len().gt(1)].index)
    multiple_categories = set(master.groupby('_name')[CATEGORY].nunique().loc[lambda x: x.gt(1)].index)
    generic = {normalize_name(name) for name in GENERIC_NAMES}
    examples = {}
    for row in master.to_dict('records'):
        name, kind, desc = (row[field] for field in INPUT)
        original, normalized = row[ORIGINAL], row['_name']
        reasons = []
        if len(normalized) <= 2:
            reasons.append('Short spelling')
        if normalized in multiple_categories:
            reasons.append('Multiple categories')
        if normalized in generic:
            reasons.append('Generic spelling')
        for description in (desc, ''):
            key = (name, kind, description)
            label_values = ((UNRESOLVED, '', '', '') if reasons and not description
                            else tuple(row[column] for column in LABELS))
            if key not in examples:
                examples[key] = (label_values, set(), '' if description else ' | '.join(reasons))
            saved_labels, sources, _ = examples[key]
            if saved_labels != label_values:
                raise ValueError(f'Identical input has conflicting labels for {name} ({kind}).')
            sources.add(original)

    # 2. Keep all original-name provenance when duplicate inputs are consolidated.
    output = []
    for key, (label_values, sources, reason) in examples.items():
        flags = {metadata[source][0] for source in sources}
        pending_review = any(metadata[source][1] for source in sources)
        output.append([
            *key, *label_values, 'yes' if key[2] else 'no', ' | '.join(sorted(sources)),
            ' | '.join(sorted(flags)), 'yes' if pending_review else 'no', reason,
        ])
    frame = pd.DataFrame(output, columns=[
        *INPUT, *LABELS, 'has_description', 'source_original_names', 'source_review_flags',
        'source_review_required', 'unresolved_reason',
    ])
    frame['_name'] = frame[NAME].map(normalize_name)
    frame['_description'] = frame[DESCRIPTION].map(normalize_description)
    return frame, shared


def group_originals(master, shared):
    # 3. Join retained originals whose non-empty descriptions match after normalization.
    retained = master.loc[~master['_name'].isin(shared)]
    parents = dict.fromkeys(retained[ORIGINAL].unique())
    for original in parents:
        parents[original] = original

    def root(original):
        while original != parents[original]:
            original = parents[original]
        return original

    for originals in retained.groupby('_description')[ORIGINAL].agg(set):
        roots = sorted({root(original) for original in originals})
        for original in roots[1:]:
            parents[original] = roots[0]
    return {original: root(original) for original in parents}


def assign_partitions(groups):
    # 4. Select a deterministic category-aware allocation near 70/15/15 by row count.
    rng = np.random.default_rng(42)
    targets = np.array([.70, .15, .15])
    blocks = []
    for _, block in groups.groupby('category'):
        indexes = groups.index.get_indexer(block.index)
        number = len(block)
        test = max(1, round(.15 * number)) if number >= 2 else 0
        validation = max(1, round(.15 * number)) if number >= 3 else 0
        eligible = np.flatnonzero(block['eligible'].to_numpy())
        required = [0]
        if len(eligible) >= 2:
            required.append(2)
        if len(eligible) >= 3:
            required.append(1)
        remaining = np.array([number - test - validation, validation, test])
        remaining[required] -= 1
        assert len(eligible) and (remaining >= 0).all()
        choices = np.repeat(np.arange(3), remaining)
        blocks.append((indexes, block['size'].to_numpy(), eligible, required, choices))
    best_score = float('inf')
    total_rows = groups['size'].sum()
    for _ in range(1600):
        candidate = np.empty(len(groups), dtype=int)
        totals = np.zeros(3)
        category_score = 0.0
        for indexes, sizes, eligible, required, choices in blocks:
            assigned = rng.permutation(eligible)[:len(required)]
            assignment = np.full(len(indexes), -1)
            assignment[assigned] = required
            assignment[assignment == -1] = rng.permutation(choices)
            counts = np.bincount(assignment, weights=sizes, minlength=3)
            candidate[indexes] = assignment
            totals += counts
            category_score += np.square(counts / sizes.sum() - targets).sum()
        score = 15 * np.square(totals / total_rows - targets).sum() + category_score / len(blocks)
        if score < best_score:
            best_score, best = score, candidate.copy()
    return dict(zip(groups.index, (PARTITIONS[index] for index in best)))


def prepare(target=None):
    master_path = FOLDER / 'pii_training_dataset_restructured_updated.csv'
    taxonomy_path = FOLDER / 'regulationflow_final_dataset/pii_category_taxonomy_final.csv'
    audit_path = FOLDER / 'pii_label_review.csv'
    source_paths = [master_path, taxonomy_path, audit_path]
    fingerprints = {path: sha256(path.read_bytes()).hexdigest() for path in source_paths}
    assert fingerprints[master_path] == MASTER_DIGEST
    master, taxonomy = read(master_path), read(taxonomy_path)
    audit = read(audit_path).set_index(ORIGINAL)
    assert list(master) == COLUMNS and master.shape == (5868, 8)
    assert not master.duplicated(INPUT).any() and master.ne('').all().all()
    taxonomy_labels = set(taxonomy[LABELS].itertuples(index=False, name=None))
    assert len(taxonomy_labels) == 53
    assert set(master[LABELS].itertuples(index=False, name=None)) == taxonomy_labels
    master['_name'] = master[NAME].map(normalize_name)
    master['_description'] = master[DESCRIPTION].map(normalize_description)
    assert master['_name'].ne('').all() and master['_description'].ne('').all()

    generated, shared = generate_examples(master, source_metadata(master, audit))
    diagnostic = generated['_name'].isin(shared)
    main = generated.loc[~diagnostic].copy()
    assert not main.source_original_names.str.contains(' | ', regex=False).any()
    main['evaluation_group'] = main.source_original_names.map(group_originals(master, shared))
    original_category = master.drop_duplicates(ORIGINAL).set_index(ORIGINAL)[CATEGORY]
    main['_original_category'] = main.source_original_names.map(original_category)
    assert main.groupby('evaluation_group')._original_category.nunique().eq(1).all()
    main['_eligible'] = main[CATEGORY].ne(UNRESOLVED) & main.source_review_required.eq('no')
    groups = main.groupby('evaluation_group').agg(
        size=(NAME, 'size'), category=('_original_category', 'first'), eligible=('_eligible', 'any'),
    )
    main['partition'] = main.evaluation_group.map(assign_partitions(groups))
    generated['partition'] = main.partition.reindex(generated.index, fill_value=DIAGNOSTIC)
    generated['evaluation_group'] = main.evaluation_group.reindex(generated.index, fill_value='')
    generated['use_for_category_model'] = (
        ~diagnostic & generated[CATEGORY].ne(UNRESOLVED) & generated.source_review_required.eq('no')
    ).map({True: 'yes', False: 'no'})

    # 5. Prove the split invariants before export, then verify the saved CSV.
    assert main.partition.notna().all() and set(main.partition) == set(PARTITIONS)
    for field in ('source_original_names', '_name', 'evaluation_group'):
        assert main.groupby(field).partition.nunique().eq(1).all()
    described = main[main['_description'].ne('')]
    assert described.groupby('_description').partition.nunique().eq(1).all()
    assert main.groupby(['_name', TYPE, '_description']).partition.nunique().eq(1).all()
    assert not generated.duplicated(INPUT).any()
    assert not set(main['_name']) & set(generated.loc[diagnostic, '_name'])
    assert set(generated.loc[generated[DESCRIPTION].ne(''), INPUT + LABELS].itertuples(index=False, name=None)) == set(
        master[INPUT + LABELS].itertuples(index=False, name=None)
    )
    unresolved = generated[CATEGORY].eq(UNRESOLVED)
    assert generated.loc[unresolved, [DESCRIPTION, *LABELS[1:]]].eq('').all().all()
    assert generated.loc[~unresolved, LABELS].ne('').all().all()
    assert set(generated.loc[generated[CATEGORY].ne(UNRESOLVED), LABELS].itertuples(index=False, name=None)) == taxonomy_labels
    eligible_groups = groups.loc[groups.eligible, 'category'].value_counts()
    for partition, minimum in [('train', 1), ('test', 2), ('validation', 3)]:
        usable = generated.loc[
            generated.partition.eq(partition) & generated.use_for_category_model.eq('yes'), CATEGORY
        ]
        assert set(usable) >= set(eligible_groups[eligible_groups.ge(minimum)].index)

    export = generated.drop(columns=['_name', '_description'])
    target = target if target is not None else FOLDER / 'pii_training_set.csv'
    payload = export.to_csv(index=False, lineterminator='\r\n').encode('utf-8')
    pd.testing.assert_frame_equal(read(BytesIO(payload)), export)
    if target.exists():
        if target.read_bytes() != payload:
            raise FileExistsError(target)
    else:
        with target.open('xb') as stream:
            stream.write(payload)
    pd.testing.assert_frame_equal(read(target), export)
    assert all(sha256(path.read_bytes()).hexdigest() == digest for path, digest in fingerprints.items())
    print('Export:', export.shape, 'SHA-256:', sha256(target.read_bytes()).hexdigest())
    print('Shared normalized spellings:', len(shared))
    for partition in (*PARTITIONS, DIAGNOSTIC):
        rows = export[export.partition.eq(partition)]
        labeled = rows[rows[CATEGORY].ne(UNRESOLVED)]
        available = rows[rows.use_for_category_model.eq('yes')]
        print(partition, len(rows), 'described', rows[DESCRIPTION].ne('').sum(),
              'blank', rows[DESCRIPTION].eq('').sum(), 'Unresolved', rows[CATEGORY].eq(UNRESOLVED).sum(),
              'taxonomy categories', labeled[CATEGORY].nunique(), 'available rows', len(available),
              'available categories', available[CATEGORY].nunique())
        if partition != DIAGNOSTIC:
            print('  Missing taxonomy categories:', sorted(set(master[CATEGORY]) - set(labeled[CATEGORY])))
            print('  Eligible category groups with one group:',
                  available.groupby(CATEGORY).evaluation_group.nunique().eq(1).sum())
    print('Zero overlap in originals, normalized names, normalized descriptions and normalized inputs across primary splits.')


if __name__ == '__main__':
    prepare()
