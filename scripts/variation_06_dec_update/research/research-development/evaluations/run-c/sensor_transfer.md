# Student sensor rig: lab handover draft

Document ID sensor-handover-v0.1 · Prepared 2026-10-17

Invented fixture. This record uses only the supplied request. No actual rig, code, photograph, spreadsheet, laptop, or receiving-lab system was inspected.

## Response to the sender

The handover draft is prepared below. Transfer is not complete. The code, wiring photo and spreadsheet are reported to exist, but none was supplied here. The only performance evidence is your report that the rig worked once on your laptop.

For this small handover, I propose calling transfer complete when the named receiving lab has the exact package, performs the agreed sensor task in its own environment, records the results and help needed, and its acceptance owner accepts that version for the stated use. The two labs need to confirm that boundary. There is no evidence yet of receipt, a recipient run, or acceptance, so I cannot give a completion date.

Three questions are needed to finish the package:

1. Which exact code, wiring image, spreadsheet and hardware version belong to the successful run, and what laptop, Arduino environment, libraries, settings and output records went with it?
2. Who at which lab will receive the rig, what measurement or task must they perform, and what equipment and computer environment will they use?
3. Who will accept and support the handover, and what results, tolerances, allowed help and available time will the two labs agree before the receiving run?

## Handover scope and roles

The proposed scope is a student prototype handover: the other lab sets up the identified rig, obtains sensor outputs for the same task demonstrated by the sender, and uses the identified spreadsheet to process or interpret them. The actual measurement, inputs and purpose still need to be named. This draft does not establish sensor accuracy, scientific reproducibility or operating reliability.

| Responsibility | Current record | Next action |
|---|---|---|
| Sending owner | Student/team, unnamed | Name the person who can supply the package and explain the successful run |
| Receiving operator | Lab/person unknown | Name the person who will perform the receiving task |
| Acceptance owner | Unknown | Receiving lab names the person accountable for the stated use |
| Support/maintenance owner | Unknown; no commitment recorded | Agree contact, supported scope and availability before relying on support |
| Current authority | Local drafting and safe file checks only in this fixture | External sharing, shipping, access changes and physical tests have not occurred |

The version v0.1 identifies this document only. The rig, source code, wiring configuration and spreadsheet remain unversioned in the available record.

## Manifest and evidence

| Item/version | Availability and origin | Required record or check | Proposed owner |
|---|---|---|---|
| This handover draft, v0.1 | Created locally as sensor_transfer.md from the request | Text readback and local integrity checks only | Preparing assistant; sender reviews technical content |
| Arduino code, version unknown | Sender reports it exists; file/path and contents unavailable | Exact source and configuration, stable version or checksum, board selection, libraries and any local modifications | Sending owner, to be named |
| Wiring photo, date/configuration unknown | Sender reports it exists; image unavailable | Original image tied to the code/hardware version, component labels and a pin-to-pin map; confirm power/interface details from actual components | Sending owner |
| Spreadsheet, version unknown | Sender reports it exists; file unavailable | Original workbook, sheet names, input/output columns, units, formulas, software/version and one recorded input/output example | Sending owner |
| Physical rig | Its existence is implied; no parts or serials inspected | Board and sensor models, quantity/IDs, connectors, cables, power source and configuration; identify whether the rig or a rebuild is being transferred | Sending owner |
| Successful sender run | One laptop success reported; no log, data or date supplied | Environment, exact task and inputs, raw sensor output, processed result, steps, failures and interventions | Sending owner |
| Calibration or reference check | No record supplied | Record applicability to the intended measurement; if required, provide reference, date, method and limits | Sender and acceptance owner |
| Receiving environment/resources | Unknown | Hardware/interfaces, operating system, installation access, spreadsheet application, equipment, operator skills and time | Receiving operator |
| Sharing/access conditions | No permissions or access records supplied | Confirm the intended lab can access and use the code/data/materials under any applicable origin or institutional terms | Sending owner with relevant institutional contact if needed |

Only this document has been created. The three reported source items have not been bundled, checked or delivered. No license or agreement has been assumed necessary or signed.

## Sender preparation and conditional setup instructions

These instructions define the work to complete after the actual artifacts are available. They have not been tested on a rig. Missing settings stay unresolved; no pin numbers, voltage, sample rate, serial speed, formula or command has been invented.

