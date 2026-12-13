"""Read-only GA4 report collector; no database or UI dependencies."""
import math
import re
from datetime import date, datetime, timedelta, timezone


def integer(value, label, low, high):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f'{label}: expected integer {low}..{high}')
    return value


def validate_config(config):
    dims, metrics, props = (config[k] for k in ('dimensions', 'metrics', 'properties'))
    if not isinstance(dims, list) or not 1 <= len(dims) <= 9:
        raise ValueError('dimensions: 1..9 required')
    if not isinstance(metrics, list) or not 1 <= len(metrics) <= 10:
        raise ValueError('metrics: 1..10 required')
    names = ['service', 'property_id', 'snapshot_id', 'fetched_at', 'rowid'] + dims + [m['name'] for m in metrics]
    if any(not isinstance(n, str) or not re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*', n) for n in names):
        raise ValueError('Only simple ASCII field identifiers are supported')
    if len({n.lower() for n in names}) != len(names):
        raise ValueError('Duplicate or reserved field name')
    if any(m['type'] not in ('integer', 'real') for m in metrics):
        raise ValueError('Unsupported metric storage type')
    if not isinstance(props, list) or not props:
        raise ValueError('properties must not be empty')
    seen = set()
    for p in props:
        pid, service = p['property_id'], p['service']
        if not isinstance(pid, str) or not re.fullmatch(r'[1-9][0-9]*', pid) or pid in seen:
            raise ValueError('Invalid or duplicate property ID')
        if not isinstance(service, str) or not service.strip():
            raise ValueError('Invalid service')
        seen.add(pid)
    integer(config['default_days'], 'default_days', 1, 3650)
    integer(config['page_size'], 'page_size', 1, 250000)
    integer(config['timeout_seconds'], 'timeout_seconds', 1, 600)


def resolve_dates(config, start=None, end=None, *, today=None):
    today = today or datetime.now(timezone(timedelta(hours=9))).date()
    if (start is None) != (end is None):
        raise ValueError('Specify both start and end dates, or neither')
    if start is None:
        return ((today - timedelta(days=config['default_days'])).isoformat(),
                (today - timedelta(days=1)).isoformat())
    if not all(re.fullmatch(r'\d{4}-\d{2}-\d{2}', v) for v in (start, end)):
        raise ValueError('Dates must be YYYY-MM-DD')
    a, b = date.fromisoformat(start), date.fromisoformat(end)
    if a > b or b > today:
        raise ValueError('Invalid date range (start > end or future date)')
    return a.isoformat(), b.isoformat()


def metric_value(value, kind):
    if kind == 'integer':
        if not re.fullmatch(r'[+-]?\d+', value):
            raise ValueError(f'Invalid integer metric: {value!r}')
        result = int(value)
        if not -(2**63) <= result < 2**63:
            raise ValueError('Metric exceeds SQLite integer range')
        return result
    result = float(value)
    if not math.isfinite(result):
        raise ValueError('Non-finite metric')
    return result


def collect_property(client, config, prop, start, end):
    dims = config['dimensions']
    metrics = config['metrics']
    names = [m['name'] for m in metrics]
    limit = config['page_size']
    rows, seen, pages = [], set(), []
    total = None
    while True:
        response = client.run_report(request={
            'property': 'properties/' + prop['property_id'],
            'date_ranges': [{'start_date': start, 'end_date': end}],
            'dimensions': [{'name': d} for d in dims],
            'metrics': [{'name': n} for n in names],
            'order_bys': [{'dimension': {'dimension_name': d, 'order_type': 'ALPHANUMERIC'}} for d in dims],
            'limit': limit, 'offset': len(rows)
        }, timeout=config['timeout_seconds'], retry=None)
        if [h.name for h in response.dimension_headers] != dims or [h.name for h in response.metric_headers] != names:
            raise ValueError('GA response headers differ from requested fields')
        count = response.row_count
        if count < 0 or (total is not None and total != count):
            raise ValueError('GA row_count changed during pagination')
        total = count
        batch = response.rows
        if len(batch) > limit or len(rows) + len(batch) > total or (not batch and len(rows) < total):
            raise ValueError('GA pagination is incomplete or inconsistent')
        meta = response.metadata
        pages.append({
            'offset': len(rows), 'rows': len(batch),
            'time_zone': meta.time_zone, 'currency_code': meta.currency_code,
            'data_loss_from_other_row': bool(meta.data_loss_from_other_row),
            'subject_to_thresholding': bool(meta.subject_to_thresholding),
            'sampling': [{'samples_read_count': s.samples_read_count, 'sampling_space_size': s.sampling_space_size} for s in meta.sampling_metadatas],
            'empty_reason': meta.empty_reason,
            'metric_types': [str(h.type_.name) if hasattr(h.type_, 'name') else str(h.type_) for h in response.metric_headers]
        })
        for r in batch:
            key = tuple(v.value for v in r.dimension_values)
            values = [v.value for v in r.metric_values]
            if len(key) != len(dims) or len(values) != len(metrics) or key in seen:
                raise ValueError('Invalid or duplicate GA dimension tuple')
            seen.add(key)
            rows.append((prop['service'], prop['property_id'], *key,
                         *(metric_value(v, m['type']) for v, m in zip(values, metrics))))
        if len(rows) == total:
            break
    return rows, {'service': prop['service'], 'property_id': prop['property_id'], 'row_count': total, 'pages': pages}
