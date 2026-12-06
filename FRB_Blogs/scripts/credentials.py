"""Read service credentials from the user's configuration directory, not project files."""
import json
from pathlib import Path


def read_api_key(service):
    path = Path.home() / '.config' / service / 'credentials.json'
    try:
        data = json.loads(path.read_text(encoding='utf-8-sig'))
    except FileNotFoundError:
        raise ValueError(f'Credentials file missing: {path}') from None
    except (OSError, UnicodeError, ValueError):
        # Do not include decoder errors or file contents in logs.
        raise ValueError(f'Cannot read credentials JSON: {path}') from None
    key = data.get('api_key') if isinstance(data, dict) else None
    if not isinstance(key, str) or not key.strip():
        raise ValueError(f'api_key is missing or empty: {path}')
    return key.strip()
