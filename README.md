# Ableton Live 11 MIDI Remote Scripts

Unofficial repository for Ableton Live 11.2.11 MIDI Remote Scripts Python sources, by Julien Bayle / Structure Void.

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

These are decompiled sources, cleaned up in December 2026:

- The merge conflict markers that had been in most files since June 2023 are gone. All files now come from Live 11.2.11.
- Every file compiles with Python 3.7, the version Live 11 uses, and imports between the scripts resolve.
- Two decompiler errors were fixed everywhere: `import x.Name as Name` where the original was `from x.Name import Name`, and a missing `*` in calls such as `super().__init__(*a, **k)`.
- 23 files were repaired by hand. For 11 of them, the result was compiled and gives the same bytecode instructions as the original file.

Other files can still contain decompilation errors that Python does not report, such as inverted conditions. Read them as a reference, and keep a copy of your original `MIDI Remote Scripts` folder if you try them in Live.

## Formations en français

Formations finançables, à Marseille ou en ligne : [Ableton Live Suite](https://structure-void.com/formations/ableton-live) et [Max for Live](https://structure-void.com/formations/max-for-live).

## Support

No support is given, only source files. Please don't contact Ableton about this repository.
