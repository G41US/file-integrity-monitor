import tempfile
from pathlib import Path
from file_integrity.fim import create_baseline, compare_baseline

def test_fim_create_and_compare(tmp_path):
    d = tmp_path / 'watched'
    d.mkdir()
    f1 = d / 'a.txt'
    f1.write_text('hello')
    f2 = d / 'b.txt'
    f2.write_text('world')
    baseline = create_baseline(d)
    # modify one file
    f1.write_text('changed')
    report = compare_baseline(baseline, d)
    assert 'modified' in report
    assert len(report['modified']) == 1
