"""Pack the existing six E2 banks for all five volume levels. One record per selection."""
from pathlib import Path
from syne import render, pack
from card import bank as originals
from volume import lookup
from zlib import crc32
import struct,sys
base=Path(__file__).resolve().parent
def banks():
 data=pack(bytes(0x2500)+originals())
 wave=data[0x2a00:0x2c00]
 for t in range(6):
  bank=data[1792*t:1792*(t+1)]
  for level in range(1,6):
   lut=lookup()[256*(level-1):256*level]
   adjusted=bytes((lut[(x+128)%256]+128)%256 for x in wave)
   image=bank[:1280]+adjusted+bank[1280:1536]
   pcm,seals=render(image)
   if level==5:
    assert wave==adjusted and seals==bank[1536:1536+len(seals)]
   yield image+seals.ljust(256,b'\0')

def make():
    records = list(banks())
    assert len(records) == 30 and all(len(x)==2304 for x in records)
    return b''.join(records), b''.join(struct.pack('>I',crc32(x)) for x in records)
