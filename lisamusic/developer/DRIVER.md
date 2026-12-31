# Writing a native configurable driver for the Apple Lisa

**A practical guide from LisaMusic · Lisa Office System 3 · P06A2**

[Source index](README.md) · [Build instructions](BUILD.md) · [Registration walkthrough](lab/registration.html) · [Tests](TESTS.md)

## 1. Start with a reply

The hardest bug to diagnose is silence. Did the OS load the driver? Did the application and driver agree on the record? Did the card ever see a byte? Get the first two questions out of the way before adding hardware.

The small driver in [HELLO.TEXT](lab/HELLO.TEXT) handles initialization, a single control request and shutdown. Its companion [CLIENT.TEXT](lab/CLIENT.TEXT) sends `PING` and accepts exactly one reply, `PONG`. The exercise has no slot address, registration code, interrupt handler or music dependency.

With Python 3 and Free Pascal installed, run this from the developer directory.

```sh
python3 lab/run.py
```

You should see `dinit OK`, `LAB1 PING -> PONG`, `ddown OK` and three pass counts, **30, 7 and 17**. The last 17 exercise the real player’s registration logic. With just a browser, download [registration.html](lab/registration.html) and open it locally to see those decisions.

```text
Application             Lisa OS boundary          Driver
Ping                    DEVICE_CONTROL            Driver
  fill dctype  ------>  route to device  ------>    dcontrol
  check reply  <------  status + same record  <---   Control -> Answer
```