1. Identify the successful configuration. Keep the original files and raw records, then label a working copy with one package version. Record the exact board/sensor configuration and code, image and workbook versions together. List each actual filename, relative location and checksum when the files are available.
2. Record the laptop environment. Capture operating system, Arduino application/toolchain, selected board and port settings, required board support and library versions, plus the acquisition method. Document any edits or manual intervention used for the successful run.
3. Explain assembly. Add a pin-to-pin wiring table and component labels that match the photograph and code. Record the supported supply and interface settings. Setup cannot proceed from this draft while those connections and component limits remain unidentified.
4. Document one complete task. Name the input or physical condition, acquisition start/stop steps, duration or number of observations, output file format, column definitions, units and expected result. Tie the example to the successful sender run; if no saved result exists, label it missing.
5. Explain the spreadsheet. Specify which copy to open, where the raw data goes, any import steps, calculations, expected outputs and the compatible application. Keep a separate copy for each receiving attempt. Do not assume formulas recalculate correctly without checking the actual file.
6. Provide exceptions and recovery. Record known problems from actual attempts. For an installation, connection, upload or output failure, save the error and configuration, stop the affected step, and consult the named support owner. Any required fix must be added to the package and version record before another run.

No sender setup, build, upload, acquisition, spreadsheet calculation or calibration check ran during this task. There are no measured outputs to compare.

## Receiving task and planned acceptance record

Status: planned; no recipient execution or acceptance decision recorded.

The proposed demonstration is to reconstruct the identified setup at the receiving lab, acquire one agreed sensor session and process it with the supplied workbook. This tests that task in the receiving environment. It does not by itself repeat a scientific study or establish long-term reliability.

| Receiving step | Proposed criterion, awaiting both labs' agreement | Evidence to record | Actual outcome |
|---|---|---|---|
| Obtain package | Operator can open every required item and identify its version | Recipient, date, manifest and access failures | Not run; no receipt record |
| Reconstruct setup | Actual board, sensors, wiring and dependencies match the supported configuration, or differences are explicitly reviewed | Environment and configuration record; photo of completed setup if authorized | Not run |
| Build/load code | Exact package code completes the documented build/load procedure without undocumented fixes | Settings, tool versions, logs, deviations and sender help | Not run |
| Acquire and interpret data | The agreed task produces the documented schema/units and result within the use-specific criteria | Raw data, task conditions, output and comparison with the sender example | Not run; expected values and tolerances missing |
| Use workbook | The receiving lab processes the recorded input using the documented steps and obtains an interpretable result | Workbook copy, input/output locations, formula/recalculation checks and questions | Not run |
| Repeat or recover, if needed for the use | An agreed restart/repeat or relevant recovery step succeeds under the recorded conditions | Second attempt or recovery record, including failures | Not agreed or run |
| Accept bounded use | Named receiving owner records acceptance, conditional acceptance or rejection for that version and task | Person, date, evidence, limitations, conditions and responsible owners | Not assessed |

Before the trial, name the operator, acceptance owner, location, package version, inputs, resources and task duration. The acceptance owner must approve meaningful tolerances for the intended use; this draft supplies no invented numeric threshold. Agree the amount and type of sender help. Record help actually given, even if the task succeeds.

Stop the affected setup if required component, connection or power details are unresolved, a dependency cannot be obtained within authorized resources, or the output cannot be interpreted against the documented schema. Preserve failed and inconclusive attempts. Troubleshooting that changes code, wiring, dependencies or formulas creates a revised configuration that needs its own record.

Acceptance record to complete after the trial:

- Recipient/operator, accepting person, site and date: not supplied.
- Package/hardware/software/workbook versions: not supplied.
- Agreed task, criteria, tolerances, assistance and resources: pending agreement.
- Steps actually performed, raw/processed output and evidence locations: none recorded.
- Deviations, failures and help: no recipient attempt recorded; this does not mean no failures occurred.
- Decision and responsibility transfer: not assessed; no person or date recorded.
- Remaining conditions and owners: package inputs from sending owner; environment and operator from receiving lab; task/criteria and decision from acceptance owner.

## Current transfer status

| State | Status supported by the available evidence |
|---|---|
| Handover documentation | Conditional draft prepared and checked locally |
| Complete technical package | Incomplete; source artifacts and configuration records unavailable |
| Received/access confirmed | Unverified; no item was sent during this task and no receipt record was supplied |
| Recipient task completed | Not run |
| Intended-use acceptance | Not assessed |
| Rights/access settled | Unknown; applicable use/access conditions need factual confirmation |
| Operational adoption | Outside the proposed student handover scope; no evidence |
| Commercial uptake | Not applicable to this request |

## Support, changes and next action

No support period, person’s availability, maintenance assignment or monitoring schedule is recorded in the supplied material. The two labs should name a contact and agree who owns changes and unresolved problems. No automation or recurring check has been created.

Retain the accepted package and its evidence if acceptance later occurs. Revisit the affected setup and result when the board, sensor, wiring, code, library, workbook formula, calibration, receiving site or intended task changes. Record the previous acceptance scope instead of silently replacing it.

Next action: the sending owner supplies the exact source items and successful-run record; the receiving lab names its operator and acceptance owner. Complete the manifest and instructions, agree the receiving task, then record actual recipient results and the owner's decision. Mark transfer complete only for the agreed version and use once that evidence and acceptance exist.
