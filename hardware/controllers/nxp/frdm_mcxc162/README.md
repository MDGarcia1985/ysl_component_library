<!-- Generated from definition.yml; SHA-256: fc031bbae22292cd6b3218ab96666b118eef32bde859f548aea2dd57acec8581. Do not edit manually. -->
# NXP FRDM-MCXC162

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-mcxc162 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-MCXC162, frdm_mcxc162 |
| Named pin records | 7 |
| Interfaces | 2 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-MCXC162 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC162#features) |
| application_flash | documented | value: 64; unit: kB; dimension: storage; rating kind: maximum | [FRDM-MCXC162 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC162#features) |
| application_ram | documented | value: 12; unit: kB; dimension: storage; rating kind: maximum | [FRDM-MCXC162 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC162#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-MCXC162 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC162#features) |

## Processors

### target

**Model:** MCXC162VFT

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-MCXC162 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC162#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc162/common/pin_mux/pin_mux.c) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| LED_RED | Not specified | P2_3 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc162/common/pin_mux/pin_mux.c) |
| LED_GREEN | Not specified | P2_7 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc162/common/pin_mux/pin_mux.c) |
| LED_BLUE | Not specified | P1_10 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc162/common/pin_mux/pin_mux.c) |
| SW2 | Not specified | P3_14 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc162/common/pin_mux/pin_mux.c) |
| SW3 | Not specified | P3_29 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc162/common/pin_mux/pin_mux.c) |
| UART_RX | Not specified | P0_2 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc162/common/pin_mux/pin_mux.c) |
| UART_TX | Not specified | P0_3 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc162/common/pin_mux/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-MCXC162 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC162#features)
- manual: [UM12614 board manual (HTML)](https://www.nxp.com/webapp/Download?colCode=UM12614&isHTMLorPDF=HTML)
- datasheet: [MCXCP048M072F20 processor data sheet (HTML)](https://docs.nxp.com/bundle/MCXCP048M072F20/page/topics/front_matter.html)
- part: [Processor product information](https://www.nxp.com/part/MCXC162VFT)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc162/common/pin_mux/pin_mux.c)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
