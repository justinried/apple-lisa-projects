# Build the driver lab and LisaMusic

[Source index](README.md) · [Driver guide](DRIVER.md) · [Tests and expected results](TESTS.md)

All commands start in the directory containing `build.py`. The build runs locally, uses temporary work directories and refuses to overwrite an output folder. Use a fresh path each time. Leave Python assertions enabled. The lab and the driver build do **not** require the player disk, the blank disk or a private Workshop image.

## Start without a Lisa

Run the two exercises with Python 3 and Free Pascal 3.2.2. On macOS with Homebrew use `brew install fpc` if necessary. On Debian the compiler package is `fp-compiler`. The supplied Python files use the standard library.

```sh
python3 lab/run.py
```

The [expected results](TESTS.md) include deliberately rejected requests. To read the traces without installing anything, download and open [registration.html](lab/registration.html) in a browser. GitHub displays HTML source when browsing the repository.

## Get the compiler

For native output, obtain [TorZidan’s LisaPascalCrossCompiler](https://github.com/TorZidan/LisaPascalCrossCompiler) and any required libraries under their own terms. The host checks used Python 3.12 on Linux, with commit `2e5f1f23fad515623be514be52c31495fb9da61f`. The commands below use a separate private workspace. Keep it outside your checkout.

```sh
WORK="$HOME/lisamusic-local"
TC="$WORK/compiler"
SDK="$WORK/sdk"
mkdir -p "$WORK"
git clone https://github.com/TorZidan/LisaPascalCrossCompiler.git "$TC"
git -C "$TC" checkout --detach 2e5f1f23fad515623be514be52c31495fb9da61f
```

Set these variables again if you change terminal sessions. To check the player compilation alone, run `python3 build.py player --compiler "$TC" --out "$WORK/player"`. This uses the cross compiler’s generic phrase replacement. The executable matched the tested player here. The generic alerts have different wording and a different file size.

## Prepare the five support files

For the native lab or the full driver, start with your own authorized copy of the [Apple Lisa sources from the Computer History Museum](https://info.computerhistory.org/apple-lisa-code). Review the terms applying to your copy. Keep your local materials and derivative objects private. [Alex’s LisaSourceCompilation notes](https://github.com/alexthecat123/LisaSourceCompilation) describe the LOS 3.1 build settings.

| Original module | Local base name | Role |
| --- | --- | --- |
| DRIVERDEFS | LDPBDEFS | Types, operation numbers and the parameter record |
| DRIVERSUBS | LDPBSUBS | Driver-call interfaces |
| DRIVERMAIN | LDPBMAIN | Linker’s dummy main |
| DRIVERASM | LDPBASM | Entry jump and service stubs |
| OSINTPASLIB | LDPBLIB | Runtime support |

Point the following command at a folder containing one plain-text copy of each input. The search includes subdirectories, matches names without regard to case and recognizes `.TEXT`, `.TEXT.unix.txt`, `.TEXT.txt` and `.txt` suffixes. If there are multiple copies, use a narrower directory.

```sh
python3 tools/prepare_sdk.py "$HOME/path-to-licensed-LOS-sources" "$SDK"
```

The helper reads the five sources, strips a trailing archive EOF byte, normalizes line endings and stages Workshop-format pages. It sets `DEBUG1` and `TWIGGYBUILD` to false in DRIVERDEFS and redirects the DRIVERSUBS unit reference to `LDPBDEFS.OBJ`. The originals stay unchanged. It stops on unexpected declarations. The helper was tested using normalized project inputs converted back to an archive-style fixture. Other releases and encodings may need manual review.

If you already have the five correctly prepared files, place them under their local base names with `.TEXT` or `.OBJ` in a private directory and set `SDK` to it. Text takes precedence. For matching object hashes, see [inputs](SUPPORT.sha256). No Apple source or support object is included here.

## Link the lab

```sh
python3 build.py lab --compiler "$TC" --sdk "$SDK" --out "$WORK/hello"
```

Read `HELLODRV.MAP` and compare it with [the reference map](lab/HELLODRV.MAP.txt). Inspect `HELLODRV.OBJ` only as a linked driver. `CLIENT.OBJ` belongs to a separate application. This command never registers the driver. Neither file is an application you can start in Workshop.

On a matching Workshop 3.0 system the equivalent recipe is to compile LDPBDEFS, LDPBSUBS, LDPBMAIN, then assemble LDPBASM and LDPBLIB. Compile HELLO and CLIENT separately. At Linker options select `-O`. Supply the four object names in this order and request a map.

```text
LDPBASM
LDPBMAIN
HELLO
LDPBLIB
```

The files in Git are LF text. Use a Workshop text transfer or page conversion before compiling there. The cross-build creates the 1,024-byte header and pages for you. The physical Workshop recipe is included for reference. Host cross-linking was verified.

## Rebuild the LisaDAC driver

Install GNU binutils for the 68000 target, tested with Debian `binutils-m68k-linux-gnu` version 2.44. The commands use `m68k-linux-gnu-as` and `m68k-linux-gnu-objcopy`. Supply `--prefix` for an equivalent toolchain. The build always selects `-m68000`.

```sh
python3 build.py driver --compiler "$TC" --sdk "$SDK" --out "$WORK/driver"
```

[link.py](tools/link.py) assembles the six base modules, compiles LDPSB and LDPSD, then reproduces [the original Workshop order](driver/base/MLDP3S.TEXT). The intermediate LDP3ONE contains the historical one-word experiment. It is never installed. The linker emits a single 8,130-byte segment. [compose.py](tools/compose.py) requires the exact 8,704-byte object before extending the record and inserting the newly assembled playback code. It rejects an unexpected result and checks the 42 CRCs embedded in the player. This path uses no donor driver.

**Changing code.** Treat the exact-output checks as a reproducibility target. For a new driver, start with the freely editable HELLO link. A change to the Pascal base can move every fixed branch in the LisaMusic overlay. Re-evaluate the map, service calls, state sizes and offsets before designing a new revision. Build-specific checks in the application and the installer must agree with the driver. Removing a failed check does not fix a moved branch.

## Rebuild the player and disk

**Full source path.** Add the original Workshop 3.0 `TK/PABC.TEXT` to the SDK directory as `PABC.TEXT`. The exact tagged blank below is optional. Without `--blank`, `all` stops after checking the five resources.

```sh
python3 build.py all --compiler "$TC" --sdk "$SDK" --out "$WORK/resources"
python3 build.py all --compiler "$TC" --sdk "$SDK" \
  --blank "$WORK/blank.img" --out "$WORK/installer"
```

**Comparison path.** If you already have the original unmodified LisaMusic Beta 2 disk from LisaList2 and lack the Apple support files, this optional build reuses its PHRASE and the unchanged portions of the linked driver. It clears and repopulates the overlay spans, recompiles the player and regenerates the audio programs, song banks and icon. It cannot verify compilation of the original Pascal driver base. Use the SDK path for that purpose.

```sh
python3 build.py all --compiler "$TC" --beta "$WORK/LM06A2.IMG" \
  --out "$WORK/comparison"
```

The input blank is the Floppy Emu LOS 3.1 400K blank, a tagged Disk Copy 4.2 file of 419,284 bytes. The optional `--blank` step builds a new installer and reconstructs `Disk_Maker.html` from [the template](maker/Disk_Maker.template.html). The template alone has no disk data. Newly created disk timestamps can vary. Compare the five extracted resources in [RESOURCES.sha256](RESOURCES.sha256). See [TESTS.md](TESTS.md) for the rest of the validation.
