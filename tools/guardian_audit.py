"""Versioned audit envelopes. Severity is an explicit reviewer decision."""
from copy import deepcopy
try:
    from .guardian_contracts import validate_finding
except ImportError:
    try:
        from tools.guardian_contracts import validate_finding
    except ImportError:
        from guardian_contracts import validate_finding

SCHEMA = 'guardian-audit-2'
LEGACY = 'guardian-audit-1'
SEVERITIES = ('critical', 'high', 'medium', 'low', 'info')


def audit_finding(finding, *, severity):
    """Adapt one closed professional finding without changing it or guessing impact."""
    if severity not in SEVERITIES:
        raise ValueError('Explicit severity required')
    validate_finding(finding)
    if any(not isinstance(x, str) for x in finding['limitations']):
        raise ValueError('Limitations must be strings')
    return {'severity': severity, 'finding': deepcopy(finding)}


def validate_findings(report, errors, critical):
    schema = report.get('schema')
    if schema not in (SCHEMA, LEGACY):
        errors.append('Expected guardian-audit-2 or a versioned guardian-audit-1 report')
        return []
    warnings = []
    if schema == LEGACY:
        warnings.append('Legacy audit v1: limited validation. Preserve the source and use '
                        'audit_finding(canonical_finding, severity=...) for v2. '
                        'Never infer severity from priority.')
    records = report.get('findings', [] if schema == LEGACY else None)
    if not isinstance(records, list):
        errors.append('Findings must be a list')
        return warnings
    seen = set()
    for index, row in enumerate(records):
        try:
            if not isinstance(row, dict) or row.get('severity') not in SEVERITIES:
                raise ValueError('Invalid severity')
            if schema == SCHEMA:
                if set(row) != {'severity', 'finding'}:
                    raise ValueError('Expected severity and nested professional finding')
                audit_finding(**row)
                ident = row['finding']['id']
            else:
                ident = row.get('id')
                evidence = row.get('evidence')
                if (not isinstance(ident, str) or not ident.strip() or
                        not isinstance(row.get('impact'), str) or not row['impact'].strip() or
                        not isinstance(evidence, list) or not evidence or
                        any(not isinstance(e, str) or not e.strip() for e in evidence)):
                    raise ValueError('Incomplete legacy finding. Supply id, impact and evidence before migration')
            if ident in seen:
                raise ValueError('Duplicate finding ID')
            seen.add(ident)
            if row['severity'] in ('critical', 'high'):
                critical.append('finding:' + ident)
        except ValueError as exc:
            errors.append(f'findings[{index}]: {exc}')
    return warnings
