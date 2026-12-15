<!-- Generated from definition.yml; SHA-256: a448383072c7ea1191417a58e742997dd8c296dadd61cea56b3acb35b2b6725e. Do not edit manually. -->
# NXP FRDM-MCXE247

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-mcxe247 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-MCXE247, frdm_mcxe247 |
| Named pin records | 2 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-MCXE247 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE247#features) |
| application_flash | documented | value: 2; unit: MB; dimension: storage; rating kind: maximum | [FRDM-MCXE247 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE247#features) |
| application_ram | documented | value: 256; unit: kB; dimension: storage; rating kind: maximum | [FRDM-MCXE247 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE247#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-MCXE247 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE247#features) |
| primary_core_clock | documented | value: 112; unit: MHz; dimension: frequency; rating kind: maximum | [FRDM-MCXE247 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE247#features) |

## Processors

### target

**Model:** MCXE247VLQ

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-MCXE247 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE247#features) |
| ethernet | ethernet | Not specified |  | [FRDM-MCXE247 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE247#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxe247/common/pin_mux/pin_mux.c) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | PTD17 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxe247/common/pin_mux/pin_mux.c) |
| UART_TX | Not specified | PTE12 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxe247/common/pin_mux/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-MCXE247 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE247#features)
- manual: [UM12286 board manual (HTML)](https://www.nxp.com/webapp/Download?appType=license&colCode=UM12286&isHTMLorPDF=HTML)
- datasheet: [MCXEP144M112F70 processor data sheet (PDF)](https://www.nxp.com/docs/en/data-sheet/MCXEP144M112F70.pdf)
- part: [Processor product information](https://www.nxp.com/part/MCXE247VLQ)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxe247/common/pin_mux/pin_mux.c)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
