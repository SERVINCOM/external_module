# Localización española provisional para Odoo 20 Community

Preparación de SERVINCOM SOLUCIONES, S.L., revisada el 30 de noviembre de 2026.

**Estado: 54 de 56 módulos comprobados e instalados en tres demos existentes;
dos módulos aplazados hasta su validación por OCA.**
No equivale a una aprobación de OCA ni a una validación de declaraciones fiscales.

## Alcance y procedencia

38 módulos fiscales, contables y de localización y 18 dependencias OCA se
encuentran directamente en la raíz de addons. Se excluyen los conectores de
transportistas. Se conservan nombres, autores, copyright, licencias, iconos,
README y pruebas de los autores originales.

`upstream_modules.json` fija el repositorio, PR, commit y licencia de cada copia.
El SHA-256 del árbol de origen se calcula sobre el JSON ordenado de la relación
ruta relativa → SHA-256 de cada fichero, sin incluir las adiciones locales.

Se añadieron traducciones `i18n/es.po` a `l10n_es_atc_mod425` y
`l10n_es_atc_sii_oca`, y la etiqueta «Código» en `base_location`.
Se registran además ajustes locales de pruebas en `account_invoice_refund_link`
y `l10n_es_deca_oca`, y del emisor del XML de referencia de `l10n_es_facturae`:
idioma explícito de las muestras y selección anónima de la
base para pruebas HTTP en servidores con varias bases.

`l10n_es_atc_mod415` corrige el asunto traducido del correo, que conservaba
variables `${...}` antiguas y la compañía del usuario. La versión `20.0.1.0.1`
usa las variables actuales y la compañía de la declaración; su migración solo
repara el texto español defectuoso exacto y conserva los asuntos personalizados.
Las pruebas comprueban también que el año se sustituye sin dejar variables.

`account_invoice_refund_link` adopta la propuesta integrada OCA 2559, sucesora
de la 2528 cerrada, con su migración y traducciones upstream.

La prueba de cambio de compañía de un contacto en `l10n_es_aeat_sii_oca`
prepara ese cambio administrativo con `sudo` cuando está instalado almacén.
Las comprobaciones del SII conservan el usuario contable de prueba; no se
amplían los permisos del módulo ni de los usuarios reales.

`base_location` procede de la variante Tecnativa
`20.0-mig-base_location-city_code`, commit
`9f46850e513d9de239f435f63821326c6c881701`, requerida expresamente por los
`test-requirements.txt` de los modelos 420 y 425. Añade `res.city.code` sobre
la propuesta OCA 2478 y corrige un icono para Odoo 20. La propuesta base sin
esa ampliación instala, pero falla al preparar las pruebas de los modelos ATC.

MIS Builder se mantiene en su checkout OCA existente. La versión requerida está
fijada en `localization_20_external_dependencies.json`. No se incluye otra copia
que pueda ocultar o duplicar la que ya exista en `addons_path`.

## Requisitos previos

- Un entorno Odoo **20 Community**, sin proveedores duplicados de ningún addon.
- Completar las dependencias Python de `../requirements-localization.txt` sin
  sustituir las versiones base de las dependencias de Odoo. Resolver primero con
  `pip install --dry-run` y comprobar después con `pip check`.
- Java 8 y las fuentes requeridas por los programas ATC para generar los modelos
  417, 420 y 425. Sus manifests documentan OpenJDK 8, `ttf-mscorefonts-installer`
  y `fontconfig`. No aceptar automáticamente licencias de fuentes.
- Activar la migración 20.0 fijada de MIS Builder antes de instalar
  `l10n_es_mis_report`; una copia con versión 19.0 y `installable=False` no sirve.
- Verificar que `account_asset` no esté instalado: el addon OCA
  `account_asset_management` declara incompatibilidad con él.
- Confirmar la recuperación y revisar los cambios antes de actuar sobre una
  base real. No crear, clonar ni restaurar bases para estas pruebas.

## Instalación y comprobación

