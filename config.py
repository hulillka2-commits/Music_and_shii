# MIDI: (Do: n= 60) f = 440 * 2 **((n - 69) / 12)

def MIDI_(n):
    return (440 * 2 **((n - 69) / 12))

notes = {
    'Do': MIDI_(60),
    'Do_dies': MIDI_(61),
    'Re': MIDI_(62),
    'Re_dies': MIDI_(63),
    'Me': MIDI_(64),
    'Fa': MIDI_(65),
    'So_bimole': MIDI_(66),
    'So': MIDI_(67),
    'La_bimole': MIDI_(68),
    'La': MIDI_(69),
    'La_dies': MIDI_(70),
    'Si': MIDI_(71),
}

note_pad = {
    'a': notes['Do'],
    's': notes['Re'],
    'd': notes['Me'],
    'f': notes['Fa'],
    'g': notes['So'],
    'h': notes['La'],
    'j': notes['Si'],
    'w': notes['Do_dies'],
    'e': notes['Re_dies'],
    't': notes['So_bimole'],
    'y': notes['La_bimole'],
    'u': notes['La_dies'],
}

# calm and sustain phases dgaf about time or vector (consts)

# adsr_phases_params = {
#     'calm': {
#         'aim': 0,
#         'time': 1,
#         'vector': 1,
#             },
#     'attack': {
#         'aim': 1,
#         'time': 0.05,
#         'vector': 1,
#             },
#     'decay': {
#         'aim': 0.3,
#         'time': 0.05,
#         'vector': -1,
#             },
#     'sustain': {
#         'aim': 0.3,
#         'time': 1,
#         'vector': 1,
#             },
#     'release': {
#         'aim': 0,
#         'time': 0.7,
#         'vector': -1,
#             },
#     }



kb_handler = {
    'right': "Up_lpf",
    'left': "Down_lpf",
    'up': "Up_amp",
    'down': "Down_amp",
    'alt': "Wave_change",
    'space': "Change_play",
    'v': "Up_drive",
    'c': "Down_drive",
    'b': "Change_effect",
    'm': "Up_delay",
    'n': "Down_delay",
}



# delayer = {
#     'delay_echo': 0.7,
#     'delay_volume': 1,
#     'delay_feedback': 0.5,
#     'delay_max': 2,  
# }

# synthesizer = {
#     'amp': 0.1,
#     'dB_step': 1,
#     'sample_rate': 44100,
#     'adsr_phases': adsr_phases_params,
#     'lpf': 0.1,
#     'd_lfo': 0.5,
#     'f_lfo': 5,
#     'drive': 0.6,
    
#     # 'delay_params': delayer,
# }

