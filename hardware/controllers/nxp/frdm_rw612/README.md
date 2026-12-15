<!-- Generated from definition.yml; SHA-256: d43ccea146fc5fe145acbad08f94e567e8c5dad7827580575af79138ab4d7ee7. Do not edit manually. -->
# NXP FRDM-RW612

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-rw612 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-RW612, frdm_rw612 |
| Named pin records | 2 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-RW612 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-RW612#features) |
| sram | documented | value: 1.2; unit: MB; dimension: storage; rating kind: nominal | [FRDM-RW612 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-RW612#features) |
| radio | documented | Bluetooth LE and 802.15.4 with Wi-Fi | [FRDM-RW612 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-RW612#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-RW612 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-RW612#features) |
| primary_core_clock | documented | value: 260; unit: MHz; dimension: frequency; rating kind: maximum | [FRDM-RW612 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-RW612#features) |

## Processors

### target

**Model:** RW612ETA2I

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-RW612 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-RW612#features) |
| ethernet | ethernet | Not specified |  | [FRDM-RW612 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-RW612#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmrw612/common/pin_mux/pin_mux.c) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | GPIO_24 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmrw612/common/pin_mux/pin_mux.c) |
| UART_TX | Not specified | GPIO_26 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmrw612/common/pin_mux/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-RW612 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-RW612#features)
- manual: [UM12160 board manual (HTML)](https://www.nxp.com/webapp/Download?appType=license&colCode=UM12160&isHTMLorPDF=HTML)
- datasheet: [RW612 processor data sheet (HTML)](https://docs.nxp.com/bundle/RW612/page/RW610-product-overview/topics/product_overview_dual_band.html)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmrw612/common/pin_mux/pin_mux.c)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
