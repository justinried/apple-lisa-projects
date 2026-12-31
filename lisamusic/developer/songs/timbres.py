"""Shared 8-bit tables from the project’s P04H synthesizer.

Four interleaved bass shapes, eight lead/reply gains, and the original
mailbox initialization. These are generated waves, never recordings.
"""
WAVES = bytes.fromhex("""
04 04 04 03 0c 0c 0b 08 13 12 11 0d 17 16 15 11
18 18 17 13 16 17 17 14 12 14 16 14 0d 0f 13 13
07 0a 0f 10 02 05 0b 0e fe 01 07 0c fc fe 04 09
fc fc 01 08 fd fc 00 07 ff fd 00 06 03 ff 01 06
05 01 02 07 08 04 03 07 09 05 05 07 0a 07 06 08
0a 08 06 08 09 08 07 08 07 08 07 08 06 08 07 07
05 08 06 07 04 07 06 06 03 07 05 05 03 06 04 05
02 05 03 04 02 04 03 03 01 03 02 02 00 01 01 01
00 ff ff ff ff fd fe fe fe fc fd fd fe fb fd fc
fd fa fc fb fd f9 fb fb fc f9 fa fa fb f8 fa f9
fa f8 f9 f9 f9 f8 f9 f8 f7 f8 f9 f8 f6 f8 fa f8
f6 f9 fa f8 f7 fb fb f9 f8 fc fd f9 fb ff fe f9
fd 01 ff fa 01 03 00 fa 03 04 00 f9 04 04 ff f8
04 02 fc f7 02 ff f9 f4 fe fb f5 f2 f9 f6 f1 f0
f3 f1 ed ed ee ec ea ec ea e9 e9 ec e8 e8 e9 ed
e9 ea eb ef ed ee ef f3 f4 f4 f5 f8 fc fc fc fd
00 00 00 01 01 01 02 02 00 01 01 02 03 04 05 06
00 01 02 03 05 06 08 09 00 01 03 04 06 08 0a 0c
00 02 03 05 08 0a 0c 0f 00 02 04 06 09 0b 0e 11
00 02 04 07 0a 0c 0f 12 00 02 04 07 0a 0d 10 13
00 02 04 07 0a 0d 10 13 00 02 04 07 0a 0c 0f 12
00 02 04 06 09 0b 0e 11 00 02 03 05 08 0a 0c 0f
00 01 03 04 06 08 0a 0c 00 01 02 03 05 06 08 09
00 01 01 02 03 04 05 06 00 00 00 01 01 01 02 02
00 00 00 ff ff ff fe fe 00 ff ff fe fd fc fb fa
00 ff fe fd fb fa f8 f7 00 ff fd fc fa f8 f6 f4
00 fe fd fb f8 f6 f4 f1 00 fe fc fa f7 f5 f2 ef
00 fe fc f9 f6 f4 f1 ee 00 fe fc f9 f6 f3 f0 ed
00 fe fc f9 f6 f3 f0 ed 00 fe fc f9 f6 f4 f1 ee
00 fe fc fa f7 f5 f2 ef 00 fe fd fb f8 f6 f4 f1
00 ff fd fc fa f8 f6 f4 00 ff fe fd fb fa f8 f7
00 ff ff fe fd fc fb fa 00 00 00 ff ff ff fe fe
""")
MAILBOX = bytes.fromhex("""
00 00 00 a1 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 03 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
af 00 00 00 cb 2f cb 2f cb 2f 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
""")
ENVELOPES = bytes.fromhex("""
01 46 8b ab cf cf ce ce ca ca c9 c9 c9 a9 a4 a4
a5 a6 a7 a7 a6 a6 a6 a6 a5 a5 a5 a5 a0 a0 80 80
64 85 a6 c7 c7 c7 c7 c7 c7 c7 c2 a2 82 61 41 20
85 aa aa aa aa aa 8a 86 86 86 66 65 41 41 20 00
24 6d 8e ae ce ce ce ce ce ce c9 c9 c9 c9 a4 a4
65 86 ab ab a7 a7 a7 a6 a6 a6 a2 a2 a1 81 81 80
86 86 86 86 86 86 86 86 86 65 65 65 61 61 41 41
41 41 41 41 21 20 20 20 20 20 00 00 00 00 00 00
""")
LANTERNS = bytes.fromhex("""
002045658a8aaaaaaaaacfcfcfcfcfcf 8aaacfcfcfcfcfcfcfcfcfcfcfaaaaaa aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa aaaaaaaaaaaaaaaaaaaa8a8a8a656565 00000000000000000000000000000000 65aacfefefefefefcfcfcfcfaaaaaaaa 65656565656565454545454545202020 20202020200000000000000000000000
""")
