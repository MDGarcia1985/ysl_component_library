<!-- Generated from definition.yml; SHA-256: 613b1ba5b645c8c054d8f7f838d9225c32fdd70143a6fb597ede445b186e3347. Do not edit manually. -->
# NXP FRDM-IMX91S

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-imx91s |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-IMX91S, frdm_imx91s |
| Named pin records | 2 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-IMX91S hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91S#features) |
| dram | documented | value: 512; unit: MB; dimension: storage; rating kind: nominal | [FRDM-IMX91S hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91S#features) |
| dram_type | documented | LPDDR4 | [FRDM-IMX91S hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91S#features) |
| nand | documented | value: 256; unit: MB; dimension: storage; rating kind: nominal | [FRDM-IMX91S hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91S#features) |
| storage_medium | conflicting | Conflicting claims: 256 MB NAND; 256 MB eMMC | [NXP FRDM platform comparison](https://www.nxp.com/design/design-center/development-boards-and-designs/frdm-ecosystem/frdm-development-platform:FRDM); [FRDM-IMX91S hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91S#features) |
| primary_core_clock | documented | value: 1400; unit: MHz; dimension: frequency; rating kind: nominal | [FRDM-IMX91S hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91S#features) |

## Processors

### target

**Model:** i.MX 91

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| ethernet | ethernet | Not specified |  | [FRDM-IMX91S hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91S#features) |
| usb | usb | Not specified |  | [FRDM-IMX91S hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91S#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx91-11x11-frdm-s.dts) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | MX91_PAD_UART1_RXD |  | uart |  |  | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx91-11x11-frdm-s.dts) |
| UART_TX | Not specified | MX91_PAD_UART1_TXD |  | uart |  |  | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx91-11x11-frdm-s.dts) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-IMX91S hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91S#features)
- manual: [UM12349 board manual (HTML)](https://www.nxp.com/webapp/Download?colCode=UM12349&isHTMLorPDF=HTML)
- datasheet: [IMX91IEC processor data sheet (HTML)](https://docs.nxp.com/bundle/IMX91IEC/page/topics/front_page.html)
- routing: [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx91-11x11-frdm-s.dts)
- portfolio: [NXP FRDM platform comparison](https://www.nxp.com/design/design-center/development-boards-and-designs/frdm-ecosystem/frdm-development-platform:FRDM)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
