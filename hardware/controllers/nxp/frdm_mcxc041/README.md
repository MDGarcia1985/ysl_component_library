<!-- Generated from definition.yml; SHA-256: b65ee2348313fea2a28a719137c0c958a28c84f0b11e4dcd4e3645eacefeb2c8. Do not edit manually. -->
# NXP FRDM-MCXC041

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-mcxc041 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-MCXC041, frdm_mcxc041 |
| Named pin records | 2 |
| Interfaces | 2 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-MCXC041 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC041#features) |
| application_flash | documented | value: 32; unit: kB; dimension: storage; rating kind: maximum | [FRDM-MCXC041 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC041#features) |
| application_ram | documented | value: 2; unit: kB; dimension: storage; rating kind: maximum | [FRDM-MCXC041 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC041#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-MCXC041 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC041#features) |
| primary_core_clock | documented | value: 48; unit: MHz; dimension: frequency; rating kind: maximum | [FRDM-MCXC041 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC041#features) |

## Processors

### target

**Model:** MCXC041VFK

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-MCXC041 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC041#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc041/common/pin_mux/pin_mux.c) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | PTB2 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc041/common/pin_mux/pin_mux.c) |
| UART_TX | Not specified | PTB1 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc041/common/pin_mux/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-MCXC041 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC041#features)
- manual: [UM12116 board manual (PDF)](https://www.nxp.com/webapp/Download?colCode=UM12116)
- datasheet: [MCXC041P24M48SF0 processor data sheet (HTML)](https://docs.nxp.com/bundle/MCXC041P24M48SF0/page/topics/front_page_c04.html)
- part: [Processor product information](https://www.nxp.com/part/MCXC041VFK)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc041/common/pin_mux/pin_mux.c)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
