<!-- Generated from definition.yml; SHA-256: d87a9a3f36ea66ec5b2aee2eb58e08bc6f0c46dd079553029868ef126428d29a. Do not edit manually. -->
# NXP FRDM-MCXN947T

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-mcxn947t |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-MCXN947T, frdm_mcxn947t |
| Named pin records | 69 |
| Interfaces | 4 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-MCXN947T hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN947T#features) |
| application_flash | documented | value: 2; unit: MB; dimension: storage; rating kind: maximum | [FRDM-MCXN947T hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN947T#features) |
| accelerators | documented | NPU, PowerQuad, SmartDMA | [FRDM-MCXN947T hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN947T#features) |
| expansion | documented | Arduino-compatible expansion | [FRDM-MCXN947T hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN947T#features) |
| primary_core_clock | documented | value: 150; unit: MHz; dimension: frequency; rating kind: maximum | [FRDM-MCXN947T hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN947T#features) |

## Processors

### target

**Model:** MCXN947TVDF

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| debug | debug | Not specified |  | [FRDM-MCXN947T hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN947T#features) |
| ethernet | ethernet | Not specified |  | [FRDM-MCXN947T hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN947T#features) |
| can_fd | can_controller | Not specified |  | [FRDM-MCXN947T hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN947T#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| J6 | micro_bus | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J5 | micro_bus | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J3 | frdm_arduino | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2 | frdm_arduino | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1 | frdm_arduino | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J4 | frdm_arduino | Not specified | Not specified | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |

## Pin tables

### J1

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J1_1 | 1 | PIO3_16 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_2 | 2 | PIO4_3 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_3 | 3 | PIO4_13 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_4 | 4 | PIO4_2 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_5 | 5 | PIO3_20 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_6 | 6 | PIO0_29 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_7 | 7 | PIO1_21 |  |  |  | J1_12 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_8 | 8 | PIO1_23 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_9 | 9 | PIO3_18 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_10 | 10 | PIO0_30 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_11 | 11 | PIO3_17 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_12 | 12 | PIO1_21 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_13 | 13 | PIO3_19 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_14 | 14 | PIO1_2 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_15 | 15 | PIO3_21 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J1_16 | 16 | PIO0_31 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |

### J2

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J2_1 | 1 | ADC1_B0 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_2 | 2 | PIO0_28 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_3 | 3 | PIO5_2 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_4 | 4 | PIO0_10 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_5 | 5 | PIO5_3 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_6 | 6 | PIO0_27 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_7 | 7 | PIO5_4 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_8 | 8 | PIO0_24 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_9 | 9 | PIO0_3 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_10 | 10 | PIO0_26 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_11 | 11 | PIO0_18 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_12 | 12 | PIO0_25 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_13 | 13 | PIO0_19 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_15 | 15 | PIO1_1 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_17 | 17 | PIO1_0 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_18 | 18 | PIO4_0 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J2_20 | 20 | PIO4_1 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |

### J3

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J3_1 | 1 | PIO2_0 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J3_2 | 2 | DAC2_OUT |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J3_3 | 3 | PIO1_22 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J3_5 | 5 | PIO2_3 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J3_6 | 6 | RESET_B |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J3_7 | 7 | PIO2_2 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J3_9 | 9 | PIO2_5 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J3_11 | 11 | PIO2_4 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J3_13 | 13 | PIO2_7 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J3_15 | 15 | PIO2_6 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |

### J4

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J4_1 | 1 | PIO4_12 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J4_2 | 2 | ADC0_A0 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J4_3 | 3 | OPAMP0_INN |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J4_4 | 4 | ADC0_B0 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J4_5 | 5 | PIO4_16 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J4_6 | 6 | PIO0_14 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J4_7 | 7 | OPAMP1_INN |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J4_8 | 8 | PIO0_22 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J4_9 | 9 | PIO4_20 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J4_10 | 10 | PIO0_15 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J4_11 | 11 | OPAMP2_INN |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J4_12 | 12 | PIO0_23 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |

### J5

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J5_1 | 1 | PIO3_19 |  |  |  | J1_13 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J5_2 | 2 | PIO5_7 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J5_3 | 3 | PIO1_16 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J5_4 | 4 | PIO1_17 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J5_5 | 5 | PIO1_1 |  |  |  | J2_15 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J5_6 | 6 | PIO1_0 |  |  |  | J2_17 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |

### J6

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J6_1 | 1 | ADC1_A0 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J6_2 | 2 | PIO1_3 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J6_3 | 3 | PIO3_23 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J6_4 | 4 | PIO3_21 |  |  |  | J1_15 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J6_5 | 5 | PIO3_22 |  |  |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| J6_6 | 6 | PIO3_20 |  |  |  | J1_5 | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | PIO1_8 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |
| UART_TX | Not specified | PIO1_9 |  | uart |  |  | [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-MCXN947T hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN947T#features)
- manual: [UM12018 board manual (HTML)](https://www.nxp.com/webapp/Download?colCode=UM12018&isHTMLorPDF=HTML)
- datasheet: [MCXNTP184M170F70 processor data sheet (HTML)](https://docs.nxp.com/bundle/MCXNTP184M170F70/page/topics/front_matter_content_1.html)
- routing: [NXP MCUXpresso SDK board pin configuration](https://github.com/nxp-mcuxpresso/mcuxsdk-examples/blob/cc8974f843f496ac0ec959c55164766fd0d489bd/_boards/frdmmcxn947t/common/pin_mux/cm33_core0/pin_mux.c)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
