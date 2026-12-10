"""b05 material direction and structural corrections; no source/catalog mutation."""
import math
import numpy as np
from dataclasses import replace
from types import MappingProxyType
import decade_objects_b05_46 as base
from decade_objects_b02_46 import _Builder
VERSION='46.visual.2'
PALETTE_ROWS=r"""
cylinder_phonograph|9C4A2E|C79539|241D1B
wire_recorder|E5D9BC|A83E31|272B30
reel_tape_recorder|D14D35|E7DFCE|202024
cassette_deck|2B3039|DE9235|D8D6CA
vinyl_turntable|F0E6CF|CA443A|171B1C
record_cutting_lathe|247449|E8DAB8|202B27
wax_audio_cylinder|815029|D4A266|2C201A
vinyl_record|15171B|E8507C|A5A8AD
compact_audio_cassette|EFA6BE|34333F|B84364
open_audio_tape_reel|E36C28|C6C8C4|3E2921
studio_microphone|24232B|D2A650|B4B7C1
parabolic_microphone|EDE5CF|DA4B30|24282D
binaural_dummy_head|A46746|2C353C|E7D7B8
microphone_pop_filter|DE4F8B|24252B|858A95
microphone_shock_mount|3774C5|D6DADE|242933
headphones|84B854|E5DCC7|222720
horn_loudspeaker|ED7132|F1E1B5|313437
jukebox|DE434B|F2D89B|303544
audio_mixing_console|293C79|E3E6E1|C84939
audio_patchbay|ECE5CE|C34A36|33373E
graphic_equalizer|4F5260|F29A3D|D5DBDC
tube_preamplifier|6C303E|C99856|282329
power_audio_amplifier|E3E7E6|21282D|D83E33
plate_reverb|338A51|B9C4C9|272F2B
spring_reverb|C35729|C8C8C0|282421
tape_splicing_block|B7BBC0|3952A2|242733
vu_meter|D39842|F2E5BC|2C2E33
audio_stagebox|D6412D|21262C|B8C2C7
acoustic_diffuser|E9C293|A45038|384E67
acoustic_absorber|22262C|D14F3D|BABCB4
megaphone|F3EEE1|D82F37|2E3339
clapperboard|1F252E|F3EEE2|CC3F39
camera_dolly|D84935|CCD4D4|292D33
camera_jib|234BA8|E6DFCC|242B37
camera_slider|F0A22B|292F38|C6CDD0
steadicam_rig|31383F|C55284|D7DCDD
camera_blimp|758353|E7D9B9|222A22
matte_box|29272F|D69B42|BDC4CA
follow_focus|EADCC0|CE473A|32343C
teleprompter|3F3653|D5DCD9|20252D
film_rewind_bench|A3452E|D0C4A9|242B31
film_splicer|D78422|EAE7D8|34343C
film_editing_viewer|9CAFB3|AF3349|222C32
optical_printer|3B7653|D7D9D4|262E2B
film_development_tank|292D39|E53E43|D5DAD7
animation_rostrum|AD7947|F2E2BB|244982
multiplane_animation_camera|C83747|E1D6BE|283B69
zoetrope|63422F|D99C3D|241F24
praxinoscope|F1E4C9|B84657|A4BCC6
fresnel_stage_lantern|E1A22E|252D37|CACFD0
ellipsoidal_spotlight|314B86|D3D8DE|2A2930
barn_door_light_modifier|222831|C94532|B6BEC6
gobo_wheel|BBBCB8|6C3F85|292F39
stage_color_scroller|D6688C|DDD8C9|252735
fog_machine|E6DECE|B92E39|2A2D34
bubble_machine|3971BD|E9C46A|24313E
snow_machine|E4ECEB|3F8E6C|293841
stage_fly_counterweight|8E4D36|C4C6BD|24292C
theatre_trapdoor|B38A57|C1443C|2A2D32
revolving_stage|A14455|D3B88B|2A3542
scenery_flat|76A68C|DBC99D|59462F
cyclorama|E6BDB0|DDE7E5|5A7691
blast_furnace|A94E35|D1C5AF|3D3530
cupola_furnace|E8D7AD|C75134|35373A
bessemer_converter|3B5EA3|D2D5D0|282F3D
electric_arc_furnace|D4523F|D2C6A8|313437
continuous_caster|307954|EDC05D|26332D
rolling_mill|DC9B26|315184|C8CDD0
metal_extrusion_press|B6465A|DDD3B8|2C3037
wire_drawing_bench|E3E5DB|237A63|333A3F
forging_power_hammer|2D4A8D|D8AD50|262A30
sheet_metal_guillotine|DA5D2A|DCD9C7|2C3537
press_brake|62A778|E2D8BE|303936
metal_spinning_lathe|85969F|A94F34|2D3239
injection_molding_machine|E6C632|3C444E|D1D6D6
blow_molding_machine|E4E6DB|CC3F54|374249
rotational_molding_machine|C46E2E|E8DEC6|324B72
vacuum_thermoformer|5B448F|E7DBBE|2D2D35
rubber_calender|C83B39|D4D7D1|2A3034
vulcanizing_press|2D8156|DCC980|313B32
glass_lehr|5B7FA8|E8E3D3|333F4C
float_glass_bath|D3C7AD|448D8C|313B3D
paper_pulper|E7D5B3|3A72A9|303D46
paper_machine|44735C|E7E6D3|303837
corrugator|BF772A|E4CDA1|3D3F41
cement_rotary_kiln|B74B38|D3B77E|373E40
ball_mill|33568D|DCB654|242F38
industrial_cyclone|DCA42C|E2E4D8|31383C
filter_press|C2D3CF|BA3D4D|364644
spray_dryer|DDDED4|6D488D|34373E
distillation_column|875C42|B7D0D3|313B3F
powder_ribbon_blender|3D7CBA|DBC38A|283946
screw_conveyor|DA6136|E1DCC7|30373B
mooring_capstan|AE373C|C2CBD0|252D32
anchor_windlass|D8DDCF|356D58|2E3432
mooring_bitts|282D34|E5B345|B7C0C3
roller_fairlead|2D5D9E|E6D5A8|31363E
panama_chock|A7B7B9|B25736|313B41
quick_release_mooring_hook|F1B528|BE3F33|30373C
pneumatic_marine_fender|20252A|B5B9B9|3D4448
marine_loading_arm|EAE2CA|C04439|35404B
ship_gangway|CDD5D2|3975A6|B18240
pilot_rope_ladder|9A6037|D5B77B|362C23
lifeboat_davit|E36B2B|D6DBD6|34424D
dry_dock|B8B4A5|725C46|324D68
hydrophone_array|5F6294|E8B943|27333D
ship_lift_platform|2D6D8B|E5BD58|2B3B45
slipway_cradle|B24739|CEB389|333A3E
floating_pontoon|597349|D5BB85|2B3938
navigation_buoy|D93630|F3D8A8|2E383C
radar_reflector|D2D8D5|E18A37|32404B
oil_spill_boom|E48620|312F2B|BFC8C6
weir_oil_skimmer|E3D6AF|427EA9|2D4148
dredge_cutterhead|BF4936|DCBD73|3B4042
dredge_draghead|354E82|DDA64B|313A43
subsea_manifold|D9B735|287F6B|3E4540
subsea_christmas_tree|E4E3D1|CE5538|37473D
diving_bell|D7832D|ECE5CD|333B42
decompression_chamber|E7E4D4|A64253|343C42
rov_tether_management|9C4F83|E5C368|263743
acoustic_release|D8BC35|2D689C|354046
cable_plough|397653|D3AD65|354138
subsea_cable_repeater|BBC8CD|E56632|2B353C
seawater_intake_screen|879791|D2BA7C|35413E
"""
PALETTES={k:(a,w,d) for k,a,w,d in (line.split('|') for line in PALETTE_ROWS.strip().splitlines())}
assert set(PALETTES)==set(base.SUBJECTS)
COLORS=MappingProxyType({k:'#'+v[0] for k,v in PALETTES.items()})
SUBJECTS=MappingProxyType({k:replace(s,color=COLORS[k]) for k,s in base.SUBJECTS.items()})
FEATURES={}
RECIPES={
'dry_dock':'B 0 -24 0 93 9 61 a;B 0 -4 -28 93 36 7 a;B 0 -16 28 93 12 7 a;B -43 -4 0 7 36 53 a;DOCKBLOCKS;B 44 -16 0 5 12 55 w;DOCKSTAIRS;R -40 17 -29 40 17 -29 1 m',
'press_brake':'B -29 -2 -6 15 64 31 a;B 29 -2 -6 15 64 31 a;B 0 29 -6 73 10 32 a;B 0 -33 -6 79 9 43 a;B 0 4 5 56 24 13 w;BENDDIE;BENTWORK;R -22 35 -6 -22 45 -6 3 m;R 22 35 -6 22 45 -6 3 m;B -34 2 14 12 19 5 d',
'wire_recorder':'B 0 -23 0 49 12 37 a;B -15 -6 0 13 24 31 a;R -15 8 0 -15 17 0 3 m;SINGLESPOOL -15 21 0 13 17;B 14 -9 0 15 16 19 w;R -3 17 6 12 0 6 .5 m;R 12 0 6 12 -6 6 .5 m;B 14 2 0 8 9 10 d;B 0 -21 21 28 8 2 w;DIAL -15 -22 23 4 d;DIAL 15 -22 23 4 d;B 22 -24 0 11 8 27 d',
'horn_loudspeaker':'RECTHORN;B 0 -22 -10 31 12 25 d;R 0 -27 -8 0 -38 -8 3 m;B 0 -42 -8 47 6 34 w',
'audio_stagebox':'B 0 -4 0 53 26 38 a;TOPSOCKETS;R 0 -4 -20 0 -4 -33 4 d;T 0,-4,-33/17,-7,-39/31,-12,-28/23,-16,-13 3.5 d;B -28 -4 0 4 17 24 w;B 28 -4 0 4 17 24 w',
'acoustic_absorber':'B 0 0 0 57 77 5 w;FOAMPYRAMIDS;B -30 0 6 4 80 18 a;B 30 0 6 4 80 18 a;B 0 -41 6 64 4 18 a;B 0 41 6 64 4 18 a',
'film_development_tank':'L 0 0 0 0,-27/22,-27/22,19/20,23/0,23 a;C 0 25 0 25 5 d;C 0 31 0 7 8 w;O 0 -10 0 23 1 m xz;FILMREEL 34 0 0;B 0 -8 23 25 11 1 w',
'camera_blimp':'BLIMPSHELL;R 0 0 16 0 0 32 9 w;O 0 0 33 8 1 m xy;B 26 2 0 5 14 14 w;T -15,28,0/-15,34,0/15,34,0/15,28,0 2 m;B 0 -26 0 35 6 27 w',
'fresnel_stage_lantern':'B 0 2 0 37 35 35 a;FRESNEL 0 2 19 15;B -23 -9 0 4 33 7 w;B 23 -9 0 4 33 7 w;R -23 -24 0 23 -24 0 2 w;R 0 -24 0 0 -34 0 2 m;O 0 -37 0 5 1 m xy;FINS 0 21 -2 8 31 25 d;LANTERNFLAPS',
'ellipsoidal_spotlight':'R 0 0 -27 0 0 4 15 a;R 0 0 4 0 0 33 10 w;O 0 0 35 11 2 m xy;E 0 0 35 8 8 1 v;B -19 -8 -13 4 31 6 a;B 19 -8 -13 4 31 6 a;R -19 -23 -13 19 -23 -13 2 m;R 0 -23 -13 0 -35 -13 2 m;SHUTTERHANDLES;T 0,9,-25/0,30,-33/17,27,-35 1.5 d',
'fog_machine':'B 0 -9 0 58 25 37 a;B 0 9 0 39 11 31 d;R -14 16 0 14 16 0 2 m;R -14 13 0 -14 16 0 2 m;R 14 13 0 14 16 0 2 m;R 0 -5 19 0 -5 36 6 m;O 0 -5 37 5 1 d xy;G -22 -7 20 4 1 5 0 2 11 1 w;B 20 6 -5 10 5 14 w;T 0,-8,-19/0,-17,-33/18,-17,-36 1.7 d',
'snow_machine':'SNOWBLOWER;B -22 -20 0 23 11 37 d;T -27,17,-7/-27,28,-7/-7,28,-7/-7,17,-7 2 m;B -20 7 -17 19 17 13 a',
'cupola_furnace':'C 0 2 0 15 67 a;C 0 38 0 19 6 w;R -11 -31 -11 -11 -43 -11 3 m;R 11 -31 -11 11 -43 -11 3 m;R -11 -31 11 -11 -43 11 3 m;R 11 -31 11 11 -43 11 3 m;B 0 19 16 15 18 3 d;O 0 -9 0 18 3 w xz;T 18,-9,0/29,-9,0/29,-25,0 4 m;B 0 -24 16 13 7 7 w;T 0,-26,16/0,-33,36 3 g',
'spray_dryer':'L 0 0 0 5,-31/5,-19/29,2/29,23/22,32/0,32 a;C 0 37 0 10 10 w;T -12,42,0/-31,42,0/-31,21,0 5 m;T 27,13,0/40,13,0/40,-12,0 4 m;C 40 -20 0 8 15 w;R -23 -34 -15 -23 0 -15 2 m;R 23 -34 15 23 0 15 2 m;O 0 24 0 28 1 d xz',
'ball_mill':'MILLDRUM;B -28 -27 0 15 13 41 m;B 28 -27 0 15 13 41 m;R -31 0 0 -44 0 0 5 m;B -47 -6 0 17 21 23 w;O -25 0 0 23 2 w yz;O 25 0 0 23 2 w yz',
'powder_ribbon_blender':'B 0 -15 0 65 5 34 a;B 0 -4 -17 65 22 4 a;B -31 -4 0 4 22 34 a;B 31 -4 0 4 22 34 a;WIDERIBBON;R -36 -3 0 36 -3 0 2 m;B 43 -5 0 15 17 23 w;B -25 -30 0 7 26 31 a;B 25 -30 0 7 26 31 a',
'panama_chock':'B 0 -25 0 74 7 35 a;SOLIDCHOCK;T -39,-7,9/-14,-1,9/11,-1,9/40,13,9 2.3 w',
'diving_bell':'L 0 0 0 25,-25/25,-15/18,25/12,31/0,31 a;O 0 -24 0 25 2 m xz;O 0 38 0 7 1.8 m xy;DIAL -10 6 18 8 w;DIAL 10 6 18 8 w;R -21 -26 -16 -21 29 -16 2 m;R 21 -26 -16 21 29 -16 2 m;R -21 29 -16 21 29 -16 2 m;T 12,30,0/22,40,0/35,36,0/38,21,0 2.5 d;BELLENTRY',
'subsea_christmas_tree':'B 0 -33 0 57 7 41 a;C 0 -3 0 8 52 m;R -27 2 0 27 2 0 6 m;R 0 19 -17 0 19 17 5 m;VALVE -21 2 8 7;VALVE 21 2 8 7;VALVE 0 20 21 6;B 0 33 0 21 13 19 w;TREECAGE;B 18 -7 -13 14 19 9 d',
}
POSES={'wire_recorder':(.06,.38,.17),'horn_loudspeaker':(.05,.46,.16),'megaphone':(-.48,1.02,.20),'wax_audio_cylinder':(.76,.32,.55),'spring_reverb':(.15,.82,.18),'tape_splicing_block':(-.16,.62,-.25),'film_development_tank':(.06,.51,.17),'camera_blimp':(.12,.54,.18),'teleprompter':(.03,.30,.69),'press_brake':(.05,.39,.73),'snow_machine':(.08,.46,.15),'cupola_furnace':(-.06,.35,-.12),'spray_dryer':(.06,.49,.12),'panama_chock':(.10,.60,.16),'diving_bell':(-.05,.48,.16)}

