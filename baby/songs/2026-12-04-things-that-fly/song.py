"""Song: "Up, Up, Who Can Fly?" (things that fly). Times in beats."""
BPM = 110
BEAT = 60.0 / BPM

N = {'E4': 64, 'G4': 67, 'A4': 69, 'B4': 71, 'C5': 72, 'D5': 74, 'E5': 76, 'F5': 77, 'G5': 79}

def L(text, notes):
    # text: syllables separated by '|'; '_' marks a space after the syllable
    syl = text.split('|')
    pitched = [n for n in notes if n[0] != 'r']
    assert len(syl) == len(pitched), (text, len(syl), len(pitched))
    assert abs(sum(n[1] for n in notes) - 8) < 1e-9, text
    return {'syl': syl, 'notes': notes}

Q7 = [('G5',1),('E5',1),('F5',.5),('G5',.5),('A4',.5),('C5',.5),('D5',1),('r',3)]
A8 = [('C5',.5),('E5',.5),('G5',.5),('E5',.5),('F5',1),('D5',.5),('E5',.5),('C5',2),('r',2)]
ACT = [('E5',1),('G5',1),('E5',1),('G5',1),('C5',2),('r',2)]
H6 = [('C5',.5),('D5',.5),('E5',1),('G5',1),('E5',1),('D5',2),('r',2)]
H6B = [('C5',.5),('D5',.5),('E5',1),('D5',1),('B4',1),('C5',2),('r',2)]

V1 = [L('Whoosh,_|whoosh,_|who_|is_|in_|the_|sky?', Q7),
      L('A_|kite_|with_|a_|long,_|long_|rib|bon!', A8),
      L('Whoosh,_|whoosh,_|up_|so_|high!', ACT),
      L('Up,_|up,_|in_|the_|blue_|sky!', H6)]
V2 = [L('Float,_|float,_|who_|is_|com|ing_|up?', Q7),
      L('A_|big_|and_|bounc|y_|red_|bal|loon!', A8),
      L('Float,_|float,_|up_|so_|high!', ACT),
      L('Up,_|up,_|in_|the_|blue_|sky!', H6B)]
V3 = [L('Flap,_|flap,_|who_|is_|sing|ing_|there?', Q7),
      L('A_|lit|tle_|blue_|bird_|tweet|ing_|hi!', A8),
      L('Flap,_|flap,_|up_|so_|high!', ACT),
      L('Up,_|up,_|in_|the_|blue_|sky!', H6)]
V4 = [L('Zoom,_|zoom,_|who_|is_|zip|ping_|by?', Q7),
      L('A_|pa|per_|plane_|I_|made_|to|day!', A8),
      L('Zoom,_|zoom,_|up_|so_|high!', ACT),
      L('Up,_|up,_|in_|the_|blue_|sky!', H6B)]
CH = [L('Up,_|up,_|who_|can_|fly?_|Up,_|up,_|high!', [('C5',1),('E5',1),('G5',1),('G5',1),('A4',1),('C5',.5),('D5',.5),('E5',1),('r',1)]),
      L('Kite_|and_|bird_|go_|danc|ing_|by!', [('F5',.5),('F5',.5),('E5',1),('D5',.5),('E5',.5),('D5',1),('C5',2),('r',2)]),
      L('Wave_|your_|arms_|and_|fly_|with_|me,', [('A4',.5),('C5',.5),('D5',1),('E5',.5),('F5',1),('E5',.5),('D5',1),('r',3)]),
      L('Up,_|up,_|high_|as_|high_|can_|be!', [('G5',.5),('F5',.5),('E5',1),('D5',.5),('E5',.5),('D5',1),('C5',2),('r',2)])]
OUT = [L('Whoosh,_|float,_|flap_|and_|zoom,_|up,_|up,_|high!', [('E5',1),('D5',1),('C5',1),('D5',.5),('E5',.5),('G5',1),('E5',1),('C5',1),('r',1)]),
       L('Bye_|bye,_|friends,_|wave_|good|bye_|sky!', [('G5',1),('E5',1),('C5',1),('D5',1),('B4',1),('D5',1),('C5',1),('r',1)])]

VERSE_CH = [['C','C','F','F'], ['G','G','C','C'], ['C','C','G','G'], ['F','G','C','C']]
CHOR_CH = [['C','C','F','F'], ['G','G','C','C'], ['Am','Am','F','F'], ['G','G','C','C']]

# sections: (name, kind, lines, chords per line (4 x 2-beat), theme)
SECTIONS = []
t = 0.0
def add(name, kind, lines, chords, theme, beats=None):
    global t
    b = beats if beats is not None else 8 * len(lines)
    SECTIONS.append(dict(name=name, kind=kind, lines=lines, chords=chords, theme=theme, start=t, beats=b))
    t += b

add('intro', 'intro', [], [['C','C','F','F'], ['G','G','C','C']], 'title', 16)
add('v1', 'verse', V1, VERSE_CH, 'kite')
add('v2', 'verse', V2, VERSE_CH, 'balloon')
add('ch1', 'chorus', CH, CHOR_CH, 'fly')
add('v3', 'verse', V3, VERSE_CH, 'bird')
add('v4', 'verse', V4, VERSE_CH, 'plane')
add('ch2', 'chorus', CH + CH, CHOR_CH + CHOR_CH, 'fly')
add('outro', 'outro', OUT, [CHOR_CH[2], CHOR_CH[3]], 'fly')
add('end', 'end', [], [['C','C','C','C']], 'end', 8)
TOTAL_BEATS = t

def events():
    """Yield melody notes (start_beat, dur, midi, section, line_idx, syl_idx) and chords (start, dur, name)."""
    notes, chords = [], []
    for s in SECTIONS:
        for li, line in enumerate(s['lines']):
            b = s['start'] + 8 * li
            si = 0
            for p, d in line['notes']:
                if p != 'r':
                    notes.append((b, d, N[p], s['name'], li, si)); si += 1
                b += d
        nl = max(1, len(s['lines'])) if s['lines'] else s['beats'] // 8
        for li in range(int(s['beats'] // 8)):
            cl = s['chords'][li % len(s['chords'])]
            for k, c in enumerate(cl):
                chords.append((s['start'] + 8 * li + 2 * k, 2, c))
    return notes, chords
