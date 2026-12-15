<!-- Generated from definition.yml; SHA-256: 834e7f38e132f42bc0f0552558fd019ec38e7e21ab4ae5ed21d5e8b573084aba. Do not edit manually. -->
# NXP FRDM-IMX8MPLUS

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-imx8mplus |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-IMX8MPLUS, frdm_imx8mplus |
| Named pin records | 2 |
| Interfaces | 4 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-IMX8MPLUS hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX8MPLUS#features) |
| dram | documented | value: 4; unit: GB; dimension: storage; rating kind: nominal | [FRDM-IMX8MPLUS hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX8MPLUS#features) |
| dram_type | documented | LPDDR4 | [FRDM-IMX8MPLUS hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX8MPLUS#features) |
| emmc | documented | value: 32; unit: GB; dimension: storage; rating kind: nominal | [FRDM-IMX8MPLUS hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX8MPLUS#features) |
| primary_core_clock | documented | value: 1800; unit: MHz; dimension: frequency; rating kind: nominal | [FRDM-IMX8MPLUS hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX8MPLUS#features) |

## Processors

### target

**Model:** i.MX 8M Plus Quad

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| ethernet | ethernet | Not specified |  | [FRDM-IMX8MPLUS hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX8MPLUS#features) |
| usb | usb | Not specified |  | [FRDM-IMX8MPLUS hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX8MPLUS#features) |
| camera | mipi_csi2 | Not specified |  | [FRDM-IMX8MPLUS hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX8MPLUS#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx8mp-frdm.dts) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | MX8MP_IOMUXC_UART2_RXD |  | uart |  |  | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx8mp-frdm.dts) |
| UART_TX | Not specified | MX8MP_IOMUXC_UART2_TXD |  | uart |  |  | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx8mp-frdm.dts) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-IMX8MPLUS hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX8MPLUS#features)
- manual: [UM12340 board manual (HTML)](https://www.nxp.com/webapp/Download?colCode=UM12340&isHTMLorPDF=HTML)
- datasheet: [IMX8MPIEC processor data sheet (HTML)](https://www.nxp.com/webapp/Download?colCode=IMX8MPIEC&isHTMLorPDF=HTML)
- routing: [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx8mp-frdm.dts)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
