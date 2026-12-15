# SPDX-FileCopyrightText: 2026 Michael Garcia and contributors
# SPDX-License-Identifier: MPL-2.0
"""File: src/ysl_components/motors.py
Purpose: Validate manufacturer motor tables and resolve documented configurations.
Author: Codex. Contact: Pending confirmation. Decision: DEV-2026-12-15-001.
Only local data is read. The schema and joins never execute catalog expressions.
"""
from fractions import Fraction
import hashlib
import json
from math import isfinite, prod

import yaml
from jsonschema import Draft202012Validator

from .loader import ParseFailure, load_yaml_text, schema_directory


def _require(condition, message):
    if not condition:
        raise ValueError(message)


def _ref(tables, section, key):
    """Resolve a family-local ID or reject a dangling reference."""
    if key is None:
        return {}
    if key not in tables.get(section, {}):
        raise ValueError(f'Unknown {section} reference {key}')
    return tables[section][key]


def _validate(tables):
    """Check relationships and physical invariants that span source records."""
    _require(tables.get('items'), 'Missing manufacturer items')
    for key, box in tables.get('gearboxes', {}).items():
        _require(len(box['driven']) == len(box['drivers']), f'Unequal gear stages in {key}')
    for key, sensor in tables.get('encoders', {}).items():
        _require(sensor.get('supply_min_V', 0) <= sensor.get('supply_max_V', 0),
                 f'Reversed supply limits in {key}')
        positions = [v['position'] for v in sensor.get('pins', {}).values()]
        _require(len(set(positions)) == len(positions), f'Duplicate pin in {key}')
    for option in tables.get('options', {}).values():
        _ref(tables, 'encoders', option.get('encoder'))
    for row in tables.get('performance', {}).values():
        _ref(tables, 'motors', row['motor'])
        _ref(tables, 'gearboxes', row.get('gearbox'))
        _ref(tables, 'options', row.get('option'))
    for sku, binding in tables['items'].items():
        motor = _ref(tables, 'motors', binding['motor'])
        box = _ref(tables, 'gearboxes', binding.get('gearbox'))
        option = _ref(tables, 'options', binding.get('option'))
        sensor = _ref(tables, 'encoders', option.get('encoder'))
        row = _ref(tables, 'performance', binding.get('performance'))
        if row:
            for key in ('motor', 'gearbox', 'option'):
                if key != 'option' or key in row:
                    _require(binding.get(key) == row.get(key), f'Performance mismatch on {sku}: {key}')
        if 'body_length_max_mm' in option:
            _require(box.get('size', 'standard') in option['body_length_max_mm'],
                     f'Missing body size for {sku}')
        if motor['motion'] == 'linear':
            _require(not box and not any(k in row for k in ('no_load_rpm', 'peak_efficiency_rpm',
                     'peak_efficiency_kgf_mm', 'extrapolated_stall_kgf_mm')), f'Rotary data on linear item {sku}')
        else:
            _require('no_load_mm_s' not in row, f'Linear speed on rotary item {sku}')
        if sensor:
            _require((motor['motion'] == 'linear') == (sensor['measures'] == 'linear_position'),
                     f'Incompatible measurement on {sku}')


def load_motors(catalog):
    """Read strictly parsed YAML, hash all inputs and join only within registered families."""
    definitions = {f.document['id']: f.document for f in catalog.files if f.schema_ok}
    groups = {}
    digest = hashlib.sha256(catalog.digest.encode())
    paths = sorted(catalog.root.rglob('*.motor.yml'))
    expected = {key for key, doc in definitions.items()
                if doc.get('module', {}).get('module_type') == 'motor_family'}
    if paths:
        schema = schema_directory() / 'motors' / 'motor.schema.json'
        validator = Draft202012Validator(json.loads(schema.read_text(encoding='utf-8')))
    for path in paths:
        relative = path.relative_to(catalog.root).as_posix()
        _require(not path.is_symlink() and path.resolve().is_relative_to(catalog.root),
                 f'Invalid table path {relative}')
        raw = path.read_bytes()
        digest.update(relative.encode() + b'\0' + hashlib.sha256(raw).digest())
        try:
            doc = load_yaml_text(raw.decode('utf-8'))
        except (ParseFailure, UnicodeError) as error:
            raise ValueError(f'{relative}: {error}') from error
        error = next(validator.iter_errors(doc), None)
        if error:
            raise ValueError(f'{relative} {error.json_path}: {error.message[:240]}')
        family = doc['family']
        _require(family in expected, f'{relative}: unknown motor family {family}')
        records = groups.setdefault(family, {}).setdefault(doc['section'], {})
        overlap = records.keys() & doc['records'].keys()
        _require(not overlap, f'{relative}: duplicate records {sorted(overlap)}')
        records.update(doc['records'])
    _require(expected == groups.keys(), f'Missing motor tables for {sorted(expected - groups.keys())}')
    for family, tables in groups.items():
        try:
            definition = definitions[family]
            _require(definition.get('manufacturer', {}).get('name'), 'Missing manufacturer name')
            _require(definition.get('sources'), 'Missing family sources')
            _validate(tables)
        except ValueError as exc:
            raise ValueError(f'{family}: {exc}') from exc
    return groups, digest.hexdigest()


