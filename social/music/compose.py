import mido, random, sys
def make(name, bpm, key, prog, lead_prog, chord_prog, seed, bars=20):
    random.seed(seed)
    mid=mido.MidiFile(ticks_per_beat=480); T=480
    def trk(ch, program):
        t=mido.MidiTrack(); mid.tracks.append(t)
        if ch!=9: t.append(mido.Message('program_change',channel=ch,program=program,time=0))
        return t
    tempo=mido.MidiTrack(); mid.tracks.append(tempo); tempo.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm)))
    ev={}  # ch -> list of (abs, type, note, vel)
    def note(ch,start,dur,n,v):
        ev.setdefault(ch,[]).append((start,1,n,v)); ev[ch].append((start+dur,0,n,0))
    # chords: (root offset, quality)
    Q={'M':[0,4,7],'m':[0,3,7]}
    for b in range(bars):
        root,q=prog[b%len(prog)]; r=key+root; s=b*4*T
        tones=[r+i for i in Q[q]]
        # guitar/keys strum pattern: D . D U . U D U
        pat=[(0,100),(1,80),(1.5,70),(2.5,72),(3,85),(3.5,68)]
        for off,v in pat:
            for k,n in enumerate(tones+[tones[0]+12]):
                note(1,s+int(off*T)+k*12,int(0.45*T),n+12,v-10)
        # bass
        for off,n,d in [(0,r-12,1.5),(1.5,r-12,0.5),(2,r-5,1),(3,r-12,1)]:
            note(2,s+int(off*T),int(d*T*0.9),n,95)
        # drums (start after 2 bars), gentle
        if b>=2 and b<bars-1:
            for beat in range(4):
                note(9,s+beat*T,60,36 if beat in(0,2) else 37,90 if beat in(0,2) else 70)
                for e in (0,0.5): note(9,s+int((beat+e)*T),60,70,55 if e else 70)
        # lead melody from bar 4: chord-tone based, pentatonic
        if 4<=b<bars-2:
            random.seed(seed*100+(b%4)+(0 if (b//4)%2==0 else 10*(b%4==3)))
            scale=[0,2,4,7,9]
            pos=0
            rhythm=random.choice([[1,0.5,0.5,1,1],[0.5,0.5,1,0.5,0.5,1],[1.5,0.5,1,1],[1,1,0.5,0.5,1]])
            for d in rhythm:
                if random.random()<0.15: pos+=d; continue
                if pos==0: n=random.choice(tones)+12
                else: n=key+12+random.choice(scale)+random.choice([0,0,12])
                note(3,s+int(pos*T),int(d*T*0.85),n,88)
                pos+=d
    # final chord
    s=bars*4*T; root,q=prog[0]; r=key+root
    for n in [r+i for i in Q[q]]: note(1,s,4*T,n+12,80)
    note(2,s,4*T,r-12,90)
    for ch,lst in ev.items():
        prg={1:chord_prog,2:33,3:lead_prog}.get(ch,0)
        t=trk(ch,prg); lst.sort(key=lambda x:(x[0],x[1])); last=0
        for a,ty,n,v in lst:
            t.append(mido.Message('note_on' if ty else 'note_off',channel=ch,note=n,velocity=v,time=a-last)); last=a
    mid.save(name)
# track A: sunny acoustic (steel guitar + glockenspiel), 104 bpm, G
make('a.mid',104,55,[(0,'M'),(7,'M'),(9,'m'),(5,'M')],9,25,1)
# track B: warm piano + marimba, 96 bpm, C
make('b.mid',96,48,[(0,'M'),(9,'m'),(5,'M'),(7,'M')],12,0,2)
# track C: bright ukulele-ish (nylon) + vibes, 110 bpm, D
make('c.mid',110,50,[(0,'M'),(5,'M'),(9,'m'),(7,'M')],11,24,3)
