# Ableton Live 11 MIDI Remote Scripts

Unofficial repository for Ableton Live 11.3.43 MIDI Remote Scripts Python sources, by Julien Bayle / Structure Void.

## Sources for the other versions of Live

| Live version | Repository |
| --- | --- |
| Live 12 | [AbletonLive12_MIDIRemoteScripts](https://github.com/gluon/AbletonLive12_MIDIRemoteScripts) |
| Live 11 | this repository |
| Live 10.1 | [AbletonLive10.1_MIDIRemoteScripts](https://github.com/gluon/AbletonLive10.1_MIDIRemoteScripts) |
| Live 9.6 | [AbletonLive9_RemoteScripts](https://github.com/gluon/AbletonLive9_RemoteScripts) |

## Documentation

The unofficial documentation these scripts never had: [midiremotescripts.structure-void.com](https://midiremotescripts.structure-void.com?utm_source=github&utm_medium=readme&utm_campaign=live11)

It covers the Live Object Model from Live 9 to Live 12 ([Live 11 reference](https://midiremotescripts.structure-void.com/reference/live11/Live.Application.runtime/)), the framework itself, and how to go from an idea to a working script.

## Controlling Live from other software

If you want to control Live rather than write a Remote Script, have a look at [LiveOSCQuery](https://github.com/gluon/LiveOSCQuery). It is a free and open source Remote Script that exposes Live as an OSCQuery server, for Live 12.1 and later ([more about it](https://structure-void.com/tools/liveoscquery/)).

## State of the sources

These are the sources of the MIDI Remote Scripts of Live 11.3.43 (build 2025-10-06), rebuilt in December 2026 and checked against the bytecode that Live ships. They replace the Live 11.2.11 sources this repository held before.

The judge is the bytecode, never a decompiler. A function is called proven only when its source, compiled with Python 3.7, the version Live 11 uses, gives exactly the same instructions as the original `.pyc` file, jump targets included.

| | Proven | Total | |
| --- | --- | --- | --- |
| Functions | 16043 | 16043 | 100 % |
| Class bodies | 2592 | 2592 | 100 % |
| Module-level code | 1321 | 1321 | 100 % |

- All 1321 compiled scripts of Live 11.3.43 have their source file here, and no other Python file is left: 199 files are new, and 15 files of the 11.2.11 tree that this version no longer has were removed.
- Every file compiles with Python 3.7, and imports between the scripts resolve.
- No function is left unverified in this version. A function that could not be proven would carry the comment `# unverified: does not match the original bytecode` above it.
- The candidates came from uncompyle6 3.9.1, decompyle3 3.9.1 and the earlier sources of this repository. They were merged function by function, each one accepted only on an exact bytecode match. About 210 units in 104 files that no candidate got right were then rewritten by hand from the disassembly, under the same judge.
- The earlier sources included the fixes of [hdavid](https://github.com/hdavid) on `_Framework`, `_Generic` and `ableton/v2/base`, from [pull request #19](https://github.com/gluon/AbletonLive11_MIDIRemoteScripts/pull/19).

Limits:

- A proof is about compiled instructions. It is not a test inside Live: these sources have not been run in Live. Keep a copy of your original `MIDI Remote Scripts` folder if you try them.
- Comments and docstrings are not in the compiled scripts and cannot be recovered. `assert` statements, if the original sources had any, are lost in the same way.
- Local names are those of the bytecode. Layout, line breaks and the choice between two forms that compile to the same instructions are not Ableton's.
- One trace of removed code is known and not recovered: in `Push2/spectral.py`, the original `SpectralDeviceDecorator.options` lists two names, `_additional_parameters` and `register_disconnectable`, that none of its instructions use.
- The files that are not Python (`Preset.syx`, `Setup.syx`, the texts in `_Tools`, the Push 2 firmware) were not updated and are not those of Live 11.3.43.
- The check was run on macOS (Apple Silicon) with CPython 3.7.17.

A decompilation of Live 11.3.12 by [Ideae](https://github.com/Ideae) can be read in [pull request #12](https://github.com/gluon/AbletonLive11_MIDIRemoteScripts/pull/12).

## Formations en français

Formations finançables, à Marseille ou en ligne : [Ableton Live Suite](https://structure-void.com/formations/ableton-live) et [Max for Live](https://structure-void.com/formations/max-for-live).

## Support

No support is given, only source files. Please don't contact Ableton about this repository.