def assemble(family, tables, item):
    """Resolve one explicit manufacturer item. Derive only exact gearing and linked quantities."""
    binding = tables['items'][item]
    motor = tables['motors'][binding['motor']]
    gear = _ref(tables, 'gearboxes', binding.get('gearbox'))
    option = _ref(tables, 'options', binding.get('option'))
    sensor = _ref(tables, 'encoders', option.get('encoder'))
    performance = _ref(tables, 'performance', binding.get('performance'))
    derived = {}
    reduction = Fraction(1)
    if gear:
        reduction = Fraction(prod(gear['driven']), prod(gear['drivers']))
        derived.update(exact_reduction=str(reduction), reduction=float(reduction))
    if 'body_length_max_mm' in option:
        derived['body_length_max_mm'] = option['body_length_max_mm'][gear.get('size', 'standard')]
    if 'counts_per_rev' in sensor:
        scale = reduction if sensor['measures'] == 'motor_shaft' else 1
        derived['counts_per_output_rev'] = float(sensor['counts_per_rev'] * scale)
    if 'instantaneous_limit_kgf_mm' in gear:
        derived['instantaneous_limit_Nm'] = gear['instantaneous_limit_kgf_mm'] * 0.00980665
    return dict(family=family['id'], manufacturer=family['manufacturer']['name'], item=item,
                selection=binding, motor=motor, gearbox=gear or None, option=option or None,
                encoder=sensor or None, performance=performance or None, derived=derived,
                family_facts=family.get('facts', {}), constraints=family.get('constraints', {}),
                sources=family['sources'], verification=family['verification']['status'])


def summary(product):
    """Return filterable fields with unknown ratings distinct from zero."""
    motor = product['motor']
    gear = product['gearbox'] or {}
    perf = product['performance'] or {}
    selected = product['selection']
    return dict(family=product['family'], manufacturer=product['manufacturer'], item=product['item'],
                motor=selected['motor'], technology=motor['technology'], supply=motor['supply'],
                control=motor.get('control'), flux=motor.get('flux'), motion=motor['motion'],
                construction=motor.get('construction', []), voltage=motor.get('rated_V'),
                ratio=gear.get('nominal_ratio'), feedback=selected.get('option'),
                encoder=(product['encoder'] or {}).get('technology'), no_load_rpm=perf.get('no_load_rpm'),
                peak_efficiency_pct=perf.get('peak_efficiency_pct'),
                peak_efficiency_rpm=perf.get('peak_efficiency_rpm'),
                no_load_mA=perf.get('no_load_mA'), stall_A=motor.get('extrapolated_stall_A'),
                body_mm=product['derived'].get('body_length_max_mm'),
                counts_per_output_rev=product['derived'].get('counts_per_output_rev'),
                rated_torque_Nm=motor.get('rated_torque_Nm') if not gear else None)


EXACT = ('family', 'manufacturer', 'item', 'motor', 'technology', 'control', 'flux',
         'motion', 'supply', 'construction', 'feedback', 'encoder')
BOUNDS = {'min_peak_efficiency_pct': 'peak_efficiency_pct',
          'min_peak_efficiency_rpm': 'peak_efficiency_rpm',
          'min_no_load_rpm': 'no_load_rpm', 'max_no_load_rpm': 'no_load_rpm',
          'max_stall_a': 'stall_A', 'max_body_mm': 'body_mm',
          'min_output_cpr': 'counts_per_output_rev', 'min_rated_torque_nm': 'rated_torque_Nm'}


def matches(row, args):
    """Apply conjunctive filters. Unknown values never satisfy a requested numeric limit."""
    for name in EXACT + ('voltage', 'ratio'):
        wanted = getattr(args, name)
        if wanted is not None:
            values = row[name] if name == 'construction' else [row[name]]
            if wanted not in values:
                return False
    for flag, field in BOUNDS.items():
        limit = getattr(args, flag)
        if limit is None:
            continue
        value = row[field]
        if value is None or (value < limit if flag.startswith('min') else value > limit):
            return False
    return True