Cada módulo y sus dependencias se prueban primero en una base de demo existente
autorizada. Un fallo bloquea el despliegue del módulo afectado y de sus
dependientes. Los módulos independientes que ya han pasado pueden continuar a
las otras bases autorizadas, tras comprobar su árbol de dependencias. El orden
topológico está en `localization_20_install_order.txt`.

La instalación operativa debe pasar por el controlador autorizado del proyecto
de administración de servidores. No instalar paquetes del sistema, alterar
sudoers ni sustituir ese controlador desde los addons.

Ejemplo genérico para un entorno de pruebas autorizado, con los requisitos ya
resueltos:

```sh
./odoo-bin -c <config> -d <database> -i l10n_es_atc_mod420,l10n_es_atc_mod425 --test-enable --test-tags /l10n_es_atc_mod420,/l10n_es_atc_mod425 --stop-after-init
```

Para módulos ya instalados, emplear `-u` en lugar de `-i`. La instalación de los
modelos arrastra sus dependencias, pero la selección de pruebas del ejemplo solo
cubre los dos módulos indicados: cada dependencia requiere su propia validación.

Mantener el SII desactivado por compañía y no configurar certificados ni activar
envíos. La incorporación del conector no autoriza presentar declaraciones ni
transmitir facturas a AEAT/ATC.

Comprobaciones pendientes y módulos aplazados:

1. Por decisión del usuario del 30 de noviembre de 2026, aplazar
   `l10n_es_vat_prorate` y `l10n_es_aeat_mod303_vat_prorate` hasta su validación
   por OCA. Antes de retomarlos, revisar su compatibilidad con deducibilidad
   parcial y repetir sus pruebas. No instalar ni actualizar automáticamente.
2. Revisar menús y permisos AEAT/ATC desde Odoo.
3. Abrir, calcular y comprobar 420 y 425 con datos de prueba existentes;
   contrastar cuotas, rectificativas y compensaciones.
4. Generar borrador PDF y fichero de presentación sin enviarlo. Las pruebas
   upstream simulan la descarga y ejecución Java y no prueban el programa real.
5. Comprobar multicompañía y acceso de un usuario sin permisos fiscales.
6. Comprobar que el SII sigue desactivado y no se han enviado facturas.
7. Si se retoma la instalación de los dos módulos aplazados, hacerlo mediante
   una nueva intervención autorizada, después de superar sus pruebas.

## Validación realizada

- 56 manifests 20.0 con datos referenciados presentes e iconos originales.
- 608 ficheros Python analizados sin ejecutarlos ni generar bytecode.
- 248 documentos XML bien formados.
- 56 catálogos `es.po` comprobados con `msgfmt --check --check-format`.
- Comparación SHA-256 con las fuentes fijadas, salvo las traducciones locales
  indicadas y registradas en `upstream_modules.json`.

Se conservan seis avisos no bloqueantes de cabeceras PO originales upstream
(campos Language/Language-Team), sin modificar sus traducciones.

En una demo existente han terminado correctamente las operaciones de 54 de los
56 módulos del inventario, con 706 pruebas Odoo correctas. Dos de esos módulos
(`l10n_es_partner_mercantil` y `account_statement_import_base`) no incluyen
pruebas propias: se ha comprobado su instalación, no una batería inexistente.
Los resultados por módulo están registrados en `upstream_modules.json`.

Quedan aplazados `l10n_es_vat_prorate`, instalado únicamente en la primera demo
durante las pruebas, y `l10n_es_aeat_mod303_vat_prorate`, no instalado en ninguna
de las tres. No se ha activado ni configurado la prorrata para uso operativo.
El registro de prorrata muestra 3 fallos de aserción y 0 errores de 42 pruebas.
En esos tres casos se espera la cuenta de parte privada del diario, pero se
obtiene la cuenta de gasto de la línea: coincide con el cambio que realiza
`l10n_es_account_partial_deductibility`, también instalado. Esta diferencia
requiere revisar la combinación de ambos módulos y sus expectativas de prueba;
no se presenta como una validación funcional de prorrata.

