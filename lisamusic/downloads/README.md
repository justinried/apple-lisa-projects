# LisaMusic developer downloads · P06A2

**Start with the [driver guide](../developer/DRIVER.md).** Follow a single request from a Pascal client to a configurable driver and back. The [browsable source](../developer/) includes the complete lab, tests and build instructions.

| Download | How to use it |
| --- | --- |
| [Printable guide](../developer/LisaMusic_Driver_Guide.pdf?raw=1) | Print one lesson per page. |
| [Offline registration walkthrough](../developer/lab/registration.html?raw=1) | Save the file and open it in a browser. Compare a free slot with an existing driver or a failed registration. The OS replies are simulated. |
| [Developer source ZIP](LisaMusic-Developer-P06A2.zip?raw=1) | Extract the folder and read `README.md`. With Python 3 and Free Pascal installed, run `python3 lab/run.py` from that folder. |
| [Original Git patch](LisaMusic-P06A2-GitHub.patch?raw=1) | Optional for developers working from the [pre-release checkout](https://github.com/justinried/apple-lisa-projects/tree/facbd245d9af650cdb6aedd3cace981955317a49). The current tree already includes the source. |

The ZIP contains the same 69 files as the published P06A2 developer directory. To use the music player on a Lisa, follow the [Beta 2 installation guide](../README.md#get-the-beta-from-lisalist2). The installer is distributed on LisaList2.

## Reproduce the source addition

In a separate checkout of commit `facbd245d9af`, save the patch beside the repository. From the repository root, run these commands.

```sh
git apply --check ../LisaMusic-P06A2-GitHub.patch
git apply ../LisaMusic-P06A2-GitHub.patch
```

The patch adds the developer directory and links it from the LisaMusic page. The download index and the repository homepage links are separate from that original patch.

## SHA-256

```text
1fc9d2dd87894c29151acfa0b5b9e5a2ccc0f302e8d2687675d23bdd7bb9cae3  LisaMusic_Driver_Guide.pdf
288ef595a661579839de8cd3e97b32b4a5cb975dbd7654afb37222fc97ed2df2  registration.html
1fc118e9dbfcb33403e74188cdb4b755bc3f1a33831afcc39a36b4b525ea1e98  LisaMusic-Developer-P06A2.zip
068646f9db9d82d4e431436ca4c59a03bafb7503ba829e2595add996b785500e  LisaMusic-P06A2-GitHub.patch
```

[Credits and terms](../developer/NOTICE.md) · [What was tested](../developer/TESTS.md)
