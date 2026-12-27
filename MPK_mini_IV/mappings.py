

def create_mappings(_):
    mappings = {}
    mappings["Legacy"] = dict(main_mode_button="main_mode_button")
    mappings["Display_Status"] = dict(query_control="display_status_query_element",
      reply_control="display_status_reply_element")
    mappings["Transport"] = dict(loop_button="loop_button",
      play_toggle_button="play_button",
      play_pause_button="play_button_with_shift",
      tap_tempo_button="tap_tempo_button",
      metronome_button="tap_tempo_button_with_shift",
      record_quantize_button="record_button_with_shift",
      automation_arm_button="overdub_button_with_shift")
    mappings["View_Based_Recording"] = dict(record_button="record_button",
      overdub_button="overdub_button")
    mappings["Undo_Redo"] = dict(undo_button="undo_button",
      redo_button="undo_button_with_shift")
    mappings["View_Control"] = dict(prev_track_button="minus_button",
      next_track_button="plus_button",
      scene_encoder="encoder")
    mappings["Device_Navigation"] = dict(scroll_encoder="encoder_with_shift")
    mappings["Session"] = dict(selected_scene_launch_button="encoder_push_button",
      stop_all_clips_button="shifted_pad_0")
    mappings["Pad_Modes"] = dict(mode_selection_control="pad_mode_element",
      drum=dict(component="Drum_Group", matrix="pads"),
      session=dict(component="Session_2", clip_launch_buttons="pads"),
      mixer=dict(modes=[
     dict(component="Session", stop_track_clip_buttons="pad_bank_a_row_0"),
     dict(component="Mixer", arm_buttons="pad_bank_a_row_1"),
     dict(component="Session_2", stop_track_clip_buttons="pad_bank_b_row_0"),
     dict(component="Mixer_2", arm_buttons="pad_bank_b_row_1")]))
    mappings["Knob_Modes"] = dict(cycle_mode_button="encoder_push_button_with_shift",
      support_momentary_mode_cycling=False,
      device=dict(component="Device",
      parameter_controls="knobs",
      prev_bank_button="minus_button_with_shift",
      next_bank_button="plus_button_with_shift"),
      mixer=dict(component="Target_Channel_Strip",
      pan_control="knobs_raw[0]",
      volume_control="knobs_raw[4]",
      send_controls="send_knobs",
      prev_send_index_button="minus_button_with_shift",
      next_send_index_button="plus_button_with_shift"))
    return mappings
