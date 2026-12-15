<!-- Generated from definition.yml; SHA-256: 3a0e221daf4007dbd5b383bd618f345fa13db62af90e45a2d93bf5f52c6f8d6d. Do not edit manually. -->
# NXP FRDM-MCXE31B

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-mcxe31b |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-MCXE31B, frdm_mcxe31b |
| Named pin records | 2 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-MCXE31B hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE31B#features) |
| application_flash | documented | value: 4; unit: MB; dimension: storage; rating kind: maximum | [FRDM-MCXE31B hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE31B#features) |
| application_ram | documented | value: 512; unit: kB; dimension: storage; rating kind: maximum | [FRDM-MCXE31B hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE31B#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-MCXE31B hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE31B#features) |
| primary_core_clock | documented | value: 160; unit: MHz; dimension: frequency; rating kind: maximum | [FRDM-MCXE31B hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE31B#features) |

## Processors

### target

**Model:** MCXE31BMPB

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-MCXE31B hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE31B#features) |
| ethernet | ethernet | Not specified |  | [FRDM-MCXE31B hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE31B#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxe31b/common/pin_mux/pin_mux.c) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | PTE3 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxe31b/common/pin_mux/pin_mux.c) |
| UART_TX | Not specified | PTE14 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxe31b/common/pin_mux/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-MCXE31B hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE31B#features)
- manual: [UM12330 board manual (HTML)](https://www.nxp.com/webapp/Download?colCode=UM12330&isHTMLorPDF=HTML)
- datasheet: [MCXEP172M160FB0 processor data sheet (HTML)](https://docs.nxp.com/bundle/MCXEP172M160FB0/page/topics/front_matter_content_MCXE31x.html)
- part: [Processor product information](https://www.nxp.com/part/MCXE31BMPB)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxe31b/common/pin_mux/pin_mux.c)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
