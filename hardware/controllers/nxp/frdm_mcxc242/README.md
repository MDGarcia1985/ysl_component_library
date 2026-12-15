<!-- Generated from definition.yml; SHA-256: e044af447649cf28039a77d72de097ee75b50df4ecd95712fe23a02611e88514. Do not edit manually. -->
# NXP FRDM-MCXC242

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-mcxc242 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-MCXC242, frdm_mcxc242 |
| Named pin records | 2 |
| Interfaces | 2 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-MCXC242 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC242#features) |
| application_flash | documented | value: 64; unit: kB; dimension: storage; rating kind: maximum | [FRDM-MCXC242 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC242#features) |
| application_ram | documented | value: 16; unit: kB; dimension: storage; rating kind: maximum | [FRDM-MCXC242 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC242#features) |
| memory_comparison | conflicting | Conflicting claims: 64 kB flash and 16 kB RAM; 256 kB flash and 32 kB RAM | [NXP FRDM platform comparison](https://www.nxp.com/design/design-center/development-boards-and-designs/frdm-ecosystem/frdm-development-platform:FRDM); [FRDM-MCXC242 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC242#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-MCXC242 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC242#features) |
| primary_core_clock | documented | value: 48; unit: MHz; dimension: frequency; rating kind: maximum | [FRDM-MCXC242 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC242#features) |

## Processors

### target

**Model:** MCXC242VLH

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-MCXC242 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC242#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc242/common/pin_mux/pin_mux.c) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | PTA1 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc242/common/pin_mux/pin_mux.c) |
| UART_TX | Not specified | PTA2 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc242/common/pin_mux/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-MCXC242 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC242#features)
- manual: [UM12119 board manual (PDF)](https://www.nxp.com/webapp/Download?colCode=UM12119)
- datasheet: [MCXC24XP64M48SF2 processor data sheet (HTML)](https://docs.nxp.com/bundle/MCXC24XP64M48SF2/page/topics/front_page_c24.html)
- part: [Processor product information](https://www.nxp.com/part/MCXC242VLH)
- portfolio: [NXP FRDM platform comparison](https://www.nxp.com/design/design-center/development-boards-and-designs/frdm-ecosystem/frdm-development-platform:FRDM)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxc242/common/pin_mux/pin_mux.c)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