def number(text):
    value = float(text)
    if not isfinite(value) or value < 0:
        raise ValueError('Expected finite nonnegative number')
    return value


def register(commands):
    """Expose noninteractive discovery, validation, browser and exact build operations."""
    motor = commands.add_parser('motor', help='Browse and resolve manufacturer motor items')
    motor.epilog = ('Run facets to discover values, browse to narrow the list, then build '
                    'with --family and --item. See docs/motors.md for units and limits.')
    actions = motor.add_subparsers(dest='action', required=True)
    actions.add_parser('validate', help='Check component references and motor tables')
    actions.add_parser('facets', help='List available criteria and their values')
    parts = actions.add_parser('parts', help='Inspect subsystem records before assembly')
    parts.add_argument('section', choices=['motors', 'gearboxes', 'encoders', 'options', 'performance'])
    parts.add_argument('--family')
    parts.add_argument('--id')
    for name in ('browse', 'build'):
        command = actions.add_parser(name, help='List matching SKUs' if name == 'browse'
                                     else 'Resolve exactly one matching SKU')
        for key in EXACT:
            command.add_argument('--' + key)
        for key in ('voltage', 'ratio', *BOUNDS):
            command.add_argument('--' + key.replace('_', '-'), type=number)
        formats = ['json', 'table'] if name == 'browse' else ['json', 'yaml']
        command.add_argument('--format', choices=formats, default='json')
        if name == 'browse':
            command.add_argument('--limit', type=int)


def render_table(rows):
    """Print a browser view with phase-specific headings. Full data is available as JSON."""
    fields = ('family', 'item', 'motor', 'voltage', 'ratio', 'feedback', 'no_load_rpm', 'stall_A', 'body_mm')
    lines = [fields] + [tuple(str(r[f]) if r[f] is not None else '-' for f in fields) for r in rows]
    widths = [max(map(len, column)) for column in zip(*lines)]
    for line in lines:
        print('  '.join(v.ljust(n) for v, n in zip(line, widths)).rstrip())


def run_motor(catalog, args):
    """Read local records in a stable order. A build never silently chooses among matches."""
    try:
        groups, digest = load_motors(catalog)
    except (OSError, ValueError) as exc:
        print(json.dumps(dict(code='MOTOR_INVALID', message=str(exc))))
        return 2
    definitions = {f.document['id']: f.document for f in catalog.files}
    if args.action == 'validate':
        print(json.dumps(dict(status='ok', digest=digest, families=len(groups),
                              items=sum(len(t['items']) for t in groups.values()))))
        return 0
    if args.action == 'parts':
        parts = [dict(family=family, id=key, record=record)
                 for family, tables in sorted(groups.items())
                 if args.family is None or family == args.family
                 for key, record in sorted(tables.get(args.section, {}).items())
                 if args.id is None or key == args.id]
        print(json.dumps(dict(digest=digest, section=args.section, count=len(parts), parts=parts),
                         sort_keys=True, indent=2))
        return 0
    results = []
    for family, tables in sorted(groups.items()):
        for item in sorted(tables['items']):
            product = assemble(definitions[family], tables, item)
            row = summary(product)
            if args.action == 'facets' or matches(row, args):
                results.append(product if args.action == 'build' else row)
    if args.action == 'facets':
        facets = {}
        for field in (*EXACT, 'voltage', 'ratio'):
            if field != 'item':
                facets[field] = sorted({v for row in results for v in
                                       (row[field] if field == 'construction' else [row[field]]) if v is not None})
        payload = dict(digest=digest, count=len(results), facets=facets)
    elif args.action == 'browse':
        if args.limit is not None and args.limit < 1:
            print(json.dumps(dict(code='INVALID_LIMIT')))
            return 2
        rows = results[:args.limit]
        if args.format == 'table':
            render_table(rows)
            print(f'{len(rows)} of {len(results)} matches')
            return 0
        payload = dict(digest=digest, count=len(results), items=rows)
    else:
        if len(results) != 1:
            print(json.dumps(dict(code='AMBIGUOUS' if results else 'NOT_FOUND', count=len(results))))
            return 4 if results else 3
        payload = dict(digest=digest, **results[0])
        if args.format == 'yaml':
            print(yaml.safe_dump(payload, allow_unicode=True, sort_keys=True), end='')
            return 0
    print(json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2))
    return 0
