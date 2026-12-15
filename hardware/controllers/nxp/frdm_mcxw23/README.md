<!-- Generated from definition.yml; SHA-256: 9423d8b13f8829c234290c79de392cec0b082be95c923145e750880a05474e79. Do not edit manually. -->
# NXP FRDM-MCXW23

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-mcxw23 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-MCXW23, frdm_mcxw23 |
| Named pin records | 9 |
| Interfaces | 2 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-MCXW23 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW23#features) |
| application_flash | documented | value: 1; unit: MB; dimension: storage; rating kind: maximum | [FRDM-MCXW23 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW23#features) |
| application_ram | documented | value: 128; unit: kB; dimension: storage; rating kind: maximum | [FRDM-MCXW23 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW23#features) |
| radio | documented | Bluetooth LE | [FRDM-MCXW23 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW23#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-MCXW23 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW23#features) |
| primary_core_clock | documented | value: 32; unit: MHz; dimension: frequency; rating kind: maximum | [FRDM-MCXW23 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW23#features) |

## Processors

### target

**Model:** MCXW236BIHNAR

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-MCXW23 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW23#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw23/common/pin_mux/pin_mux.c) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| LED_B | Not specified | PIO0_19 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw23/common/pin_mux/pin_mux.c) |
| RGB_G | Not specified | PIO0_0 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw23/common/pin_mux/pin_mux.c) |
| RGB_R | Not specified | PIO0_1 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw23/common/pin_mux/pin_mux.c) |
| RGB_B | Not specified | PIO0_4 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw23/common/pin_mux/pin_mux.c) |
| SW2 | Not specified | PIO0_18 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw23/common/pin_mux/pin_mux.c) |
| SW3 | Not specified | PIO0_20 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw23/common/pin_mux/pin_mux.c) |
| SW5 | Not specified | PIO0_21 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw23/common/pin_mux/pin_mux.c) |
| UART_RX | Not specified | PIO0_2 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw23/common/pin_mux/pin_mux.c) |
| UART_TX | Not specified | PIO0_3 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw23/common/pin_mux/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-MCXW23 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW23#features)
- manual: [UM12359 board manual (HTML)](https://www.nxp.com/webapp/Download?appType=license&colCode=UM12359&isHTMLorPDF=HTML)
- datasheet: [MCXW23 processor data sheet (HTML)](https://docs.nxp.com/bundle/MCXW23/page/DITA_sourceNDF/topics/general_description.html)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw23/common/pin_mux/pin_mux.c)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