Los otros 54 módulos se han instalado en
las tres bases existentes. En cada una de las otras dos se han ejecutado 27
operaciones de instalación con 297 pruebas correctas; sus dependencias ya se
habían probado individualmente en la primera. La consulta final del inventario
confirma los 54 módulos instalados y sus versiones en las tres bases. No se han
creado ni clonado bases, configurado certificados ni activado envíos electrónicos.

No se ha validado ningún formulario en navegador ni la generación real de los
PDF de ATC. Los 420 y 425 han pasado respectivamente 16 y 6 pruebas Odoo en la
demo, y se han repetido correctamente con las nuevas extensiones instaladas;
esas pruebas simulan la ejecución del programa Java. La instalación de
una propuesta no equivale a su aprobación por OCA.

## Actualizaciones futuras

Las copias están fijadas a commits; no se siguen automáticamente las ramas de
los autores. Antes de actualizar repositorios OCA, revisar si incorporan alguno
de estos módulos. No dejar dos proveedores activos con el mismo nombre técnico.
Cuando se adopte el módulo oficial, comparar cambios locales, retirar la copia
provisional y actualizar el registro de procedencia de forma coordinada.

## Inventario

| Addon | Propuesta OCA | Estado de origen |
| --- | --- | --- |
| `account_asset_management` | [2408](https://github.com/OCA/account-financial-tools/pull/2408) | Provisional |
| `account_banking_mandate` | [1644](https://github.com/OCA/bank-payment/pull/1644) | Provisional |
| `account_banking_pain_base` | [1638](https://github.com/OCA/bank-payment/pull/1638) | Provisional |
| `account_banking_sepa_direct_debit` | [1657](https://github.com/OCA/bank-payment/pull/1657) | Provisional |
| `account_invoice_refund_link` | [2559](https://github.com/OCA/account-invoicing/pull/2559) | Integrado |
| `account_payment_mode` | [1635](https://github.com/OCA/bank-payment/pull/1635) | Provisional |
| `account_payment_order` | [1636](https://github.com/OCA/bank-payment/pull/1636) | Provisional |
| `account_statement_base` | [1048](https://github.com/OCA/account-reconcile/pull/1048) | Provisional |
| `account_statement_import_base` | [1030](https://github.com/OCA/bank-statement-import/pull/1030) | Provisional |
| `account_statement_import_file` | [1031](https://github.com/OCA/bank-statement-import/pull/1031) | Provisional |
| `account_tax_balance` | [1586](https://github.com/OCA/account-financial-reporting/pull/1586) | Integrado |
| `base_iso3166` | [309](https://github.com/OCA/community-data-files/pull/309) | Provisional |
| `base_location` | [2478](https://github.com/OCA/partner-contact/pull/2478) | Provisional |
| `base_location_geonames_import` | [2479](https://github.com/OCA/partner-contact/pull/2479) | Provisional |
| `l10n_es_account_asset` | [5432](https://github.com/OCA/l10n-spain/pull/5432) | Provisional |
| `l10n_es_account_banking_sepa_fsdd` | [5385](https://github.com/OCA/l10n-spain/pull/5385) | Provisional |
| `l10n_es_account_partial_deductibility` | [5411](https://github.com/OCA/l10n-spain/pull/5411) | Provisional |
| `l10n_es_account_statement_import_n43` | [5412](https://github.com/OCA/l10n-spain/pull/5412) | Provisional |
| `l10n_es_aeat` | [5344](https://github.com/OCA/l10n-spain/pull/5344) | Provisional |
| `l10n_es_aeat_mod111` | [5371](https://github.com/OCA/l10n-spain/pull/5371) | Provisional |
| `l10n_es_aeat_mod115` | [5378](https://github.com/OCA/l10n-spain/pull/5378) | Provisional |
| `l10n_es_aeat_mod123` | [5386](https://github.com/OCA/l10n-spain/pull/5386) | Provisional |
| `l10n_es_aeat_mod130` | [5444](https://github.com/OCA/l10n-spain/pull/5444) | Provisional |
| `l10n_es_aeat_mod190` | [5387](https://github.com/OCA/l10n-spain/pull/5387) | Provisional |
| `l10n_es_aeat_mod216` | [5388](https://github.com/OCA/l10n-spain/pull/5388) | Provisional |
| `l10n_es_aeat_mod296` | [5389](https://github.com/OCA/l10n-spain/pull/5389) | Provisional |
| `l10n_es_aeat_mod303` | [5390](https://github.com/OCA/l10n-spain/pull/5390) | Provisional |
| `l10n_es_aeat_mod303_vat_prorate` | [5391](https://github.com/OCA/l10n-spain/pull/5391) | Provisional |
| `l10n_es_aeat_mod347` | [5430](https://github.com/OCA/l10n-spain/pull/5430) | Provisional |
| `l10n_es_aeat_mod349` | [5392](https://github.com/OCA/l10n-spain/pull/5392) | Provisional |
| `l10n_es_aeat_mod390` | [5394](https://github.com/OCA/l10n-spain/pull/5394) | Provisional |
| `l10n_es_aeat_mod592` | [5436](https://github.com/OCA/l10n-spain/pull/5436) | Provisional |
| `l10n_es_aeat_partner_check` | [5446](https://github.com/OCA/l10n-spain/pull/5446) | Provisional |
| `l10n_es_aeat_sii_invoice_summary` | [5399](https://github.com/OCA/l10n-spain/pull/5399) | Provisional |
| `l10n_es_aeat_sii_match` | [5429](https://github.com/OCA/l10n-spain/pull/5429) | Provisional |
| `l10n_es_aeat_sii_oca` | [5381](https://github.com/OCA/l10n-spain/pull/5381) | Provisional |
| `l10n_es_atc` | [5425](https://github.com/OCA/l10n-spain/pull/5425) | Provisional |
| `l10n_es_atc_mod415` | [5431](https://github.com/OCA/l10n-spain/pull/5431) | Provisional |
| `l10n_es_atc_mod417` | [5427](https://github.com/OCA/l10n-spain/pull/5427) | Provisional |
| `l10n_es_atc_mod420` | [5426](https://github.com/OCA/l10n-spain/pull/5426) | Provisional |
| `l10n_es_atc_mod425` | [5428](https://github.com/OCA/l10n-spain/pull/5428) | Provisional |
| `l10n_es_atc_sii_oca` | [5382](https://github.com/OCA/l10n-spain/pull/5382) | Provisional |
| `l10n_es_deca_oca` | [5438](https://github.com/OCA/l10n-spain/pull/5438) | Provisional |
| `l10n_es_facturae` | [5437](https://github.com/OCA/l10n-spain/pull/5437) | Provisional |
| `l10n_es_mis_report` | [5443](https://github.com/OCA/l10n-spain/pull/5443) | Provisional |
| `l10n_es_partner_mercantil` | [5351](https://github.com/OCA/l10n-spain/pull/5351) | Provisional |
| `l10n_es_payment_order_confirming_aef` | [5445](https://github.com/OCA/l10n-spain/pull/5445) | Provisional |
| `l10n_es_reav` | [5435](https://github.com/OCA/l10n-spain/pull/5435) | Provisional |
| `l10n_es_toponyms` | [5333](https://github.com/OCA/l10n-spain/pull/5333) | Provisional |
| `l10n_es_vat_book` | [5396](https://github.com/OCA/l10n-spain/pull/5396) | Provisional |
| `l10n_es_vat_book_invoice_summary` | [5397](https://github.com/OCA/l10n-spain/pull/5397) | Provisional |
| `l10n_es_vat_prorate` | [5398](https://github.com/OCA/l10n-spain/pull/5398) | Provisional |
| `report_csv` | [1230](https://github.com/OCA/reporting-engine/pull/1230) | Provisional |
| `report_qweb_parameter` | [1231](https://github.com/OCA/reporting-engine/pull/1231) | Integrado |
| `report_xlsx_helper` | [1214](https://github.com/OCA/reporting-engine/pull/1214) | Integrado |
| `report_xml` | [1217](https://github.com/OCA/reporting-engine/pull/1217) | Provisional |
