<!-- Generated from definition.yml; SHA-256: c3b323a17275901665eb2a93d9ecc15d7daaea90c6c1667961395fe47934225b. Do not edit manually. -->
# NXP FRDM-IMX95-PRO

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-imx95-pro |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-IMX95-PRO, frdm_imx95_pro |
| Named pin records | 2 |
| Interfaces | 4 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-IMX95-PRO hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX95-PRO#features) |
| dram | documented | value: 16; unit: GB; dimension: storage; rating kind: nominal | [FRDM-IMX95-PRO hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX95-PRO#features) |
| dram_type | documented | LPDDR5 | [FRDM-IMX95-PRO hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX95-PRO#features) |
| emmc | documented | value: 32; unit: GB; dimension: storage; rating kind: nominal | [FRDM-IMX95-PRO hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX95-PRO#features) |
| accelerator | documented | eIQ Neutron | [FRDM-IMX95-PRO hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX95-PRO#features) |

## Processors

### target

**Model:** i.MX 95

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| ethernet | ethernet | Not specified |  | [FRDM-IMX95-PRO hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX95-PRO#features) |
| usb | usb | Not specified |  | [FRDM-IMX95-PRO hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX95-PRO#features) |
| camera | mipi_csi2 | Not specified |  | [FRDM-IMX95-PRO hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX95-PRO#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx95-19x19-frdm-pro.dts) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | IMX95_PAD_UART1_RXD |  | uart |  |  | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx95-19x19-frdm-pro.dts) |
| UART_TX | Not specified | IMX95_PAD_UART1_TXD |  | uart |  |  | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx95-19x19-frdm-pro.dts) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-IMX95-PRO hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX95-PRO#features)
- manual: [UM12527 board manual (HTML)](https://www.nxp.com/webapp/Download?colCode=UM12527&isHTMLorPDF=HTML)
- datasheet: [IMX95IEC processor data sheet (HTML)](https://docs.nxp.com/bundle/IMX95IEC/page/topics/front_page.html)
- routing: [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx95-19x19-frdm-pro.dts)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
