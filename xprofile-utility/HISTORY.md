# X/ProFile Utility · The 415 bytes that changed

**Justin Ried · December 25–27, 2026**  
[Project index](README.md) · [Illustrated edition](XProFile_Utility_Development_History.pdf) · [Release record](RELEASE.md) · [Sources and tests](SOURCES.md)

Justin had a backup that seemed to contradict itself. The file on his Mac was exactly the expected size, 20,022,272 bytes. Its SHA-256 checksum differed from the image he had put on the card. Yet he could export both virtual disks and compare every byte with the originals. Even the 20 bytes of tags carried alongside each block matched.

A sector comparison turned up **415 changed bytes**. All five affected sectors were in the little volume the Mac could see, before either virtual disk began. One number had been doing two jobs. Justin wanted to know if he had an exact copy of the file. He also wanted to know if the Lisa would find the same two disks.

It took a working backup, a failed save and a pair of boots on a Macintosh XL to get to the point where the Mac could answer those questions separately.

## The first restore

**P01 and P02 · December 25–26**

Justin had been sending 68000 programs from his MacBook to the XL over a serial cable with James MacPhail’s Basic Lisa Utility (BLU). A direct-boot [Vortex XL](../vortex-xl/HISTORY.md) disk had already shown that the XL could start the game from an X/ProFile. A card that could load a game could also contain the only good copy of an earlier experiment. The first job was to save what was on it.

Community P01 adapted MacPhail’s public-domain CF Card Tool 1.4. The AppleScript and Terminal versions shared a zsh imaging routine. Justin used Terminal to read the headers, back up Vortex and restore BLU 0.9. The Mac verified 20,022,272 bytes and ejected the card. The Macintosh XL booted BLU.

The P02 Finder launcher kept that disk routine byte for byte. AppleScript asked which operation to run and which file to use. Terminal handled the password prompt when card access required it. The progress panel could disappear and the transfer would carry on. That division of responsibility survived the move to a native app.

## The window that stopped at one button

**P03A and P03A1**

The first AppKit dashboard appeared to have trouble finding the card. Tracking the order of the button updates exposed a more basic problem. P03A disabled **Check Card** and tried to read the button’s state. The declaration used for the cross-build made the compiler send `enabled`. AppKit’s getter is `isEnabled`.

The compiled controller stopped at that lookup in a simulated run. It had yet to update the other controls, start the spinner or begin its first disk scan. A perfectly good card could sit in the reader without ever getting a chance to identify itself.

P03A1 calculated each button’s state directly and installed the timer before refreshing the controls. It also gave ordinary disk image files a separate read-only path. Someone without a reader could inspect a file while the card controls stayed idle. On Golden Gate, Justin backed up and restored a card again. BLU booted from the XL’s internal X/ProFile.

## Two boots from one card

**P03B**

An X/ProFile can store two virtual disks, called STARs, on one device. For the first two-disk boot test, Justin kept the full BLU image as the base. He imported Vortex XL P08 into the other position.

| TARGET | Position | Program on the P03B card | Macintosh XL result |
| --- | --- | --- | --- |
| 0 | Even STAR | BLU 0.9 | Booted |
| 1 | Odd STAR | Vortex XL P08 | Booted |

For this pair, the raw ProFile input contained 9,728 records. Each carried 20 tag bytes and 512 data bytes. That makes **5,175,296 bytes** of input for a disk commonly called “5 MB.” A utility that copied only the 4,980,736 data bytes would lose 194,560 bytes of tags.

The Mac placed those records in the card’s sector order, kept BLU intact and verified the write by reading it back. Then the XL did the test the Mac could never perform. It started each program from the same card.

> **A note on the switches.** With the built-in CompactFlash socket, MODE stays at 1 in Run mode. TARGET chooses 0 or 1. Power down fully before changing targets. Some original screens call the two STARs “Primary” and “Secondary.” Those names belong to the physical IDE devices. Use the [corrected guide](XProFile_Getting_Started_1_0_Corrected.pdf) for the switch settings.

## One error for two files

**P03C and P03C1**

The BLU download looked nothing like the full image used for P03B. A 26,170-byte ZIP expanded to a 360,448-byte file. Its headers described a much larger layout. It held the first 74 logical BLU records, including their tags. Accepting every short image on that basis would also admit damaged downloads.

P03C recognized the exact compact distribution and expanded it under a narrow exception. Justin chose a destination on the Mac. The save failed. The message could mean either the source had failed its check or the temporary output had failed its own.

In a file-based test, changing permissions during either read reproduced the message while leaving every byte intact. That explained the ambiguity. The screenshot alone couldn’t establish which event had happened on Golden Gate.

