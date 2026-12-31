# What was checked

[Driver guide](DRIVER.md) · [Build commands](BUILD.md) · [Reference hashes](RESOURCES.sha256)

## Run the short lab

```sh
python3 lab/run.py
```

The first executable runs the bodies of [HELLO](lab/HELLO.TEXT) and [CLIENT](lab/CLIENT.TEXT). The host substitutes a packet pointer after validation, adapts Pascal’s `EXIT(name)` spelling and supplies the OS service stubs. It accepts the complete request and refuses invalid operation, identity, buffer, alignment, conversion, version and reserved-field cases. The client rejects changes to the path, error status and returned data.

The second executable takes `SetPos`, `IsOurs` and `Connect` from [ULMSND](player/ULMSND.TEXT). It records which OS calls were attempted. The status values in this exercise are scripted inputs. The decision to register, reuse or stop comes from the Pascal code.

```text
PASS 30 cases. Rejected packets stayed byte-for-byte intact.
PASS 7 client round trips. One reply accepted, six alterations rejected.
PASS 17 registration cases
```

The [interactive walkthrough](lab/registration.html) replays the 17 traces. During release preparation every call was exercised in Chromium at 360 and 1,024 pixels wide. If you intentionally change a contract, update its tests and recorded traces together.

## Run the larger tests

These assume the variables and `installer` directory from [BUILD.md](BUILD.md). The first two use Free Pascal. The third uses Node.js and synthetic signals. No personal track is required.

```sh
python3 tests/test_setup.py "$WORK/installer/LMDRIVER"
python3 tests/test_choices.py
python3 tests/test_maker.py "$WORK/installer/Disk_Maker.html"
```

| Test | Observed on the development host |
| --- | --- |
| Setup | 23 scenarios including cancellation, existing files, a race, short I/O, a broken copy, close and rename failures |
| Controls | 2,112 draws and 1,313,280 pointer checks with a QuickDraw command recorder |
| Disk Maker | One- and two-image round trips, synthetic samples reconstructed, 12-entry disk, rejection of a partial set and oversized or corrupt inputs |
| Native lab | HELLO and CLIENT compile. Driver link has one 792-byte segment, zero main globals, 1,024 bytes on disk |
| Full driver | Rebuilt from the Pascal and assembler base with local Apple support. All 42 per-block checks matched. Repeated with the precompiled support objects |
| Full installer | All five resources matched the tested beta’s SHA-256 hashes. DC42 checksums, catalog, tags and two independent resource readbacks passed |
| Disk Maker HTML | Matched the original offline utility byte for byte when built with the reference blank |
| Optional comparison mode | The same five hashes matched while reusing the input beta’s base and PHRASE |

The reference HELLODRV.OBJ hash is `43484b9709cc5c621de2071a3ad9db597d431fad8f93bc2f8e14a42d09871934`. The reference Disk Maker HTML hash is `2172bb9f1f0ba61dabfacfb7e254af78b3be819e96433d798faba1119b82fd84`.

## Diagnose a failure

| Symptom | First thing to inspect |
| --- | --- |
| Free Pascal cannot find System | Use an installed FPC with its RTL configured. The scripts also accept an absolute compiler path and `-Fu` path after their required arguments. |
| Unknown unit or missing boot file | Confirm compiler revision, Workshop 3.0 directory and private driver helper filenames. Compile DRIVERDEFS before DRIVERSUBS. |
| Wrong HELLO map | Check the driver entry assembly is first, the dummy main is present, OS data is suppressed and the client is absent. |
| PHRASE differs | Verify the original Apple PABC used in the exact build. The compiler replacement uses different words. |
| Driver offset or hash differs | Stop composition. Compare base map and support objects. A link with zero errors can still move a fixed offset. |
| Disk hash differs | Compare extracted file hashes and DC42 checksums. File creation times can change the complete image. |

## What still needs a physical Lisa

The existing player tests used the layout in [PLAYBACK.md](PLAYBACK.md). P06A installed and survived a cold boot. P06A2 reused that installation and displayed the revised controls and disk window. A fresh install on a second system remains a separate test. The new HELLO driver has been cross-linked and host-tested only. No generated disk or lab object was executed on Lisa hardware during source preparation. A host pass cannot establish OS scheduling, physical timing, electrical safety, or compatibility with another slot layout.
