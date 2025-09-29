import argparse
from pathlib import Path
from .fim import create_baseline, save_baseline, load_baseline, compare_baseline

def main():
    parser = argparse.ArgumentParser(description='File Integrity Monitor')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--init', help='Create a baseline for DIRECTORY')
    group.add_argument('--check', help='Check DIRECTORY against baseline')
    parser.add_argument('--baseline', '-b', required=True, help='Baseline JSON file path')
    args = parser.parse_args()

    baseline_path = Path(args.baseline)
    if args.init:
        d = Path(args.init)
        baseline = create_baseline(d)
        save_baseline(baseline, baseline_path)
        print(f'Baseline saved: {len(baseline)} files')
    elif args.check:
        d = Path(args.check)
        baseline = load_baseline(baseline_path)
        report = compare_baseline(baseline, d)
        print('Report:')
        for k,v in report.items():
            print(f'{k}: {len(v)}')
            for p in v[:10]:
                print('  -', p)

if __name__ == '__main__':
    main()
