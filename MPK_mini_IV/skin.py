from .colors import Basic, Rgb, make_color_for_liveobj

class Skin:

    class DefaultButton:
        Disabled = Rgb.OFF

    class Transport:
        PlayOn = Basic.FULL
        PlayOff = Basic.HALF
        AutomationArmOn = Basic.FULL
        AutomationArmOff = Basic.HALF
        LoopOn = Basic.FULL
        LoopOff = Basic.HALF
        MetronomeOn = Basic.FULL
        MetronomeOff = Basic.HALF
        TapTempoPressed = Basic.FULL
        TapTempo = Basic.HALF
        RecordQuantizeOn = Basic.FULL
        RecordQuantizeOff = Basic.HALF

    class Recording:
        ArrangementRecordOn = Basic.FULL
        ArrangementRecordOff = Basic.HALF
        ArrangementOverdubOn = Basic.FULL
        ArrangementOverdubOff = Basic.HALF
        SessionRecordOn = Basic.FULL
        SessionRecordTransition = Basic.BLINK
        SessionRecordOff = Basic.HALF
        SessionOverdubOn = Basic.FULL
        SessionOverdubOff = Basic.HALF

    class UndoRedo:
        Undo = Basic.HALF
        Redo = Basic.HALF

    class ViewControl:
        TrackPressed = Basic.HALF
        Track = Basic.FULL

    class Device:

        class Bank:
            NavigationPressed = Basic.HALF
            Navigation = Basic.FULL

    class Mixer:
        ArmOn = Rgb.RED
        ArmOff = Rgb.RED_HALF

    class Session:
        SlotRecordButton = Rgb.RED_HALF
        ClipStopped = make_color_for_liveobj
        ClipTriggeredPlay = Rgb.GREEN_BLINK
        ClipTriggeredRecord = Rgb.RED_BLINK
        ClipPlaying = Rgb.GREEN_PULSE
        ClipRecording = Rgb.RED_PULSE
        StopClipTriggered = Rgb.GREEN_BLINK
        StopClip = Rgb.GREEN
        StopClipDisabled = Rgb.GREEN_HALF

    class DrumGroup:
        PadEmpty = Rgb.GREY
        PadFilled = make_color_for_liveobj
        PadSelected = Rgb.WHITE
        PadMuted = Rgb.AMBER
        PadMutedSelected = Rgb.WHITE
        PadSoloed = Rgb.BLUE
        PadSoloedSelected = Rgb.WHITE
