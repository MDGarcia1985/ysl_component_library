# NXP FRDM board catalog and source checklist

This catalog covers the 27 distinct boards listed across the NXP
[FRDM development platform](https://www.nxp.com/design/design-center/development-boards-and-designs/frdm-ecosystem/frdm-development-platform:FRDM)
and [industrial board shop](https://www.nxp.com/design/design-center/development-boards-and-designs/frdm-ecosystem/frdm-development-platform/shop-frdm-development-boards:SHOP-FRDM)
on 2026-12-15. Older Freedom kits, expansion shields and SDK targets absent
from those listings are outside this inventory. Each board has its own
YAML definition, JSON mirror and generated reference. A processor entry
identifies the target on the board. Components mounted on a board stay
within that definition.

## Try the CLI

Follow the [setup instructions](../README.md#install-and-run-the-catalog-cli).
Run these commands from the checkout with the virtual environment's Python
and PYTHONPATH set to the src directory.

```sh
python -m ysl_components --catalog . list --manufacturer NXP
python -m ysl_components --catalog . show nxp/frdm-mcxn947
python -m ysl_components --catalog . pins nxp/frdm-mcxn947 --connector J3
python -m ysl_components --catalog . interface nxp/frdm-mcxa346 arduino_uart
python -m ysl_components --catalog . search --fact-status conflicting
```

## What the pin counts mean

The 417 named records include 320 physical header coordinates across
MCXA153, MCXA156, MCXA346, MCXN236, MCXN947 and MCXN947T. Remaining
records identify logical UART routes and selected onboard LEDs and switches.
A count of two means only the RX and TX routes have been mapped. The
console signals come from NXP's MCUXpresso examples or Linux device trees.
Each definition links to the exact upstream commit. These configurations
can change with software or board jumpers. A processor pad number does
not identify an expansion header contact. Missing contacts remain unknown.

## Files needed for wiring verification

1. Start with FRDM-MCXN947. Match the schematic to the PCB revision printed
   on the board. NXP lists 90818-MCXN947SH Rev C, UM12018 Rev 3.0 and
   MCXNP184M150F70 Rev 9.0. The T board has a separate schematic and chip.
2. For the other rows, retrieve the matching manual and schematic or design
   archive before checking connector orientation, power and ground pins,
   optional connectors, alternate solder links and default jumper states.
   The MCXA156 and MCXA346 manuals were readable directly. For the other
   25 boards, revisioned manual files would help. N947 and N947T share a manual.
3. For electrical limits, confirm the fitted processor marking and grade.
   Keep operating ratings separate from absolute maxima. The i.MX application
   processor links are industrial family references pending grade confirmation.
   The MCXE247 and MCXN236 processor PDFs were directly accessible. For HTML
   pages that load only the NXP viewer, a revisioned PDF is useful.

NXP lists the following document revisions. A link records the listing
and may open a newer revision or prompt for sign-in. Check the title page
before using a value. The product link leads to the design resources.
No board has been verified on a bench.

| Board | Processor or SDK package | Pins | NXP | Board manual | Processor datasheet | Schematic or design archive |
| --- | --- | ---: | --- | --- | --- | --- |
| [FRDM-IMX8MPLUS](../hardware/controllers/nxp/frdm_imx8mplus/README.md) | i.MX 8M Plus Quad | 2 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX8MPLUS) | [UM12340 Rev 3.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12340&isHTMLorPDF=HTML) | [IMX8MPIEC Rev 2.2 · HTML](https://www.nxp.com/webapp/Download?colCode=IMX8MPIEC&isHTMLorPDF=HTML) | FRDM-IMX8MPLUS-SCH-95022_B1 Rev 1.0 |
| [FRDM-IMX91](../hardware/controllers/nxp/frdm_imx91/README.md) | i.MX 91 | 2 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91) | [UM12262 Rev 3.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12262&isHTMLorPDF=HTML) | [IMX91IEC Rev 5.0 · HTML](https://docs.nxp.com/bundle/IMX91IEC/page/topics/front_page.html) | FRDM-IMX91-DESIGNFILES Rev 2.0 |
| [FRDM-IMX91S](../hardware/controllers/nxp/frdm_imx91s/README.md) | i.MX 91 | 2 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91S) | [UM12349 Rev 1.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12349&isHTMLorPDF=HTML) | [IMX91IEC Rev 5.0 · HTML](https://docs.nxp.com/bundle/IMX91IEC/page/topics/front_page.html) | SPF-95020 Rev B |
| [FRDM-IMX93](../hardware/controllers/nxp/frdm_imx93/README.md) | i.MX 93 | 2 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX93) | [UM12181 Rev 3.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12181&isHTMLorPDF=HTML) | [IMX93IEC Rev 8.0 · HTML](https://docs.nxp.com/bundle/IMX93IEC/page/topics/front_page.html) | FRDM-iMX93-DESIGNFILES Rev 2.0 |
| [FRDM-IMX95](../hardware/controllers/nxp/frdm_imx95/README.md) | i.MX 95 | 2 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX95) | [UM12472 Rev 1.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12472&isHTMLorPDF=HTML) | [IMX95IEC Rev 10.0 · HTML](https://docs.nxp.com/bundle/IMX95IEC/page/topics/front_page.html) | FRDM-IMX95-DESIGNFILES Rev 1.0 |
| [FRDM-IMX95-PRO](../hardware/controllers/nxp/frdm_imx95_pro/README.md) | i.MX 95 | 2 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX95-PRO) | [UM12527 Rev 1.1 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12527&isHTMLorPDF=HTML) | [IMX95IEC Rev 10.0 · HTML](https://docs.nxp.com/bundle/IMX95IEC/page/topics/front_page.html) | FRDM-IMX95-PRO-DESIGNFILES Rev 1.0 |
| [FRDM-IMXRT1186](../hardware/controllers/nxp/frdm_imxrt1186/README.md) | MIMXRT1186CVJ8C | 2 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMXRT1186) | [UM12450 Rev 3.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12450&isHTMLorPDF=HTML) | [IMXRT1180EC Rev 10.0 · HTML](https://docs.nxp.com/bundle/IMXRT1180EC/page/topics/front_page.html) | FRDM-IMXRT1186-DESIGN-FILES Rev 1.0 |
| [FRDM-MCXA153](../hardware/controllers/nxp/frdm_mcxa153/README.md) | MCXA153VLH | 54 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA153) | [UM12012 Rev 2.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12012&isHTMLorPDF=HTML) | [MCXAP064M096F30 Rev 5.2 · HTML](https://docs.nxp.com/bundle/MCXAP064M096F30/page/topics/front_matter.html) | SPF-90829_A1 Rev A |
| [FRDM-MCXA156](../hardware/controllers/nxp/frdm_mcxa156/README.md) | MCXA156VLL | 65 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA156) | [UM12121 Rev 1 · PDF](https://www.nxp.com/docs/en/user-manual/UM12121.pdf) | [MCXAP100M096F60 Rev 10.0 · HTML](https://docs.nxp.com/bundle/MCXAP100M096F60/page/topics/front_matter1.html) | SPF-90841 Rev A4 |
| [FRDM-MCXA174](../hardware/controllers/nxp/frdm_mcxa174/README.md) | MCXA174VLL | 7 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA174) | [UM12442 Rev 1.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12442&isHTMLorPDF=HTML) | [MCXAP100M180F41 Rev 3.0 · HTML](https://docs.nxp.com/bundle/MCXAP100M180F41/page/topics/front_page_A17.html) | SPF-95996 Rev A |
| [FRDM-MCXA266](../hardware/controllers/nxp/frdm_mcxa266/README.md) | MCXA266VLQ | 7 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA266) | [UM12439 Rev 1.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12439&isHTMLorPDF=HTML) | [MCXAP144M240F61 Rev 5.0 · HTML](https://docs.nxp.com/bundle/MCXAP144M240F61/page/topics/front_page_A27.html) | SPF-95931 Rev A |
| [FRDM-MCXA344](../hardware/controllers/nxp/frdm_mcxa344/README.md) | MCXA344VLL | 7 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA344) | [UM12441 Rev 1.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12441&isHTMLorPDF=HTML) | [MCXAP100M180F40 Rev 4.0 · HTML](https://docs.nxp.com/bundle/MCXAP100M180F40/page/topics/front_page_A20-256.html) | FRDM-MCXA344-DESIGN-FILES Rev 1.0 |
| [FRDM-MCXA346](../hardware/controllers/nxp/frdm_mcxa346/README.md) | MCXA346VLQ | 15 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA346) | [UM12348 Rev 1.1 · HTML](https://docs.nxp.com/bundle/UM12348/page/topics/board_overview.html) | [MCXAP144M240F60 Rev 6.0 · HTML](https://docs.nxp.com/bundle/MCXAP144M240F60/page/topics/front_page_A16.html) | FRDM-MCXA346-DESIGN-FILES Rev 1.0 |
| [FRDM-MCXA366](../hardware/controllers/nxp/frdm_mcxa366/README.md) | MCXA366VLQ | 7 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXA366) | [UM12438 Rev 1.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12438&isHTMLorPDF=HTML) | [MCXAP144M240F60 Rev 6.0 · HTML](https://docs.nxp.com/bundle/MCXAP144M240F60/page/topics/front_page_A16.html) | SPF-95932 Rev A |
| [FRDM-MCXC041](../hardware/controllers/nxp/frdm_mcxc041/README.md) | MCXC041VFK | 2 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC041) | [UM12116 Rev 1 · PDF](https://www.nxp.com/webapp/Download?colCode=UM12116) | [MCXC041P24M48SF0 Rev 4.0 · HTML](https://docs.nxp.com/bundle/MCXC041P24M48SF0/page/topics/front_page_c04.html) | SCH-93442 Rev A |
| [FRDM-MCXC162](../hardware/controllers/nxp/frdm_mcxc162/README.md) | MCXC162VFT | 7 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC162) | [UM12614 Rev 1.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12614&isHTMLorPDF=HTML) | [MCXCP048M072F20 Rev 2.0 · HTML](https://docs.nxp.com/bundle/MCXCP048M072F20/page/topics/front_matter.html) | FRDM-MCXC162-DESIGN-FILES Rev 1.0 |
| [FRDM-MCXC242](../hardware/controllers/nxp/frdm_mcxc242/README.md) | MCXC242VLH | 2 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC242) | [UM12119 Rev 1 · PDF](https://www.nxp.com/webapp/Download?colCode=UM12119) | [MCXC24XP64M48SF2 Rev 4.1 · HTML](https://docs.nxp.com/bundle/MCXC24XP64M48SF2/page/topics/front_page_c24.html) | SPF-93441 Rev A |
| [FRDM-MCXC444](../hardware/controllers/nxp/frdm_mcxc444/README.md) | MCXC444VLH | 2 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXC444) | [UM12120 Rev 1 · PDF](https://www.nxp.com/webapp/Download?colCode=UM12120) | [MCXC44XP64M48SF6 Rev 5.0 · HTML](https://docs.nxp.com/bundle/MCXC44XP64M48SF6/page/topics/front_page_c44.html) | SPF-93440 Rev A |
| [FRDM-MCXE247](../hardware/controllers/nxp/frdm_mcxe247/README.md) | MCXE247VLQ | 2 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE247) | [UM12286 Rev 3.0 · HTML](https://www.nxp.com/webapp/Download?appType=license&colCode=UM12286&isHTMLorPDF=HTML) | [MCXEP144M112F70 Rev 2.0 · PDF](https://www.nxp.com/docs/en/data-sheet/MCXEP144M112F70.pdf) | SPF-95115 Rev B |
| [FRDM-MCXE31B](../hardware/controllers/nxp/frdm_mcxe31b/README.md) | MCXE31BMPB | 2 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXE31B) | [UM12330 Rev 3.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12330&isHTMLorPDF=HTML) | [MCXEP172M160FB0 Rev 5.1 · HTML](https://docs.nxp.com/bundle/MCXEP172M160FB0/page/topics/front_matter_content_MCXE31x.html) | FRDM-MCXE31B-SCH Rev 1.0 |
| [FRDM-MCXN236](../hardware/controllers/nxp/frdm_mcxn236/README.md) | MCXN236VDF | 65 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN236) | [UM12041 Rev 4.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12041&isHTMLorPDF=HTML) | [MCXN23x Rev 3.0 · PDF](https://www.nxp.com/docs/en/data-sheet/MCXN23x.pdf) | SPF-90828 Rev C |
| [FRDM-MCXN947](../hardware/controllers/nxp/frdm_mcxn947/README.md) | MCXN947VDF | 69 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN947) | [UM12018 Rev 3.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12018&isHTMLorPDF=HTML) | [MCXNP184M150F70 Rev 9.0 · HTML](https://docs.nxp.com/bundle/MCXNP184M150F70/page/topics/front_matter_content_1.html) | 90818-MCXN947SH Rev C |
| [FRDM-MCXN947T](../hardware/controllers/nxp/frdm_mcxn947t/README.md) | MCXN947TVDF | 69 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXN947T) | [UM12018 Rev 3.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12018&isHTMLorPDF=HTML) | [MCXNTP184M170F70 Rev 2.0 · HTML](https://docs.nxp.com/bundle/MCXNTP184M170F70/page/topics/front_matter_content_1.html) | SPF-97120 Rev 1.0 |
| [FRDM-MCXW23](../hardware/controllers/nxp/frdm_mcxw23/README.md) | MCXW236BIHNAR | 9 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW23) | [UM12359 Rev 1.0 · HTML](https://www.nxp.com/webapp/Download?appType=license&colCode=UM12359&isHTMLorPDF=HTML) | [MCXW23 Rev 3.1 · HTML](https://docs.nxp.com/bundle/MCXW23/page/DITA_sourceNDF/topics/general_description.html) | FRDM-MCXW23-DESIGN-FILES Rev 1.0 |
| [FRDM-MCXW71](../hardware/controllers/nxp/frdm_mcxw71/README.md) | MCXW716CMFTA | 2 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW71) | [UM12063 Rev 2.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12063&isHTMLorPDF=HTML) | [MCXW71 Rev 3.0 · HTML](https://docs.nxp.com/bundle/MCXW71/page/topics/front_matter_content_k32w.html) | FRDM-MCXW71-DESIGN-FILES Rev 1 |
| [FRDM-MCXW72](../hardware/controllers/nxp/frdm_mcxw72/README.md) | MCXW727CMFTA | 8 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-MCXW72) | [UM12222 Rev 3.0 · HTML](https://www.nxp.com/webapp/Download?colCode=UM12222&isHTMLorPDF=HTML) | [MCXW72 Rev 5.0 · HTML](https://docs.nxp.com/bundle/MCXW72/page/topics/front_matter_content_k32w.html) | SPF-91744 Rev D |
| [FRDM-RW612](../hardware/controllers/nxp/frdm_rw612/README.md) | RW612ETA2I | 2 | [Product](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-RW612) | [UM12160 Rev 2.0 · HTML](https://www.nxp.com/webapp/Download?appType=license&colCode=UM12160&isHTMLorPDF=HTML) | [RW612 Rev 10.0 · HTML](https://docs.nxp.com/bundle/RW612/page/RW610-product-overview/topics/product_overview_dual_band.html) | FRDM-RW612-SCH Rev 1 |

## Differences between NXP sources

The individual product pages supply the working figures below. The YAML
keeps both claims searchable until the matching hardware documents settle
each issue.

| Board | Board page | Platform comparison |
| --- | --- | --- |
| MCXC242 | 64 kB flash and 16 kB RAM, also listed for [MCXC242VLH](https://www.nxp.com/part/MCXC242VLH) | 256 kB flash and 32 kB RAM |
| IMX91S | 256 MB NAND | 256 MB eMMC |
| IMXRT1186 | 64 Mbit HyperRAM | 256 Mbit HyperRAM |

The NXP comparison link labeled FRDM-IMXRT1186 pointed to the MCXN947
page during review. The catalog uses the dedicated RT1186 page instead.
