<!-- Generated from definition.yml; SHA-256: 8e80356ed30fc03d5e92e3a585aa2a8c867f65355bac7416b159012b51d73589. Do not edit manually. -->
# NXP FRDM-MCXC444

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-mcxc444 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-MCXC444, frdm_mcxc444 |
| Named pin records | 2 |
| Interfaces | 2 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-MCXC444 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC444#features) |
| application_flash | documented | value: 256; unit: kB; dimension: storage; rating kind: maximum | [FRDM-MCXC444 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC444#features) |
| application_ram | documented | value: 32; unit: kB; dimension: storage; rating kind: maximum | [FRDM-MCXC444 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC444#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-MCXC444 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC444#features) |
| primary_core_clock | documented | value: 48; unit: MHz; dimension: frequency; rating kind: maximum | [FRDM-MCXC444 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC444#features) |

## Processors

### target

**Model:** MCXC444VLH

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-MCXC444 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC444#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc444/common/pin_mux/pin_mux.c) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | PTA1 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc444/common/pin_mux/pin_mux.c) |
| UART_TX | Not specified | PTA2 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc444/common/pin_mux/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-MCXC444 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC444#features)
- manual: [UM12120 board manual (PDF)](https://www.nxp.com/webapp/Download?colCode=UM12120)
- datasheet: [MCXC44XP64M48SF6 processor data sheet (HTML)](https://docs.nxp.com/bundle/MCXC44XP64M48SF6/page/topics/front_page_c44.html)
- part: [Processor product information](https://www.nxp.com/part/MCXC444VLH)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc444/common/pin_mux/pin_mux.c)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