def _command(b,command):
    a=command.split();op=a[0]
    if op=='SINGLESPOOL':
        x,y,z,r,h=map(float,a[1:6]);b.C((x,y,z),r*.7,h,'m');b.C((x,y-h/2,z),r,2,'w');b.C((x,y+h/2,z),r,2,'w')
        for yy in np.linspace(-h/2+2,h/2-2,9):b.O((x,y+yy,z),r*.72,.45,'d','xz')
        b.R((x,y+h/2,z),(x,y+h/2+6,z),1.5,'m')
    elif op=='RECTHORN':
        b.R((0,0,-19),(0,0,-6),7,'d')
        front=[(-32,-23,23),(32,-23,23),(32,23,23),(-32,23,23)];rear=[(-5,-5,-6),(5,-5,-6),(5,5,-6),(-5,5,-6)]
        for i in range(4):base._face(b,[rear[i],rear[(i+1)%4],front[(i+1)%4],front[i]],'a');b.R(front[i],front[(i+1)%4],1.5,'w')
    elif op=='TOPSOCKETS':
        for x in (-17,-8.5,0,8.5,17):
            for z in (-12,-4,4,12):b.O((x,10,z),2.7,.8,'m','xz');b.C((x,10,z),1.8,1,'d')
    elif op=='FOAMPYRAMIDS':
        for x in np.linspace(-23,23,6):
            for y in np.linspace(-33,33,9):
                corners=[(x-4,y-3.5,3),(x+4,y-3.5,3),(x+4,y+3.5,3),(x-4,y+3.5,3)]
                for i in range(4):base._face(b,[corners[i],corners[(i+1)%4],(x,y,14)],'d')
    elif op=='FILMREEL':
        x,y,z=map(float,a[1:4]);b.add(b.tube([(x+r*math.cos(t),y+r*math.sin(t),z) for t in np.linspace(0,math.tau*5,300) for r in [3+t*.5]],.7,False,8),c='m');b.O((x,y,z),19,1,'w','xy');b.R((x,y,z-3),(x,y,z+3),3,'m')
    elif op=='BLIMPSHELL':b.E((0,0,0),(28,23,19),'a');b.E((-10,18,0),(15,13,17),'a');b.E((14,16,0),(13,11,17),'a');b.O((0,0,19),16,1,'d','xy')
    elif op=='LANTERNFLAPS':
        base._face(b,[(-18,19,16),(18,19,16),(24,34,32),(-24,34,32)],'d');base._face(b,[(-18,-16,16),(18,-16,16),(24,-28,29),(-24,-28,29)],'d')
    elif op=='SHUTTERHANDLES':
        for x,y in ((-20,1),(20,1),(0,20),(0,-19)):b.B((x,y,0),(8 if x else 4,4 if x else 8,3),'d')
    elif op=='SNOWBLOWER':
        b.B((-17,1,0),(35,33,37),'a');b.R((0,0,0),(34,0,0),13,'a');b.O((35,0,0),14,2,'w','yz');b.O((36,0,0),10,1,'d','yz')
        for t in np.linspace(0,math.tau,12,endpoint=False):b.R((37,3*math.cos(t),3*math.sin(t)),(37,11*math.cos(t),11*math.sin(t)),.7,'d')
    elif op=='MILLDRUM':
        # Leave a genuine open middle cutaway to reveal the grinding charge.
        for side in (-1,1):b.R((side*14,0,0),(side*31,0,0),22,'a')
        for t in np.linspace(math.pi*.15,math.pi*1.85,22):u=t+.15;base._face(b,[(-14,22*math.sin(t),22*math.cos(t)),(14,22*math.sin(t),22*math.cos(t)),(14,22*math.sin(u),22*math.cos(u)),(-14,22*math.sin(u),22*math.cos(u))],'a')
        for x,y,z in ((-8,-10,13),(0,-10,15),(8,-10,12),(-3,-3,16),(5,-3,16)):b.E((x,y,z),(4.5,4.5,4.5),'m')
    elif op=='WIDERIBBON':
        for sign in (-1,1):
            for i in range(110):
                x=-27+i*54/110;xx=x+54/110;t=x*.22;u=xx*.22;base._face(b,[(x,-3+sign*6*math.sin(t),sign*6*math.cos(t)),(x,-3+sign*11*math.sin(t),sign*11*math.cos(t)),(xx,-3+sign*11*math.sin(u),sign*11*math.cos(u)),(xx,-3+sign*6*math.sin(u),sign*6*math.cos(u))],'m')
    elif op=='SOLIDCHOCK':
        outer=[(-29,-20),(-34,-8),(-28,9),(0,18),(28,9),(34,-8),(29,-20)];inner=[(-20,-13),(-23,-6),(-19,3),(0,9),(19,3),(23,-6),(20,-13)]
        for i in range(len(outer)-1):
            for zz in (-8,8):base._face(b,[(*outer[i],zz),(*outer[i+1],zz),(*inner[i+1],zz),(*inner[i],zz)],'m')
            base._face(b,[(*outer[i],-8),(*outer[i+1],-8),(*outer[i+1],8),(*outer[i],8)],'m');base._face(b,[(*inner[i],-8),(*inner[i+1],-8),(*inner[i+1],8),(*inner[i],8)],'m')
        b.B((0,-17,0),(51,7,16),'m')
    elif op=='DOCKSTAIRS':
        for i in range(7):b.B((-30+i*7,-14+i*4,-20),(7,4,11),'w')
    elif op=='BENTWORK':
        base._face(b,[(-28,-11,2),(28,-11,2),(28,-1,29),(-28,-1,29)],'m');base._face(b,[(-28,-11,2),(28,-11,2),(28,-1,-18),(-28,-1,-18)],'m')
    elif op=='BELLENTRY':b.R((-13,-24,20),(-13,-39,20),1.5,'m');b.R((13,-24,20),(13,-39,20),1.5,'m');b.R((-13,-38,20),(13,-38,20),1.5,'m')
    elif op=='TREECAGE':
        for x in (-24,24):
            for z in (-18,18):b.R((x,-28,z),(x,37,z),2,'a')
        for z in (-18,18):b.R((-24,37,z),(24,37,z),2,'a')
        for x in (-24,24):b.R((x,37,-18),(x,37,18),2,'a')
    else:base._command(b,command)

def geometry(spec,color,base_parts=None):
    k=spec.key;n,theme,_,_,pose,recipe=base.DATA[k];a,w,d=PALETTES[k];b=_Builder(base._linear(a));b.colors.update(a=base._linear(a),w=base._linear(w),d=base._linear(d),m=base._linear('C5CDCE'),v=base._linear('A5B9C4'),g=base._linear('D79B43'),r=base._linear('DC493D'),t=base._linear('9C683F'))
    for command in RECIPES.get(k,recipe).split(';'):_command(b,command)
    base._pose(b,0,*POSES.get(k,pose))
    return [(mesh,tint,.68 if tint==b.colors['m'] else .02,.28 if tint==b.colors['m'] else .55) for mesh,tint,mm,rr in b.parts]