P03C1 kept both files open, tracked their identities and lengths, and checked the tagged records and complete hashes. If a timestamp changed during verification, the app allowed one more read of the same file. That read had to stay stable and match the expected digest. Errors now named the file and the stage.

Justin imported the original BLU ZIP into Even, added Vortex on Odd and watched both backup passes complete. Restore preview, transfer, read-back and ejection all passed. This ZIP-based pair became the reference for the 415-byte comparison.

## Put it back exactly

**P03D and P03E**

P03D let Justin take the two disks apart. He exported both, swapped them, then swapped them back. The entire file returned to its original checksum. Clearing one side and refilling it gave a second way to check that the other disk had survived.

P03E brought these operations into a draft. Justin dragged in the disks, swapped them, chose Undo and saved. The file matched the expanded ZIP reference. In another trial he chose Vortex first, added a full-size BLU image and got a different checksum.

It was tempting to blame the order of the clicks. The two tests had also started with different BLU files. The second result matched the older P03B image exactly. The Vortex exports agreed across both builds. When Justin cleared Odd in a copy and copied it back from the original, the complete P03B checksum came back too.

That was a useful test for every later editor change. A disk name could look right while thousands of records were wrong. A round trip could check them all.

## What will this button change?

**P03F, P03F1 and P03F2**

On a Mac, “save” and “write” can sound like the same operation. Here one creates a new file on the Mac. The other replaces both disks on a card. The first-use revisions gave those operations different homes in the sidebar.

P03F introduced a guided starting point. P03F1 accounted for people whose browser had already expanded the BLU ZIP. The app could recognize the original archive or its extracted member by content. Renaming the file made no difference. P03F2 clarified the labels and kept the choices legible in a small window.

The eventual builder spelled out the consequence beside **Review & Save…**. The draft would become a new `.img`. The originals would stay unchanged. Writing a card required a separate review.

## The card with the wrong name

**P03G and P03G1**

The app looked for a volume named `XPROFILE`. A brand-new card with a different volume name and an existing card whose reader was misbehaving could produce the same empty dashboard. Only one of those owners had asked to prepare an empty card.

The G builds split the two paths. **Set Up a New Card…** checked a new, empty card and helped rename the volume. An owner with data could troubleshoot detection while leaving the card alone. Renaming and writing remained separate decisions.

Justin took P03G1 through the whole sequence on Golden Gate. He set up the volume, wrote the first image, waited for read-back and ejection, took a backup with two independent reads and restored that saved backup. This was the working card workflow when the question about the 415 bytes came up.

## Three answers for two files

**P03H and P03H1**

A full-file checksum served the write test well. Immediately after a transfer, the utility needed to see the same bytes it had just written. Later, after mounting the card on the Mac, a backup could include changes in the Mac volume. How could a Lisa owner tell whether the virtual disks had changed?

P03H added a checksum for each STAR. It read records in logical block order and included the stored tags. The same disk could move to a different position and keep its checksum. A fast **Check Card Layout** still looked at headers and a sample of boot records. It took a full read to check the rest of the disk.

Justin made a verified backup and wrote it to a spare card. Now three long strings filled the result window. P03H1 put each SHA-256 on its own monospaced line and gave the Mac the job of comparing the values.

![P03H1 shows a different whole-image hash and two matching STARs for backups ending in 114948 and 122452.](figures/h1-two-backups.png)