The lab runs the Pascal bodies on a modern computer. It provides stand-ins for the device record, address conversion and OS call. It compiles the same bodies separately for the Lisa in [the native build](BUILD.md#link-the-lab). Only the host exercise executes. Keep the resulting driver object off a boot volume.

**Try this.** In `lab/CLIENT.TEXT` change the last digit of `$50494E47` to `6`. The request now ends in F. The first driver-only tests should still pass. The first client round trip should fail. Undo the edit. You have just located an interface mismatch without writing to a card.

## 2. Define the smallest useful contract

Give the application and the driver different jobs. The application knows paths, files, alerts and user choices. The driver knows a device, its state and the OS services allowed in each calling context. Start with one synchronous operation with no side effects outside its reply.

In the supplied interface the application calls `DEVICE_CONTROL(err,path,m)` with a `dctype`. The OS gives the driver `parameters^.parptr` for a `dc_rec`. These names describe the same **44 bytes**. The driver owns validation of their meaning.

| Offset in bytes | Client | Driver | HELLO convention |
| --- | --- | --- | --- |
| 0 | dcversion | dversion | 16-bit value 3 |
| 2 | dccode | dcode | 16-bit private code `$4C42` |
| 4 | dcdata[0] | ar10[0] | `LAB1`, protocol identity |
| 8 | dcdata[1] | ar10[1] | `PING`, operation |
| 12 | dcdata[2] | ar10[2] | Zero in, `PONG` out |
| 16–39 | dcdata[3..8] | ar10[3..8] | Six reserved long integers, zero |
| 40 | dcdata[9] | ar10[9] | `END!`, unchanged |

Each of the ten array elements is a 32-bit long integer. On a 68000, `$50494E47` reads as P I N G in memory. The host lab passes numeric values between two host records. It does not emulate byte order or Lisa address translation.

Follow `Control` before `Answer`. Check the record size, alignment and the entire permitted span. Validate it with `CVT_BUFF_ADDR`. Inspect the returned status, segment and offset **before** dereferencing the caller address. Keep the pointer local to that request. The range `$00F60000` through `$00F7FFD4` is a project-specific stack convention for this 44-byte message. A different client layout needs a new analysis.

On the way back, check the OS status, returned device path, reply code, reserved fields and signature. A successful OS result alone cannot tell the application whether it received the right answer.

## 3. Make a native driver object

Start with the [complete teaching unit](lab/HELLO.TEXT). The external contract is a Pascal function. Its input contains the operation and an OS-owned device configuration pointer. Code inside the driver calls the driver service interface. The application uses the separate SysCall interface.

```pascal
FUNCTION Driver(parameters: param_ptr): INTEGER;
```

| Entry | First implementation | LisaMusic implementation |
| --- | --- | --- |
| `dinit` | Validate configuration and return success. No state needed. | `lcUp` acquires and initializes per-device state before publishing it. |
| `dcontrol` | Validate the caller record and answer one command. | `lcTake`, `lcCtl` and `lcDone` protect ownership and dispatch commands. |
| `ddown` | Return success because nothing was allocated. | Release only after checking that the state permits it. |
| `dalarms` | No alarm requested. | [alarm.s](driver/alarm.s) handles the OS alarm entry. |

The example defaults to 656 for unsupported ordinary requests. It also uses that conservative refusal for malformed lab input. Interpret codes in context. The manual specifies distinct reporting rules for interrupt, alarm and restart work. A complete driver must implement the other functions its device class and advertised behavior require.

**Link order matters.** Put the driver entry assembly first. Its jump leads to `Driver`. The dummy main satisfies the linker. The OS enters the driver through the entry stub. Link your own unit and the OS runtime support with Workshop option `-O`, represented by `--no-osdata` in this cross linker. Keep the application-side CLIENT unit out of that link.

The verified lab map has one 792-byte segment, 0 bytes of main globals and a 1,024-byte object file. Inspect [the map](lab/HELLODRV.MAP.txt). The first two module names are shortened by the linker. Find `ANSWER`, `CONTROL` and `DRIVER` after them. Never run a driver object as a Workshop application.

## 4. Separate installation from registration

LisaMusic has three useful identities. Confusing them can leave a perfect driver file on disk and no usable device in the current session.

| Layer | What the player uses | Lifetime |
| --- | --- | --- |
| Tool resource | `{T571}DAC` | Travels with the Beta 2 tool |
| Installed file | `-#BOOT-SYSTEM.CD_LMUS6A` | Remains on the boot volume |
| Live device | `-#1` with driver ID `$4C4D0509` | Temporary registration, potentially until shutdown |

**Install once.** Read `InspectKit` and `LMInstall` in [ULMSND.TEXT](player/ULMSND.TEXT). The beta checks the boot volume, desktop catalog, five tool files and existing destination. It requires explicit installation. It checks the source, creates a new `{T571}STAGE`, copies 42 blocks, closes it, checks the result, checks that the destination is still absent, renames and verifies again. It refuses an unknown existing driver or an unexpected stage file. Its block checks detect a mismatched build or damaged copy. They do not establish authorship.

**Connect when needed.** On Play the tool calls `Connect`. A cold boot can keep the file and lose the previous live registration. Closing a tool can leave a temporary registration alive. In both cases the next launch checks what exists.

```text
File verified
    |
    +-- CDINFO says present --> IsOurs --> reuse or refuse
    |
    +-- expected absence -----> LOOKUP confirms free path
                                    |
                               check cards
                                    |
                               CDINFO again
                                    |
                               CDMAKE once
                                    |
                               IsOurs --> use or refuse
```

The tested player makes its own temporary registration. It leaves Preferences and `SYSTEM.CDD` unchanged. A full Preferences installation, a persistent device configuration and a disk driver have additional requirements. The supplied code demonstrates a control-based sequential device on LOS 3.

## 5. Verify ownership before making a change

Read [Connect, SetPos and IsOurs](player/ULMSND.TEXT) beside [the recorded calls](lab/registration.html). Each row below says what would stop an attempt.

| Step | What to check | Stop when |
| --- | --- | --- |
| 10–11 | ABI sizes 44, 52 and 516, boot `#11` and installed file | Any value or block check differs |
| 12 | `CDINFO` on position (1, 0, 0) | A present registration fails `IsOurs`, or the status is unexpected |
| 12 | If `CDINFO` returned 751, `LOOKUP` must return 971 for unchanged `-#1` | The path exists, changes or gives another error |
| 13 | `CARDS_EQUIPPED` succeeds and IDs equal [128, 2, 0] | The layout differs or the scan fails |
| 14 | Second `CDINFO` still returns 751 | Someone claimed the slot between probes |
| 14–15 | `CDMAKE` succeeds and `IsOurs` rechecks both views | Registration failed or the returned identity differs |

`CDMAKE` receives the name `LMUS6A`, ID `$4C4D0509`, type `seqdev` and `cd_perm := FALSE`. The returned `cd_drvrname` must be `#1`. The additional lookup must describe the same unmounted, non-block, sequential device with the expected slot, channel and device. A failed post-check stops use. It cannot guarantee the OS undid a successful make.

**Two numbering conventions.** Application position and lookup fields use slot 1, channel 0, device 0. In this driver's configuration record `cd_slot1` is 0 and the unused channel and device are −1. Translate at the boundary. Never copy the public tuple into the private record.

The numbers 751, 971 and 972 are expected at different probes in this build. For example, 972 is accepted when checking for an absent installation file. Treating any nonzero status as permission to create something is a serious error.

## 6. Give each device a lifetime

A useful next experiment after `PING` is a counter in a per-device control block. First simulate two devices and verify that one cannot change the other's counter. Then test a second initialization, allocation failure, a nested request, shutdown with a pending operation and a second shutdown.

LisaMusic’s base [LDPSD.TEXT](driver/base/LDPSD.TEXT) shows the ownership pattern. `lcUp` allocates OS space, initializes state privately and associates it with the intended device. `lcTake` checks the owner and claims the record. `lcDone` returns a checked transition. `lcFree` detaches the matching record and releases space. [LDPSB.TEXT](driver/base/LDPSB.TEXT) supplies project-specific bounds. Its constants are unsuitable as general allocation rules.

Keep changes to shared state short. Save and restore the previous interrupt state around the critical operations required by your version of the driver interface. Never hold a protected section while waiting for the application. A callback can arrive after the front window changes. Do not save a transient application pointer in the driver.

The Pascal base predates the player. Its one-word bench command and 2,104-byte state describe an intermediate link. [compose.py](tools/compose.py) verifies that exact link, removes the old write routine and incorporates the new 68000 code. [driver.s](driver/driver.s) extends the control block to 2,456 bytes. Those fixed offsets are particular to this binary. **New drivers can stop at the ordinary HELLO link.**

For a worked example of `SAVE`, `TEST`, `PLAY`, final confirmation and `DROP`, see [the playback path](PLAYBACK.md). The lab deliberately has no device writes. Add a real read-only identity check to your own design before attempting a reversible mutation.

## 7. Move to a test machine in stages

1. **Write down the contract.** Choose a distinct driver name and identity. Define the target hardware, supported function codes, buffer limits, error policy and what must still be true after failure. Resolve version-specific conventions in your own matching headers.
2. **Prove the software path.** Run negative tests and compare the link map. Separate application code from driver code. Prove a malformed request leaves the record and device state unchanged.
3. **Plan recovery before installation.** Use a disposable clone, a known-good boot path and a bench card whose contents can be lost. Keep default system drivers intact. Verify an unknown occupant is refused. Never assume a second probe makes registration atomic.
4. **Observe before writing.** On your own correctly identified device, start with a status operation. Test start, close, reopen and normal shutdown. Capture the OS status and the last completed step separately.
5. **Bound the first change.** Save, compare, make one reversible change, read it back and verify restoration independently. Simulate failure at every boundary. Add callbacks only after synchronous cleanup works.
6. **Test with another tool in front.** Compare CPU load, memory pressure and foreground behavior. Test cold boot and an interrupted operation on the clone. Record exactly which build and hardware passed.

For the released player, **Unverified** means leave the machine powered and the player open. Record the step and OS code. Do not retry, reset or use Preferences as a recovery tool.

### Primary references

- Apple’s [Device Drivers Manual, alpha draft, 11 January 1984](https://mirrors.apple2.org.za/ftp.apple.asimov.net/documentation/applelisa/AppleLisa-DeviceDriverManual.pdf#page=12) describes the OS service boundary. See [section 3.3.4 on device control](https://mirrors.apple2.org.za/ftp.apple.asimov.net/documentation/applelisa/AppleLisa-DeviceDriverManual.pdf#page=41) and [chapter 6 on constructing a driver](https://mirrors.apple2.org.za/ftp.apple.asimov.net/documentation/applelisa/AppleLisa-DeviceDriverManual.pdf#page=63). Check the matching definitions for your OS version before using any draft convention.
- Apple’s [Workshop 3.0 User’s Guide](https://bitsavers.org/pdf/apple/lisa/workshop_3.0/Lisa_Workshop_3.0_Users_Guide_1984.pdf) covers assembly and parameter conventions. The [cross compiler](https://github.com/TorZidan/LisaPascalCrossCompiler) supplies an independently maintained host toolchain.
- [Build inputs and local aliases](BUILD.md) document what actually linked. [Validation notes](TESTS.md) separate the host exercise from physical Lisa tests.
