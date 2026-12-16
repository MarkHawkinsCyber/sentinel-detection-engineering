#!/usr/bin/env python3
"""Static repository consistency checks, NOT tenant or KQL validation."""
from pathlib import Path
import json
import sys
ROOT=Path(__file__).resolve().parents[1]

def validate():
    errors=[]
    dirs=sorted(p for p in (ROOT/'analytics').iterdir() if p.is_dir())
    if len(dirs)<5: errors.append('Expected at least five detections')
    for folder in dirs:
        for filename in ('query.kql','metadata.json','README.md'):
            if not (folder/filename).is_file(): errors.append(f'{folder.name}: missing {filename}')
        meta=folder/'metadata.json'
        if not meta.exists(): continue
        try: data=json.loads(meta.read_text(encoding='utf-8'))
        except (json.JSONDecodeError,UnicodeError) as exc:
            errors.append(f'{folder.name}: invalid JSON: {exc}');continue
        for key in ('name','source_tables','severity_suggestion','deployment_format','query_frequency_minutes_suggestion','query_period_minutes_suggestion'):
            if not data.get(key): errors.append(f'{folder.name}: missing {key}')
        if data.get('deployment_format','').startswith('DOCUMENTATION ONLY') is False:
            errors.append(f'{folder.name}: must describe non-deployable format')
        if (folder/'query.kql').exists() and 'ago(' not in (folder/'query.kql').read_text(encoding='utf-8'):
            errors.append(f'{folder.name}: KQL lacks bounded lookback')
    return errors

if __name__=='__main__':
    issues=validate()
    print('\n'.join(issues) if issues else 'Static detection package checks passed (not tenant validated).')
    sys.exit(bool(issues))
