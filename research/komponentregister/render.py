#!/usr/bin/env python3
"""Render the component register from its canonical CSV files (stdlib only)."""
import argparse
import csv
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SECTIONS = {
    'core': 'Core and bench hardware',
    'bom': 'Puck rev A BOM',
    'decoders': 'Alternative video decoders',
    'video_out': 'FPGA, memory and video output',
    'measurement': 'RF and measurement',
    'power_control': 'Power, control and single-board computers',
    'vtx': 'Video transmitter candidates',
    'vtx_external': 'Other parts in OpenVTX research',
    'osd': 'Transmitter-side OSD hardware',
    'reference_hardware': 'Comparison products and reference hardware',
    'projects': 'Projects and tools',
    'interfaces': 'Interfaces and signals',
}
STATUS = {
    'core_target': 'Core target', 'bom': 'BOM rev A', 'bom_dnp': 'BOM DNP',
    'in_use': 'In development', 'planned': 'Planned',
    'research': 'Research', 'reference': 'Reference', 'not_selected': 'Unselected',
}
OWNERSHIP = {'owned': 'On hand', 'ordered': 'Ordered',
             'not_reported': 'Unreported', 'not_applicable': 'Not applicable'}
LIFECYCLE = {
    'unknown': 'Unchecked', 'not_applicable': 'Not applicable',
    'active': 'Active', 'active_reported': 'Reported active',
    'production': 'Production', 'recommended_for_new_designs': 'Recommended for New Designs',
    'discontinued': 'Discontinued', 'nrnd_reported': 'Reported NRND',
}


def read_csv(name):
    with (ROOT / name).open(newline='', encoding='utf-8') as stream:
        reader = csv.DictReader(stream)
        records = list(reader)
    if not records or any(None in row or any(v is None for v in row.values()) for row in records):
        raise ValueError(f'Empty or malformed CSV: {name}')
    return records


def cell(value):
    return str(value).replace('|', '\\|').replace('\n', ' ')


