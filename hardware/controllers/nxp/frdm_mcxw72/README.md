<!-- Generated from definition.yml; SHA-256: b8f0df854b84c7967d6c94f06b0dc90d69663d0b821ae8dc1a955feba404a806. Do not edit manually. -->
# NXP FRDM-MCXW72

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-mcxw72 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-MCXW72, frdm_mcxw72 |
| Named pin records | 8 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-MCXW72 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW72#features) |
| application_flash | documented | value: 2; unit: MB; dimension: storage; rating kind: maximum | [FRDM-MCXW72 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW72#features) |
| radio | documented | Bluetooth LE and 802.15.4 | [FRDM-MCXW72 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW72#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-MCXW72 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW72#features) |
| primary_core_clock | documented | value: 96; unit: MHz; dimension: frequency; rating kind: maximum | [FRDM-MCXW72 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW72#features) |

## Processors

### target

**Model:** MCXW727CMFTA

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-MCXW72 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW72#features) |
| can_fd | can_controller | Not specified |  | [FRDM-MCXW72 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW72#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw72/common/pin_mux/pin_mux.c) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| LED_GREEN | Not specified | PTA19 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw72/common/pin_mux/pin_mux.c) |
| LED_BLUE | Not specified | PTA20 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw72/common/pin_mux/pin_mux.c) |
| LED_RED | Not specified | PTA21 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw72/common/pin_mux/pin_mux.c) |
| SW2 | Not specified | PTC6 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw72/common/pin_mux/pin_mux.c) |
| SW3 | Not specified | PTA4 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw72/common/pin_mux/pin_mux.c) |
| SW4 | Not specified | PTD1 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw72/common/pin_mux/pin_mux.c) |
| UART_RX | Not specified | PTC2 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw72/common/pin_mux/pin_mux.c) |
| UART_TX | Not specified | PTC3 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw72/common/pin_mux/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-MCXW72 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW72#features)
- manual: [UM12222 board manual (HTML)](https://www.nxp.com/webapp/Download?colCode=UM12222&isHTMLorPDF=HTML)
- datasheet: [MCXW72 processor data sheet (HTML)](https://docs.nxp.com/bundle/MCXW72/page/topics/front_matter_content_k32w.html)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxw72/common/pin_mux/pin_mux.c)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
