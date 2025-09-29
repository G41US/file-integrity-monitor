# File Integrity Monitor (FIM)

Simple CLI tool to create a baseline of file hashes and check for changes.

## Usage

Initialize baseline:

```bash
python -m file_integrity.cli --init ./watched_dir --baseline baseline.json
```

Check changes:

```bash
python -m file_integrity.cli --check ./watched_dir --baseline baseline.json
```