def render():
    parts = read_csv('components.csv')
    sources = read_csv('sources.csv')
    source_by_id = {s['id']: s for s in sources}
    ids = [p['id'] for p in parts]
    if len(ids) != len(set(ids)) or len(source_by_id) != len(sources):
        raise ValueError('Duplicate record or source ID')
    if len({p['name'].casefold() for p in parts}) != len(parts):
        raise ValueError('Duplicate canonical name; keep aliases on the existing record')
    bom_refs = []
    for part in parts:
        if not re.fullmatch(r'[CBPI][0-9]{3}', part['id']):
            raise ValueError(f'Invalid register ID: {part["id"]}')
        if part['section'] not in SECTIONS or part['status'] not in STATUS:
            raise ValueError(f'Unknown section or status: {part["id"]}')
        if part['ownership'] not in OWNERSHIP or part['lifecycle'] not in LIFECYCLE:
            raise ValueError(f'Unknown ownership or lifecycle: {part["id"]}')
        if not part['name'] or not part['class'] or not part['kind'] or not part['source_ids']:
            raise ValueError(f'Missing identity or classification: {part["id"]}')
        for sid in part['source_ids'].split(';'):
            if sid not in source_by_id:
                raise ValueError(f'Missing source {sid}: {part["id"]}')
        if part['section'] == 'bom':
            refs = part['refs'].split()
            if len(refs) != int(part['design_qty']):
                raise ValueError(f'BOM count mismatch: {part["id"]}')
            bom_refs.extend(refs)
    if len(bom_refs) != len(set(bom_refs)):
        raise ValueError('A BOM placement is mapped more than once')
    counts = Counter(p['section'] for p in parts)
    header = f'''# Component and research register

This snapshot records {len(parts)} parts, projects and interfaces as of October 8, 2026. All {len(bom_refs)} placements in the Puck rev A bill of materials are accounted for, including test points, mounting holes and do-not-populate items.

The receiver design runs from RX5808/RTC6715 through TVP5150AM1 to the GW2AR-18 FPGA and DVI/HDMI. The rev A BOM covers the decoder board. The FPGA, receivers and OLED are external. “Core target” describes the gateware design, “BOM rev A” identifies schematic placements, and “in development” identifies tools or interfaces in use. Physical test results are recorded in the [bench notes](../../docs/BENCH.md).

### Inventory on October 8

The owner had an unopened Eachine Moneagle and an analog camera/VTX package labelled `S2-OSD`. Its leaflet says `5.8G 40CH AIO FPV CAMERA`. The board revision, chip markings, leaflet specifications and pinout still needed checking. The Tang Nano 20K was due October 9. Unreported ownership is recorded separately. `design_qty` counts schematic placements.

### Updating the register

Edit [components.csv](components.csv) and [sources.csv](sources.csv), then run `python3 research/komponentregister/render.py` from the hub. Use `--check` to validate the CSVs against this view. Check names, part numbers and aliases before assigning a new ID. Reuse the existing ID for new evidence. IDs beginning C identify hardware, B generic BOM groups, P projects and tools, and I interfaces. Aliases can denote related parts with different pinouts or footprints.

Keep the original source date, revision and hash. Cite inventory changes to the owner, BOM changes to an export, and hardware results to a measurement. Map each reference designator once, verify quantities and footprints, and recheck lifecycle before ordering. Lifecycle checks do not establish availability.

OpenOSD-X and OpenPixelOSD draw graphics onto analog video before reception. Testing them in Core means checking those pixels through decoding, mixing and scaling. Rendering MSP DisplayPort commands in Core would need a separate data path (SRC23–24). Parts listed for a future analog transmitter are research candidates outside the decoder BOM.

## Index

| Group | Records |
|---|---:|
'''
    lines = [header.rstrip()]
    for section, title in SECTIONS.items():
        lines.append(f'| {title} | {counts[section]} |')
    for section, title in SECTIONS.items():
        lines += ['', f'## {title}', '', '| ID | Name and variants | Class / type | Status | Role and sources |', '|---|---|---|---|---|']
        for part in (p for p in parts if p['section'] == section):
            name = part['name'] + (f' ({part["aliases"]})' if part['aliases'] else '')
            status = STATUS[part['status']]
            if part['ownership'] in ('owned', 'ordered'):
                status += '; ' + OWNERSHIP[part['ownership']]
            if part['lifecycle'] not in ('unknown', 'not_applicable'):
                status += '; ' + LIFECYCLE[part['lifecycle']] + ' ' + part['lifecycle_checked_on']
            notes = part['notes']
            if part['refs']:
                notes = f'Qty {part["design_qty"]} ({part["refs"]}). ' + notes
            links = []
            for sid in part['source_ids'].split(';'):
                source = source_by_id[sid]
                links.append(f'[{sid}]' if source['url'] else sid)
            if part['primary_url']:
                links.append(f'[Manufacturer/source]({part["primary_url"]})')
            lines.append('| ' + ' | '.join(cell(v) for v in [part['id'], name, f'{part["class"]} / {part["kind"]}', status, notes + ' ' + ', '.join(links)]) + ' |')
    lines += ['', '## Sources', '', '| ID | Source | Revision and date | Accessed |', '|---|---|---|---|']
    for source in sources:
        title = f'[{source["title"]}]({source["url"]})' if source['url'] else source['title']
        version = source['revision'][:12] or 'Unpinned'
        if source['source_date']:
            version += '; ' + source['source_date']
        if source['notes']:
            title += '. ' + source['notes']
        lines.append('| ' + ' | '.join(cell(v) for v in [source['id'], title, version, source['read_on']]) + ' |')
    lines.append('')
    lines.extend(f'[{s["id"]}]: {s["url"]}' for s in sources if s['url'])
    return '\n'.join(lines) + '\n', len(parts), len(bom_refs)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check without writing')
    args = parser.parse_args()
    markdown, count, placements = render()
    target = ROOT / 'README.md'
    if args.check:
        if not target.exists() or target.read_text(encoding='utf-8') != markdown:
            parser.exit(1, 'README.md differs from the canonical CSV files; run render.py\n')
    else:
        target.write_text(markdown, encoding='utf-8')
    print(f'{count} records; {placements} distinct BOM placements; view matches CSV')
