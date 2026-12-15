<!-- Generated from definition.yml; SHA-256: 67b8ec5e2e79f875795ff69273489799596017fb5886709e0194304b6b83fc7c. Do not edit manually. -->
# NXP FRDM-IMXRT1186

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-imxrt1186 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-IMXRT1186, frdm_imxrt1186 |
| Named pin records | 2 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-IMXRT1186 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMXRT1186#features) |
| m33_clock | documented | value: 300; unit: MHz; dimension: frequency; rating kind: maximum | [FRDM-IMXRT1186 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMXRT1186#features) |
| hyperram_capacity | conflicting | Conflicting claims: 64 Mbit; 256 Mbit | [NXP FRDM platform comparison](https://www.nxp.com/design/design-center/development-boards-and-designs/frdm-ecosystem/frdm-development-platform:FRDM); [FRDM-IMXRT1186 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMXRT1186#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-IMXRT1186 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMXRT1186#features) |
| primary_core_clock | documented | value: 800; unit: MHz; dimension: frequency; rating kind: maximum | [FRDM-IMXRT1186 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMXRT1186#features) |

## Processors

### target

**Model:** MIMXRT1186CVJ8C

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-IMXRT1186 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMXRT1186#features) |
| ethernet | ethernet | Not specified |  | [FRDM-IMXRT1186 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMXRT1186#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmimxrt1186/common/pin_mux/pin_mux.c) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | GPIO_AON_09 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmimxrt1186/common/pin_mux/pin_mux.c) |
| UART_TX | Not specified | GPIO_AON_08 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmimxrt1186/common/pin_mux/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-IMXRT1186 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMXRT1186#features)
- manual: [UM12450 board manual (HTML)](https://www.nxp.com/webapp/Download?colCode=UM12450&isHTMLorPDF=HTML)
- datasheet: [IMXRT1180EC processor data sheet (HTML)](https://docs.nxp.com/bundle/IMXRT1180EC/page/topics/front_page.html)
- part: [Processor product information](https://www.nxp.com/part/MIMXRT1186CVJ8C)
- portfolio: [NXP FRDM platform comparison](https://www.nxp.com/design/design-center/development-boards-and-designs/frdm-ecosystem/frdm-development-platform:FRDM)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmimxrt1186/common/pin_mux/pin_mux.c)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
