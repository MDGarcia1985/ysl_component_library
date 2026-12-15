<!-- Generated from definition.yml; SHA-256: 07bc95a7654759be7701ed1cf882de733ff52964976ef6d6d895fd70ee606819. Do not edit manually. -->
# NXP FRDM-IMX93

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-imx93 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-IMX93, frdm_imx93 |
| Named pin records | 2 |
| Interfaces | 4 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-IMX93 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX93#features) |
| dram | documented | value: 2; unit: GB; dimension: storage; rating kind: nominal | [FRDM-IMX93 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX93#features) |
| dram_type | documented | LPDDR4X / LPDDR4 | [FRDM-IMX93 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX93#features) |
| emmc | documented | value: 32; unit: GB; dimension: storage; rating kind: nominal | [FRDM-IMX93 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX93#features) |
| accelerator | documented | Arm Ethos-U65 | [FRDM-IMX93 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX93#features) |
| primary_core_clock | documented | value: 1700; unit: MHz; dimension: frequency; rating kind: nominal | [FRDM-IMX93 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX93#features) |

## Processors

### target

**Model:** i.MX 93

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| ethernet | ethernet | Not specified |  | [FRDM-IMX93 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX93#features) |
| usb | usb | Not specified |  | [FRDM-IMX93 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX93#features) |
| camera | mipi_csi2 | Not specified |  | [FRDM-IMX93 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX93#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx93-11x11-frdm.dts) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | MX93_PAD_UART1_RXD |  | uart |  |  | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx93-11x11-frdm.dts) |
| UART_TX | Not specified | MX93_PAD_UART1_TXD |  | uart |  |  | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx93-11x11-frdm.dts) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-IMX93 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX93#features)
- manual: [UM12181 board manual (HTML)](https://www.nxp.com/webapp/Download?colCode=UM12181&isHTMLorPDF=HTML)
- datasheet: [IMX93IEC processor data sheet (HTML)](https://docs.nxp.com/bundle/IMX93IEC/page/topics/front_page.html)
- routing: [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx93-11x11-frdm.dts)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