*These are two backups. The [415-byte measurement](SOURCES.md#the-five-sectors) used the rebuilt reference and the first of these backups. The second comparison gave the same verdict about the disks.*

Justin tried three cases on Golden Gate.

| Image A compared with… | Whole file | Even and Odd in place | What the user learned |
| --- | --- | --- | --- |
| Its Finder duplicate | Match | Both match | The two files are identical. |
| A later backup | Different | Both match | The changed bytes lie outside the two disk payloads. |
| A copy with the disks exchanged | Different | Both different | Each disk matches the opposite target. |

![The Finder copy passes all three checks. The duplicate filename is visible in the dark-mode result.](figures/h1-duplicate.png)

*The Finder copy was the control. It earned the green check. The blue information symbol above meant there was a difference to explain.*

The swap exposed a problem with the wording. “Different” was true at each position, yet it suggested two disks had changed. In RC1 the panels would follow each disk across the swap and tell the reader where it went.

## Two source disks, both numbered zero

**P03I RC1, P03I1 and P03I2 RC2**

RC1 followed swapped disks between images and tightened the checks before a write. A healthy first header could no longer carry a questionable second header through the preview. The review showed the device and capacity. It required a typed confirmation and treated Return as cancel.

Then the [Odyssey XL](../odyssey-xl/HISTORY.md) and Vortex XL releases arrived. Each standalone image put its program on Target 0. Justin picked the first disk from each file and gave them different places in a new draft.

![RC1 draft. Odyssey is on the left, Vortex on the right. Both source descriptions say Target 0.](figures/rc1-build.png)

*Both “Target 0” lines were correct. Each described the source file. The headings above them described the destinations. Later labels made the word “Source” explicit.*

RC1 recognized boot markers in both positions. Justin saved the 20,022,272-byte file and wrote it to a card. The saved result and the verified write showed the same three checksums.

![RC1 reports read-back verification, safe ejection and separate SHA-256 values for the file and both disks.](figures/rc1-write.png)

*A successful read-back and a confirmed ejection are two distinct results.*

![RC1 compares the Odyssey and Vortex pair with a later backup. The file differs while both disks match.](figures/rc1-compare.png)

*The same pattern returned with the final programs. This screen alone cannot tell us how many bytes changed or exactly where.*

P03I1 rehearsed the pairing offline with Odyssey XL P19 and Vortex XL P10. P03I2 checked the final 1.0 releases against their tagged ProFile originals and recognized their boot records by name. Justin reported that RC2 passed on Golden Gate. He booted Odyssey XL and Vortex XL on his Macintosh XL and shut down cleanly from each.

## The copy that people would open

**Community 1.0 · Build 1000 · December 27**

The release kept the tested P03I2 transfer engine, setup logic, disk formats, comparison and XL recognition. The remaining work was to get the app from a developer’s Mac to someone else’s Applications folder.

A preflight script reported a missing architecture immediately after compiling the Intel and Apple silicon code. The diagnostic just above it read `-verify_arch requires exactly one input file`. The script had called the tool incorrectly. Checking `lipo -archs` showed both `x86_64` and `arm64`. The missing architecture had been a false alarm.

Justin built and signed the app on Golden Gate with his Developer ID Application certificate and launched the review copy. After Apple notarized the app, he stapled the ticket and checked the signature, ticket and Gatekeeper assessment. He repeated the checks on a fresh extraction of the original app ZIP. Both assessments reported `source=Notarized Developer ID`.

An older Intel Mac running Mojave 10.14.6 showed a circle with a slash. The Intel code was present, but both slices required macOS Ventura 13.0 or later. On the MacBook running Golden Gate, Justin expanded the original app ZIP, moved the app into Applications and opened it without a security dialog. That was the installation he could confirm firsthand.

![Community 1.0 on the MacBook. Manage Card offers setup, troubleshooting or work with local images.](figures/community-1-0.png)

*Community 1.0 with the reader idle. A new user can compare a pair of files before touching a card.*

## Gatekeeper blocked the card helper

**LisaList2 R2 · December 27**

Both test programs required an XLerator. The utility could back up a card for a Lisa without one. The first LisaList2 ZIP left out the two programs and the HTML page with links to a local desktop. The revised guide showed how to use your own disks.

Justin launched the installed app and chose **Write Image to Card…**. A warning appeared. Its title named a file most users would never see.

![Golden Gate reports “Card Session.command” Not Opened over the Manage Card window in Community 1.0.](figures/gatekeeper-card-session.png)

*The original warning. Justin could reproduce it with the read-only **Check Card Layout** button, so he could test the failure without writing a card.*

Both buttons ask Terminal to open the same helper when a card session starts. The app had passed Gatekeeper’s assessment. All 11 files matched the signed release, the helper had execute permission and the stapled ticket validated. Simply launching the app never exercised that step.

The next clue was a difference between the app and the helper. The helper still carried a quarantine attribute on Justin’s Mac. The app bundle itself had none. Inside the original app ZIP, eight small metadata files recorded an earlier Safari download. One belonged to `Card Session.command`.

Omitting those eight records in R2 changed the ZIP checksum. Every file in the app kept its original bytes and permissions, including the helper and the stapled ticket. The app stayed at 1.0, build 1000.

Justin tried **Check Card Layout** again on Golden Gate. This time it worked. He then confirmed the verified backup, write to a spare card, read-back and automatic ejection. The [release checks](SOURCES.md#gatekeeper-and-the-card-helper) now include a real card operation from the downloaded copy.

On December 27, Justin [announced X/ProFile Utility 1.0 on LisaList2](https://lisalist2.com/index.php?topic=934.0). He opened with the story of restoring his first Lisa 2/10 and getting it online with System 7.5.5. He invited questions and bug reports in the same thread.

The first restore had put BLU back on the XL. By RC2, Justin could fly through Odyssey’s starfields, power down and boot straight into Vortex. With R2, a Lisa owner could bring a card of their own and ask the two questions that started with those 415 bytes. Is this the same file? Are these the same disks?

[Install and verify LisaList2 R2](RELEASE.md) · [Check the measurements](SOURCES.md) · [Credits and acknowledgments](../ATTRIBUTION.md#acknowledgments)
