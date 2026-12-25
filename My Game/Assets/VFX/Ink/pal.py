"""Palettes for the drawn sets. use(name) swaps strand.C, so every brush of the Flame Arrow paints in the class colour.
NEON[name] = what the vertex colour has to be so that Neon shows the screen colour (curve measured on the Fuga set)."""
import strand, numpy as np
FUGA=dict(strand.C)
PAL=dict(
 fuga=FUGA,
 ryu=dict(deep=(8,6,58),red=(20,20,150),ember=(40,74,250),orange=(74,122,255),amber=(112,166,255),gold=(160,206,255),cream=(214,236,255),white=(248,252,255),mag=(170,110,255),mint=(110,240,255)),
 kashimo=dict(deep=(2,14,54),red=(4,58,160),ember=(12,132,232),orange=(20,170,255),amber=(84,208,255),gold=(140,232,255),cream=(206,248,255),white=(248,255,255),mag=(150,130,255),mint=(150,255,230)),
 # (user, 2026-12-23: "it should be purple", then "a little more pink"; Roblox shows it bluer than the preview, 23 Dec) the beast: orchid, white inside, a dark violet rim, and here and there the blue of his own lightning
 amberb=dict(deep=(48,4,58),red=(124,10,148),ember=(188,30,226),orange=(214,62,246),amber=(230,112,255),gold=(240,158,255),cream=(251,220,255),white=(255,248,255),mag=(120,225,255),mint=(255,110,206)),
 choso=dict(deep=(26,0,8),red=(66,0,14),ember=(112,0,18),orange=(156,4,24),amber=(204,20,36),gold=(244,66,60),cream=(255,134,116),white=(255,206,190),mag=(150,20,90),mint=(255,110,60)),
 # for sets that are tinted with Part.Color: these are the numbers themselves (255 = exactly the tint, less = darker), no curve
 tintraw=dict(deep=(96,96,96),red=(150,150,150),ember=(206,206,206),orange=(255,255,255),amber=(255,255,255),gold=(255,255,255),cream=(255,255,255),white=(255,255,255),mag=(255,255,255),mint=(255,255,255)),
 # ink on paper, and one colour (Shared.MangaPanel): the numbers themselves
 mangaraw=dict(deep=(8,8,10),red=(8,8,10),ember=(8,8,10),orange=(150,150,154),amber=(214,60,242),gold=(255,255,255),cream=(255,255,255),white=(255,255,255),mag=(8,8,10),mint=(196,196,200)),
 # black fire with an edge of light. voidraw: numbers that Part.Color multiplies; void: the same in pink, to look at
 voidraw=dict(deep=(34,34,34),red=(8,8,8),ember=(16,16,16),orange=(6,6,6),amber=(98,98,98),gold=(176,176,176),cream=(236,236,236),white=(255,255,255),mag=(255,255,255),mint=(236,236,236)),
 void=dict(deep=(44,6,30),red=(8,2,10),ember=(20,6,20),orange=(9,4,12),amber=(142,16,74),gold=(236,44,124),cream=(255,96,164),white=(255,214,232),mag=(255,214,232),mint=(255,96,164)),
 # her blade: black steel, a light behind it that is pink, white where it is thinnest
sukuna=dict(deep=(46,0,8),red=(8,4,6),ember=(70,4,12),orange=(9,5,8),amber=(156,10,26),gold=(236,40,48),cream=(255,206,198),white=(255,250,246),mag=(255,90,90),mint=(255,150,140)),
kamo=dict(deep=(44,0,8),red=(16,2,6),ember=(78,2,14),orange=(20,3,8),amber=(150,8,26),gold=(232,30,44),cream=(255,126,112),white=(255,238,230),mag=(255,90,90),mint=(255,200,180)),
# weight: violet light on black, magenta edge, stone (mint)
yuki=dict(deep=(28,6,66),red=(54,14,122),ember=(84,28,184),orange=(12,3,30),amber=(128,58,250),gold=(186,136,255),cream=(224,204,255),white=(252,248,255),mag=(216,84,246),mint=(92,82,128),s_ink=(8,2,20)),
# a machine: cyan and white, steel (s_*: arm_draw), dark blue in the shade
mecha=dict(deep=(6,20,52),red=(14,58,124),ember=(18,104,196),orange=(34,164,255),amber=(40,150,240),gold=(84,220,255),cream=(190,246,255),white=(250,255,255),mag=(255,150,40),mint=(150,166,186),s_ink=(8,12,26),s_lo=(38,48,68),s_mid=(76,92,120),s_hi=(126,146,176),s_top=(196,212,232)),
# paper, print, and the edge that burns; mag = the red of a stamp
reggie=dict(deep=(70,16,4),red=(52,40,38),ember=(206,58,10),orange=(30,24,24),amber=(255,122,30),gold=(255,198,84),cream=(244,230,200),white=(255,251,240),mag=(214,34,30),mint=(196,176,142)),
mai=dict(deep=(60,26,4),red=(28,24,30),ember=(196,84,12),orange=(26,22,28),amber=(255,150,40),gold=(255,206,96),cream=(255,240,196),white=(255,253,244),mag=(70,255,214),mint=(180,255,236)),
 kagari=dict(deep=(52,6,30),red=(10,3,12),ember=(24,7,22),orange=(9,4,13),amber=(150,16,78),gold=(240,46,128),cream=(255,120,180),white=(255,248,252),mag=(255,214,232),mint=(255,96,164)),
 # the sea of the domain, drawn: white, a turquoise shadow, a deep line
 water=dict(deep=(8,84,150),red=(22,150,196),ember=(104,206,230),orange=(196,238,248),amber=(140,226,242),gold=(170,236,248),cream=(248,254,255),white=(255,255,255),mag=(200,240,255),mint=(150,234,250)),
 # his fists
 # (the colours of the picture he sent on 2026-12-24, measured: violet skin, orchid edge, nearly white where the light sits)
 iwao=dict(deep=(30,10,31),red=(86,36,82),ember=(121,50,112),orange=(152,66,144),amber=(196,110,194),gold=(228,162,234),cream=(241,216,247),white=(253,243,255),mag=(214,130,222),mint=(236,192,242)),
 # the one without magic: steel, its violet echo, broken air, dust
 # a man who is too quick for the eye: his own darks and whites, no colour (user, 2026-12-24: "like hes a blur instead of just purple outlines")
 kuroblur=dict(deep=(22,22,28),red=(46,47,55),ember=(84,86,96),orange=(206,210,218),amber=(150,153,163),gold=(212,215,222),cream=(238,240,245),white=(255,255,255),mag=(150,153,163),mint=(226,228,234)),
 kurosteel=dict(deep=(30,28,42),red=(62,58,84),ember=(98,91,129),orange=(208,213,224),amber=(166,161,196),gold=(215,220,226),cream=(240,243,248),white=(255,255,255),mag=(166,161,196),mint=(226,222,246)),
 kuroghost=dict(deep=(30,28,42),red=(56,50,80),ember=(98,91,129),orange=(136,128,176),amber=(166,161,196),gold=(196,190,226),cream=(236,232,250),white=(255,255,255),mag=(166,161,196),mint=(226,222,246)),
 kuronull=dict(deep=(26,36,48),red=(48,64,78),ember=(70,90,104),orange=(180,228,244),amber=(140,188,203),gold=(197,240,255),cream=(228,249,255),white=(255,255,255),mag=(140,188,203),mint=(197,240,255)),
 kurostone=dict(deep=(48,45,40),red=(89,85,78),ember=(138,131,121),orange=(226,222,212),amber=(196,190,176),gold=(231,228,220),cream=(247,245,240),white=(255,255,255),mag=(196,190,176),mint=(231,228,220)),
 kurosmoke=dict(deep=(112,108,116),red=(134,129,138),ember=(162,157,165),orange=(200,196,202),amber=(216,212,217),gold=(233,230,233),cream=(247,245,247),white=(255,255,255),mag=(210,206,212),mint=(233,230,233)),
 kurorock=dict(deep=(40,36,42),red=(86,80,88),ember=(122,115,122),orange=(162,154,160),amber=(188,180,186),gold=(216,208,211),cream=(236,230,232),white=(255,255,255),mag=(170,163,170),mint=(216,208,211)),
 grey=dict(deep=(26,26,30),red=(70,70,76),ember=(112,112,118),orange=(140,140,146),amber=(172,172,178),gold=(204,204,208),cream=(232,232,236),white=(255,255,255),mag=(170,170,176),mint=(210,210,214)),
)
# screen value -> Neon input, from the calibrated pairs of export_all.NE
_S=[0,2,6,8,16,22,26,36,44,58,66,78,104,112,128,138,158,170,190,204,222,234,242,250,252,255]
_N=[14,20,30,34,40,56,59,62,67,72,75,79,86,88,92,94,99,101,109,114,118,127,142,152,176,215]
def neon(c): return tuple(float(np.interp(v,_S,_N)) for v in c)
def use(name,screen=True):
    p=PAL[name]; strand.C.clear(); strand.C.update(p if screen or name.endswith('raw') else {k:neon(v) for k,v in p.items()})
class pal:
    def __init__(s,n,screen=True): s.n=n; s.k=screen
    def __enter__(s): s.o=dict(strand.C); use(s.n,s.k)
    def __exit__(s,*a): strand.C.clear(); strand.C.update(s.o)
