# Full comparison

[Index](README.md) · [Previous](part-050.md) · [Next](part-052.md)

```diff
+    def __exit__(self, *args):
+        self.handle.close()
+
+
+def main():
+    parser = argparse.ArgumentParser(description='현재 사용자 Codex 모델 변경 Windows 알림')
+    parser.add_argument('--sessions', type=Path, default=Path.home() / '.codex/sessions')
+    parser.add_argument('--work', type=Path, default=ROOT / 'work')
+    sub = parser.add_subparsers(dest='command', required=True)
+    sub.add_parser('watch')
+    sub.add_parser('stop')
+    sub.add_parser('status')
+    sub.add_parser('test-toast')
+    sub.add_parser('history')
+    announce = sub.add_parser('announce')
+    for flag in ['target', 'before-model', 'before-effort', 'after-model', 'after-effort', 'reason']:
+        announce.add_argument('--' + flag, required=True)
+    args = parser.parse_args()
+    args.work.mkdir(parents=True, exist_ok=True)
+    if args.command == 'stop':
+        (args.work / 'stop.request').write_text(stamp(), encoding='utf-8')
+        print('중지 요청을 저장했습니다. 감시기는 다음 주기에 종료합니다.')
+    elif args.command == 'status':
+        path = args.work / 'heartbeat.json'
+        print(path.read_text(encoding='utf-8') if path.exists() else '실행 기록 없음')
+    elif args.command == 'history':
+        path = args.work / 'history.jsonl'
+        print(path.read_text(encoding='utf-8') if path.exists() else '로컬 전송 이력 없음')
+    elif args.command == 'test-toast':
+        print(NativeToast(args.work)({'id': uuid.uuid4().hex, 'target': '사용자 요청 시험', 'before': None,
+              'after': {'model': '테스트', 'effort': '테스트'}, 'reason': 'Windows 알림 API 직접 시험', 'evidence': '시험 알림'}))
+    elif args.command == 'announce':
+        if any(not getattr(args, field).strip() for field in ['target', 'before_model', 'before_effort', 'after_model', 'after_effort', 'reason']):
+            parser.error('빈 입력은 허용되지 않습니다.')
+        if len(args.reason) > 12000 or len(args.target) > 256:
+            parser.error('이유 또는 대상 길이가 상한을 초과했습니다.')
+        before = {'model': args.before_model, 'effort': args.before_effort}
+        after = {'model': args.after_model, 'effort': args.after_effort}
+        if before == after:
+            print('값 유지: 알림을 만들지 않았습니다.')
+            return
+        atomic_json(args.work / 'announce' / (uuid.uuid4().hex + '.json'), {'target': args.target, 'before': before, 'after': after, 'reason': args.reason})
+        print('명시 알림을 대기열에 저장했습니다. 실행 중인 감시기가 전송합니다.')
+    else:
+        with InstanceLock(args.work):
+            stop = args.work / 'stop.request'
+            stop.unlink(missing_ok=True)
+            watcher = Watcher(args.sessions, args.work, NativeToast(args.work))
+            while not stop.exists():
+                try:
+                    watcher.poll()
+                    atomic_json(args.work / 'heartbeat.json', {'pid': os.getpid(), 'time': stamp(), 'status': '감시 중', 'pending': len(watcher.state['pending'])})
+                except Exception as error:
+                    watcher.diagnostic(error)
+                time.sleep(POLL_INTERVAL_SECONDS)
+            atomic_json(args.work / 'heartbeat.json', {'pid': os.getpid(), 'time': stamp(), 'status': '중지됨'})
+
+
+if __name__ == '__main__':
+    main()
--- before/src/objects_b05_visual46.py
+++ after/src/objects_b05_visual46.py
@@ -0,0 +1,222 @@
+"""b05 material direction and structural corrections; no source/catalog mutation."""
+import math
+import numpy as np
+from dataclasses import replace
+from types import MappingProxyType
+import decade_objects_b05_46 as base
+from decade_objects_b02_46 import _Builder
+VERSION='46.visual.2'
+PALETTE_ROWS=r"""
+cylinder_phonograph|9C4A2E|C79539|241D1B
+wire_recorder|E5D9BC|A83E31|272B30
+reel_tape_recorder|D14D35|E7DFCE|202024
+cassette_deck|2B3039|DE9235|D8D6CA
+vinyl_turntable|F0E6CF|CA443A|171B1C
+record_cutting_lathe|247449|E8DAB8|202B27
+wax_audio_cylinder|815029|D4A266|2C201A
+vinyl_record|15171B|E8507C|A5A8AD
+compact_audio_cassette|EFA6BE|34333F|B84364
+open_audio_tape_reel|E36C28|C6C8C4|3E2921
+studio_microphone|24232B|D2A650|B4B7C1
+parabolic_microphone|EDE5CF|DA4B30|24282D
+binaural_dummy_head|A46746|2C353C|E7D7B8
+microphone_pop_filter|DE4F8B|24252B|858A95
+microphone_shock_mount|3774C5|D6DADE|242933
+headphones|84B854|E5DCC7|222720
+horn_loudspeaker|ED7132|F1E1B5|313437
+jukebox|DE434B|F2D89B|303544
+audio_mixing_console|293C79|E3E6E1|C84939
+audio_patchbay|ECE5CE|C34A36|33373E
+graphic_equalizer|4F5260|F29A3D|D5DBDC
+tube_preamplifier|6C303E|C99856|282329
+power_audio_amplifier|E3E7E6|21282D|D83E33
+plate_reverb|338A51|B9C4C9|272F2B
+spring_reverb|C35729|C8C8C0|282421
+tape_splicing_block|B7BBC0|3952A2|242733
+vu_meter|D39842|F2E5BC|2C2E33
+audio_stagebox|D6412D|21262C|B8C2C7
+acoustic_diffuser|E9C293|A45038|384E67
+acoustic_absorber|22262C|D14F3D|BABCB4
+megaphone|F3EEE1|D82F37|2E3339
+clapperboard|1F252E|F3EEE2|CC3F39
+camera_dolly|D84935|CCD4D4|292D33
+camera_jib|234BA8|E6DFCC|242B37
+camera_slider|F0A22B|292F38|C6CDD0
+steadicam_rig|31383F|C55284|D7DCDD
+camera_blimp|758353|E7D9B9|222A22
+matte_box|29272F|D69B42|BDC4CA
+follow_focus|EADCC0|CE473A|32343C
+teleprompter|3F3653|D5DCD9|20252D
+film_rewind_bench|A3452E|D0C4A9|242B31
+film_splicer|D78422|EAE7D8|34343C
+film_editing_viewer|9CAFB3|AF3349|222C32
+optical_printer|3B7653|D7D9D4|262E2B
+film_development_tank|292D39|E53E43|D5DAD7
+animation_rostrum|AD7947|F2E2BB|244982
+multiplane_animation_camera|C83747|E1D6BE|283B69
+zoetrope|63422F|D99C3D|241F24
+praxinoscope|F1E4C9|B84657|A4BCC6
+fresnel_stage_lantern|E1A22E|252D37|CACFD0
+ellipsoidal_spotlight|314B86|D3D8DE|2A2930
+barn_door_light_modifier|222831|C94532|B6BEC6
+gobo_wheel|BBBCB8|6C3F85|292F39
+stage_color_scroller|D6688C|DDD8C9|252735
+fog_machine|E6DECE|B92E39|2A2D34
+bubble_machine|3971BD|E9C46A|24313E
+snow_machine|E4ECEB|3F8E6C|293841
+stage_fly_counterweight|8E4D36|C4C6BD|24292C
+theatre_trapdoor|B38A57|C1443C|2A2D32
+revolving_stage|A14455|D3B88B|2A3542
+scenery_flat|76A68C|DBC99D|59462F
+cyclorama|E6BDB0|DDE7E5|5A7691
+blast_furnace|A94E35|D1C5AF|3D3530
+cupola_furnace|E8D7AD|C75134|35373A
+bessemer_converter|3B5EA3|D2D5D0|282F3D
+electric_arc_furnace|D4523F|D2C6A8|313437
+continuous_caster|307954|EDC05D|26332D
+rolling_mill|DC9B26|315184|C8CDD0
+metal_extrusion_press|B6465A|DDD3B8|2C3037
+wire_drawing_bench|E3E5DB|237A63|333A3F
+forging_power_hammer|2D4A8D|D8AD50|262A30
+sheet_metal_guillotine|DA5D2A|DCD9C7|2C3537
+press_brake|62A778|E2D8BE|303936
+metal_spinning_lathe|85969F|A94F34|2D3239
+injection_molding_machine|E6C632|3C444E|D1D6D6
+blow_molding_machine|E4E6DB|CC3F54|374249
+rotational_molding_machine|C46E2E|E8DEC6|324B72
+vacuum_thermoformer|5B448F|E7DBBE|2D2D35
+rubber_calender|C83B39|D4D7D1|2A3034
+vulcanizing_press|2D8156|DCC980|313B32
+glass_lehr|5B7FA8|E8E3D3|333F4C
+float_glass_bath|D3C7AD|448D8C|313B3D
+paper_pulper|E7D5B3|3A72A9|303D46
+paper_machine|44735C|E7E6D3|303837
+corrugator|BF772A|E4CDA1|3D3F41
+cement_rotary_kiln|B74B38|D3B77E|373E40
+ball_mill|33568D|DCB654|242F38
+industrial_cyclone|DCA42C|E2E4D8|31383C
+filter_press|C2D3CF|BA3D4D|364644
+spray_dryer|DDDED4|6D488D|34373E
+distillation_column|875C42|B7D0D3|313B3F
+powder_ribbon_blender|3D7CBA|DBC38A|283946
+screw_conveyor|DA6136|E1DCC7|30373B
+mooring_capstan|AE373C|C2CBD0|252D32
+anchor_windlass|D8DDCF|356D58|2E3432
+mooring_bitts|282D34|E5B345|B7C0C3
+roller_fairlead|2D5D9E|E6D5A8|31363E
+panama_chock|A7B7B9|B25736|313B41
+quick_release_mooring_hook|F1B528|BE3F33|30373C
+pneumatic_marine_fender|20252A|B5B9B9|3D4448
+marine_loading_arm|EAE2CA|C04439|35404B
+ship_gangway|CDD5D2|3975A6|B18240
+pilot_rope_ladder|9A6037|D5B77B|362C23
+lifeboat_davit|E36B2B|D6DBD6|34424D
+dry_dock|B8B4A5|725C46|324D68
+hydrophone_array|5F6294|E8B943|27333D
+ship_lift_platform|2D6D8B|E5BD58|2B3B45
+slipway_cradle|B24739|CEB389|333A3E
+floating_pontoon|597349|D5BB85|2B3938
+navigation_buoy|D93630|F3D8A8|2E383C
+radar_reflector|D2D8D5|E18A37|32404B
+oil_spill_boom|E48620|312F2B|BFC8C6
+weir_oil_skimmer|E3D6AF|427EA9|2D4148
+dredge_cutterhead|BF4936|DCBD73|3B4042
+dredge_draghead|354E82|DDA64B|313A43
+subsea_manifold|D9B735|287F6B|3E4540
+subsea_christmas_tree|E4E3D1|CE5538|37473D
+diving_bell|D7832D|ECE5CD|333B42
+decompression_chamber|E7E4D4|A64253|343C42
+rov_tether_management|9C4F83|E5C368|263743
+acoustic_release|D8BC35|2D689C|354046
+cable_plough|397653|D3AD65|354138
+subsea_cable_repeater|BBC8CD|E56632|2B353C
+seawater_intake_screen|879791|D2BA7C|35413E
+"""
+PALETTES={k:(a,w,d) for k,a,w,d in (line.split('|') for line in PALETTE_ROWS.strip().splitlines())}
+assert set(PALETTES)==set(base.SUBJECTS)
+COLORS=MappingProxyType({k:'#'+v[0] for k,v in PALETTES.items()})
+SUBJECTS=MappingProxyType({k:replace(s,color=COLORS[k]) for k,s in base.SUBJECTS.items()})
+FEATURES={}
+RECIPES={
+'dry_dock':'B 0 -24 0 93 9 61 a;B 0 -4 -28 93 36 7 a;B 0 -16 28 93 12 7 a;B -43 -4 0 7 36 53 a;DOCKBLOCKS;B 44 -16 0 5 12 55 w;DOCKSTAIRS;R -40 17 -29 40 17 -29 1 m',
+'press_brake':'B -29 -2 -6 15 64 31 a;B 29 -2 -6 15 64 31 a;B 0 29 -6 73 10 32 a;B 0 -33 -6 79 9 43 a;B 0 4 5 56 24 13 w;BENDDIE;BENTWORK;R -22 35 -6 -22 45 -6 3 m;R 22 35 -6 22 45 -6 3 m;B -34 2 14 12 19 5 d',
+'wire_recorder':'B 0 -23 0 49 12 37 a;B -15 -6 0 13 24 31 a;R -15 8 0 -15 17 0 3 m;SINGLESPOOL -15 21 0 13 17;B 14 -9 0 15 16 19 w;R -3 17 6 12 0 6 .5 m;R 12 0 6 12 -6 6 .5 m;B 14 2 0 8 9 10 d;B 0 -21 21 28 8 2 w;DIAL -15 -22 23 4 d;DIAL 15 -22 23 4 d;B 22 -24 0 11 8 27 d',
+'horn_loudspeaker':'RECTHORN;B 0 -22 -10 31 12 25 d;R 0 -27 -8 0 -38 -8 3 m;B 0 -42 -8 47 6 34 w',
+'audio_stagebox':'B 0 -4 0 53 26 38 a;TOPSOCKETS;R 0 -4 -20 0 -4 -33 4 d;T 0,-4,-33/17,-7,-39/31,-12,-28/23,-16,-13 3.5 d;B -28 -4 0 4 17 24 w;B 28 -4 0 4 17 24 w',
+'acoustic_absorber':'B 0 0 0 57 77 5 w;FOAMPYRAMIDS;B -30 0 6 4 80 18 a;B 30 0 6 4 80 18 a;B 0 -41 6 64 4 18 a;B 0 41 6 64 4 18 a',
+'film_development_tank':'L 0 0 0 0,-27/22,-27/22,19/20,23/0,23 a;C 0 25 0 25 5 d;C 0 31 0 7 8 w;O 0 -10 0 23 1 m xz;FILMREEL 34 0 0;B 0 -8 23 25 11 1 w',
+'camera_blimp':'BLIMPSHELL;R 0 0 16 0 0 32 9 w;O 0 0 33 8 1 m xy;B 26 2 0 5 14 14 w;T -15,28,0/-15,34,0/15,34,0/15,28,0 2 m;B 0 -26 0 35 6 27 w',
+'fresnel_stage_lantern':'B 0 2 0 37 35 35 a;FRESNEL 0 2 19 15;B -23 -9 0 4 33 7 w;B 23 -9 0 4 33 7 w;R -23 -24 0 23 -24 0 2 w;R 0 -24 0 0 -34 0 2 m;O 0 -37 0 5 1 m xy;FINS 0 21 -2 8 31 25 d;LANTERNFLAPS',
+'ellipsoidal_spotlight':'R 0 0 -27 0 0 4 15 a;R 0 0 4 0 0 33 10 w;O 0 0 35 11 2 m xy;E 0 0 35 8 8 1 v;B -19 -8 -13 4 31 6 a;B 19 -8 -13 4 31 6 a;R -19 -23 -13 19 -23 -13 2 m;R 0 -23 -13 0 -35 -13 2 m;SHUTTERHANDLES;T 0,9,-25/0,30,-33/17,27,-35 1.5 d',
+'fog_machine':'B 0 -9 0 58 25 37 a;B 0 9 0 39 11 31 d;R -14 16 0 14 16 0 2 m;R -14 13 0 -14 16 0 2 m;R 14 13 0 14 16 0 2 m;R 0 -5 19 0 -5 36 6 m;O 0 -5 37 5 1 d xy;G -22 -7 20 4 1 5 0 2 11 1 w;B 20 6 -5 10 5 14 w;T 0,-8,-19/0,-17,-33/18,-17,-36 1.7 d',
+'snow_machine':'SNOWBLOWER;B -22 -20 0 23 11 37 d;T -27,17,-7/-27,28,-7/-7,28,-7/-7,17,-7 2 m;B -20 7 -17 19 17 13 a',
+'cupola_furnace':'C 0 2 0 15 67 a;C 0 38 0 19 6 w;R -11 -31 -11 -11 -43 -11 3 m;R 11 -31 -11 11 -43 -11 3 m;R -11 -31 11 -11 -43 11 3 m;R 11 -31 11 11 -43 11 3 m;B 0 19 16 15 18 3 d;O 0 -9 0 18 3 w xz;T 18,-9,0/29,-9,0/29,-25,0 4 m;B 0 -24 16 13 7 7 w;T 0,-26,16/0,-33,36 3 g',
+'spray_dryer':'L 0 0 0 5,-31/5,-19/29,2/29,23/22,32/0,32 a;C 0 37 0 10 10 w;T -12,42,0/-31,42,0/-31,21,0 5 m;T 27,13,0/40,13,0/40,-12,0 4 m;C 40 -20 0 8 15 w;R -23 -34 -15 -23 0 -15 2 m;R 23 -34 15 23 0 15 2 m;O 0 24 0 28 1 d xz',
+'ball_mill':'MILLDRUM;B -28 -27 0 15 13 41 m;B 28 -27 0 15 13 41 m;R -31 0 0 -44 0 0 5 m;B -47 -6 0 17 21 23 w;O -25 0 0 23 2 w yz;O 25 0 0 23 2 w yz',
+'powder_ribbon_blender':'B 0 -15 0 65 5 34 a;B 0 -4 -17 65 22 4 a;B -31 -4 0 4 22 34 a;B 31 -4 0 4 22 34 a;WIDERIBBON;R -36 -3 0 36 -3 0 2 m;B 43 -5 0 15 17 23 w;B -25 -30 0 7 26 31 a;B 25 -30 0 7 26 31 a',
+'panama_chock':'B 0 -25 0 74 7 35 a;SOLIDCHOCK;T -39,-7,9/-14,-1,9/11,-1,9/40,13,9 2.3 w',
+'diving_bell':'L 0 0 0 25,-25/25,-15/18,25/12,31/0,31 a;O 0 -24 0 25 2 m xz;O 0 38 0 7 1.8 m xy;DIAL -10 6 18 8 w;DIAL 10 6 18 8 w;R -21 -26 -16 -21 29 -16 2 m;R 21 -26 -16 21 29 -16 2 m;R -21 29 -16 21 29 -16 2 m;T 12,30,0/22,40,0/35,36,0/38,21,0 2.5 d;BELLENTRY',
+'subsea_christmas_tree':'B 0 -33 0 57 7 41 a;C 0 -3 0 8 52 m;R -27 2 0 27 2 0 6 m;R 0 19 -17 0 19 17 5 m;VALVE -21 2 8 7;VALVE 21 2 8 7;VALVE 0 20 21 6;B 0 33 0 21 13 19 w;TREECAGE;B 18 -7 -13 14 19 9 d',
+}
+POSES={'wire_recorder':(.06,.38,.17),'horn_loudspeaker':(.05,.46,.16),'megaphone':(-.48,1.02,.20),'wax_audio_cylinder':(.76,.32,.55),'spring_reverb':(.15,.82,.18),'tape_splicing_block':(-.16,.62,-.25),'film_development_tank':(.06,.51,.17),'camera_blimp':(.12,.54,.18),'teleprompter':(.03,.30,.69),'press_brake':(.05,.39,.73),'snow_machine':(.08,.46,.15),'cupola_furnace':(-.06,.35,-.12),'spray_dryer':(.06,.49,.12),'panama_chock':(.10,.60,.16),'diving_bell':(-.05,.48,.16)}
+
+def _command(b,command):
+    a=command.split();op=a[0]
+    if op=='SINGLESPOOL':
+        x,y,z,r,h=map(float,a[1:6]);b.C((x,y,z),r*.7,h,'m');b.C((x,y-h/2,z),r,2,'w');b.C((x,y+h/2,z),r,2,'w')
+        for yy in np.linspace(-h/2+2,h/2-2,9):b.O((x,y+yy,z),r*.72,.45,'d','xz')
+        b.R((x,y+h/2,z),(x,y+h/2+6,z),1.5,'m')
+    elif op=='RECTHORN':
+        b.R((0,0,-19),(0,0,-6),7,'d')
+        front=[(-32,-23,23),(32,-23,23),(32,23,23),(-32,23,23)];rear=[(-5,-5,-6),(5,-5,-6),(5,5,-6),(-5,5,-6)]
+        for i in range(4):base._face(b,[rear[i],rear[(i+1)%4],front[(i+1)%4],front[i]],'a');b.R(front[i],front[(i+1)%4],1.5,'w')
+    elif op=='TOPSOCKETS':
+        for x in (-17,-8.5,0,8.5,17):
+            for z in (-12,-4,4,12):b.O((x,10,z),2.7,.8,'m','xz');b.C((x,10,z),1.8,1,'d')
+    elif op=='FOAMPYRAMIDS':
+        for x in np.linspace(-23,23,6):
+            for y in np.linspace(-33,33,9):
+                corners=[(x-4,y-3.5,3),(x+4,y-3.5,3),(x+4,y+3.5,3),(x-4,y+3.5,3)]
+                for i in range(4):base._face(b,[corners[i],corners[(i+1)%4],(x,y,14)],'d')
+    elif op=='FILMREEL':
+        x,y,z=map(float,a[1:4]);b.add(b.tube([(x+r*math.cos(t),y+r*math.sin(t),z) for t in np.linspace(0,math.tau*5,300) for r in [3+t*.5]],.7,False,8),c='m');b.O((x,y,z),19,1,'w','xy');b.R((x,y,z-3),(x,y,z+3),3,'m')
+    elif op=='BLIMPSHELL':b.E((0,0,0),(28,23,19),'a');b.E((-10,18,0),(15,13,17),'a');b.E((14,16,0),(13,11,17),'a');b.O((0,0,19),16,1,'d','xy')
+    elif op=='LANTERNFLAPS':
+        base._face(b,[(-18,19,16),(18,19,16),(24,34,32),(-24,34,32)],'d');base._face(b,[(-18,-16,16),(18,-16,16),(24,-28,29),(-24,-28,29)],'d')
+    elif op=='SHUTTERHANDLES':
+        for x,y in ((-20,1),(20,1),(0,20),(0,-19)):b.B((x,y,0),(8 if x else 4,4 if x else 8,3),'d')
+    elif op=='SNOWBLOWER':
+        b.B((-17,1,0),(35,33,37),'a');b.R((0,0,0),(34,0,0),13,'a');b.O((35,0,0),14,2,'w','yz');b.O((36,0,0),10,1,'d','yz')
+        for t in np.linspace(0,math.tau,12,endpoint=False):b.R((37,3*math.cos(t),3*math.sin(t)),(37,11*math.cos(t),11*math.sin(t)),.7,'d')
+    elif op=='MILLDRUM':
+        # Leave a genuine open middle cutaway to reveal the grinding charge.
+        for side in (-1,1):b.R((side*14,0,0),(side*31,0,0),22,'a')
+        for t in np.linspace(math.pi*.15,math.pi*1.85,22):u=t+.15;base._face(b,[(-14,22*math.sin(t),22*math.cos(t)),(14,22*math.sin(t),22*math.cos(t)),(14,22*math.sin(u),22*math.cos(u)),(-14,22*math.sin(u),22*math.cos(u))],'a')
+        for x,y,z in ((-8,-10,13),(0,-10,15),(8,-10,12),(-3,-3,16),(5,-3,16)):b.E((x,y,z),(4.5,4.5,4.5),'m')
+    elif op=='WIDERIBBON':
+        for sign in (-1,1):
+            for i in range(110):
+                x=-27+i*54/110;xx=x+54/110;t=x*.22;u=xx*.22;base._face(b,[(x,-3+sign*6*math.sin(t),sign*6*math.cos(t)),(x,-3+sign*11*math.sin(t),sign*11*math.cos(t)),(xx,-3+sign*11*math.sin(u),sign*11*math.cos(u)),(xx,-3+sign*6*math.sin(u),sign*6*math.cos(u))],'m')
+    elif op=='SOLIDCHOCK':
+        outer=[(-29,-20),(-34,-8),(-28,9),(0,18),(28,9),(34,-8),(29,-20)];inner=[(-20,-13),(-23,-6),(-19,3),(0,9),(19,3),(23,-6),(20,-13)]
+        for i in range(len(outer)-1):
+            for zz in (-8,8):base._face(b,[(*outer[i],zz),(*outer[i+1],zz),(*inner[i+1],zz),(*inner[i],zz)],'m')
+            base._face(b,[(*outer[i],-8),(*outer[i+1],-8),(*outer[i+1],8),(*outer[i],8)],'m');base._face(b,[(*inner[i],-8),(*inner[i+1],-8),(*inner[i+1],8),(*inner[i],8)],'m')
+        b.B((0,-17,0),(51,7,16),'m')
+    elif op=='DOCKSTAIRS':
+        for i in range(7):b.B((-30+i*7,-14+i*4,-20),(7,4,11),'w')
+    elif op=='BENTWORK':
+        base._face(b,[(-28,-11,2),(28,-11,2),(28,-1,29),(-28,-1,29)],'m');base._face(b,[(-28,-11,2),(28,-11,2),(28,-1,-18),(-28,-1,-18)],'m')
+    elif op=='BELLENTRY':b.R((-13,-24,20),(-13,-39,20),1.5,'m');b.R((13,-24,20),(13,-39,20),1.5,'m');b.R((-13,-38,20),(13,-38,20),1.5,'m')
+    elif op=='TREECAGE':
+        for x in (-24,24):
+            for z in (-18,18):b.R((x,-28,z),(x,37,z),2,'a')
+        for z in (-18,18):b.R((-24,37,z),(24,37,z),2,'a')
+        for x in (-24,24):b.R((x,37,-18),(x,37,18),2,'a')
+    else:base._command(b,command)
+
+def geometry(spec,color,base_parts=None):
+    k=spec.key;n,theme,_,_,pose,recipe=base.DATA[k];a,w,d=PALETTES[k];b=_Builder(base._linear(a));b.colors.update(a=base._linear(a),w=base._linear(w),d=base._linear(d),m=base._linear('C5CDCE'),v=base._linear('A5B9C4'),g=base._linear('D79B43'),r=base._linear('DC493D'),t=base._linear('9C683F'))
+    for command in RECIPES.get(k,recipe).split(';'):_command(b,command)
+    base._pose(b,0,*POSES.get(k,pose))
+    return [(mesh,tint,.68 if tint==b.colors['m'] else .02,.28 if tint==b.colors['m'] else .55) for mesh,tint,mm,rr in b.parts]
--- before/src/objects_furniture_scene46.py
+++ after/src/objects_furniture_scene46.py
@@ -0,0 +1,298 @@
+"""Furniture-only functional redesign; consumes the frozen accumulated base.
+All original subject IDs/names are preserved. Other objects are not registered here.
+"""
+import math
+import numpy as np
+from dataclasses import replace
+from types import MappingProxyType
+import objects_visual46 as base
+from decade_objects_b02_46 import _Builder
+import decade_objects46,decade_objects_b02_46,decade_objects_b03_46
+VERSION='46.visual.2'
+ROWS=r"""
+park_bench|B9743E|E4C18A|8C542F|26352F|.05,.32,.16|BENCHSLATS;BENCHENDS
+rocking_chair|B84836|E5CC93|9C653A|2A302B|-.04,.28,.25|ROCKERS;R -14 -1 -12 -13 32 -17 2 a;R 14 -1 -12 13 32 -17 2 a;T -13,32,-17/0,38,-18/13,32,-17 2.5 a;SPINDLES;CANESEAT;B -17 12 0 4 4 29 a;B 17 12 0 4 4 29 a;R -15 12 9 -12 -21 12 2 t;R 15 12 9 12 -21 12 2 t
+ office_chair|D44937|333C42|A48252|22282D|.03,.28,.36|CUSH 0 -3 0 36 9 31 a;MESHBACK;R 0 -9 0 0 -25 0 3 m;CASTERSTAR;R -17 -6 4 -21 7 2 2 m;R 17 -6 4 21 7 2 2 m;B -21 9 0 6 4 24 d;B 21 9 0 6 4 24 d;T 0,-7,-10/0,9,-18/0,28,-17 2.5 m;R 5 -8 7 21 -9 10 1.3 m;E 22 -9 10 3 2 3 d
+stool|F0E2C6|375D9F|AA7647|33383D|.10,.60,.17|SADDLESEAT;R -11 0 -8 -18 -30 -13 3 t;R 11 0 -8 18 -30 -13 3 t;R 0 0 11 0 -30 20 3 t;R -15 -16 -11 15 -16 -11 1.5 w;R -15 -16 -11 0 -16 15 1.5 w;R 15 -16 -11 0 -16 15 1.5 w;E -11 4 -8 2 1 2 d;E 11 4 -8 2 1 2 d;E 0 4 11 2 1 2 d
+coat_stand|302E36|DA9A46|9F6C3D|25272C|-.06,.30,.17|L 0 0 0 0,-34/6,-34/3,-23/3,27/0,30 t;COATHOOKS;T -21,-36,0/-12,-32,0/0,-25,0/12,-32,0/21,-36,0 2.8 a;R 0 -27 0 0 -36 -18 2.8 a;O 0 14 0 10 1 a xz
+coat_hanger|DDA86A|E7D1A7|A96C38|33373B|-.13,.34,.17|HANGERSHOULDERS;R -26 -10 0 26 -10 0 2.5 t;T 0,7,0/0,18,0/4,27,0/10,28,0/15,23,0/15,18,0 1.7 m;R 0 4 0 0 11 0 2 m;E -25 -9 0 3 2 2 a;E 25 -9 0 3 2 2 a
+crib|EDE4CD|D99485|B88A56|343D42|.03,.51,.17|B 0 -11 0 57 7 34 t;CUSH 0 -5 0 52 8 29 w;CRIBENDS;R -28 -27 -16 -28 28 -16 2.2 a;R 28 -27 -16 28 28 -16 2.2 a;R -28 -27 16 -28 28 16 2.2 a;R 28 -27 16 28 28 16 2.2 a;CRIBRAIL;CUSH -16 1 0 13 3 23 w;T -22,7,17/0,6,17/22,7,17 .7 t
+bunk_bed|33529B|E6D4AF|A57345|2B353F|-.04,.43,.15|BUNKFRAME;B 0 -18 0 63 5 34 t;B 0 19 0 63 5 34 t;CUSH 0 -13 0 58 7 31 w;CUSH 0 24 0 58 7 31 w;CUSH -20 -8 0 14 3 27 a;CUSH -20 29 0 14 3 27 a;BUNKGUARD;LADDER 20 -30 21 58 7
+hammock|DA7337|F2DDB0|9D643B|343A35|.04,.68,.23|HAMMOCKFABRIC;HAMMOCKSTAND;T -40,19,-7/-34,7,-11/0,-13,-14/34,7,-11/40,19,-7 1 w;T -40,19,7/-34,7,11/0,-13,14/34,7,11/40,19,7 1 w
+bed|365E85|D7916D|A16F43|2A3540|.03,.61,.18|B 0 -13 0 70 9 43 t;CUSH 0 -4 0 67 12 39 w;CUSH 12 4 0 39 7 39 a;CUSH -24 6 0 17 5 34 w;HEADBOARD;TURNEDFEET 29 -23 16 4 t;BEDSEAMS
+sofa|D1A135|395F71|99683C|343B37|-.02,.33,.21|CUSH 0 -11 0 75 13 38 a;CUSH -18 -1 2 31 10 32 a;CUSH 18 -1 2 31 10 32 a;CUSH 0 18 -14 68 30 12 a;SOFAARMS;CUSH -23 15 -3 15 15 6 w;CUSH 22 14 -4 17 16 6 w;SOFATUFTS;TURNEDFEET 28 -25 13 4 t
+ table|AB603B|E4C595|80502E|303938|.04,.76,.17|OVALTOP;TRESTLES;TABLEJOINERY
+ desk|E4DDD0|C76F4C|A4774B|333B3F|-.04,.66,-.15|B 0 8 0 77 5 41 a;B 24 -3 -1 21 18 33 t;DRAWER 24 -3 20 18 12 26 w;SLEDLEG -29;B 0 2 -14 47 3 3 m;B 0 12 -18 68 4 3 t;T -32,13,16/-9,13,17/12,13,16 .6 t;DESKGRAIN
+wardrobe|9B3E46|DCC9A4|A77648|313A3B|.03,.35,.20|CABINET 0 0 0 49 69 31 a;ARCHCROWN;HINGEDDOOR -23 0 17 23 61 -1.0 a;B 13 -14 14 19 33 3 a;R -19 18 -4 19 18 -4 1.5 m;B 0 -17 -1 44 3 27 w;E 7 -10 17 2 2 2 g;TURNEDFEET 18 -40 10 4 t
+bookshelf|573647|DCC49D|A8784B|2D3542|-.02,.36,.16|B -30 -2 0 5 73 23 a;B 30 -2 0 5 73 23 a;B 0 -38 0 66 5 27 a;B 0 35 0 66 5 27 a;B 0 -15 0 60 4 23 t;B -14 9 0 32 4 23 t;B 17 20 0 25 4 23 t;B 3 10 0 4 45 23 a;BOOKROWS;B 0 0 -12 59 70 2 w
+filing_cabinet|CE8F9C|343F49|A67B4C|30383E|.04,.43,.17|CABINET 0 -1 0 43 66 36 a;B 0 -24 20 37 15 3 a;B 0 -4 20 37 15 3 a;DRAWER 0 17 26 37 16 31 a;B 0 -23 23 16 2 3 m;B 0 -3 23 16 2 3 m;B 0 -29 0 39 5 32 d;DRAWERSLIDES 0 15 25 18
+ dresser|AF7544|E8DDC5|7C4A2D|353B3B|-.03,.42,-.13|CABINET 0 -2 0 65 49 31 t;B 0 25 0 71 6 35 w;B -17 13 18 28 13 3 a;DRAWER 17 13 24 28 13 27 w;B 0 -3 18 60 14 3 a;B 0 -20 18 60 14 3 a;DRESSERHANDLES;TURNEDFEET 25 -32 10 4 t;R -30 22 18 30 22 18 .6 t
+ lectern|9EB8C0|B97A4A|A37043|3A4D59|.05,.34,.49|B 0 -35 0 45 5 33 w;LECTERNSHEET;READINGTOP;B 0 25 19 47 3 4 w;R 12 23 -5 12 41 -5 1.2 d;E 12 42 -5 2 2 2 d
+ easel|A66C3B|EEE4C9|75482C|31403D|-.05,.28,.28|R -9 34 0 -28 -35 5 3 t;R 9 34 0 28 -35 5 3 t;R 0 31 -3 0 -35 -27 3 a;B 0 -10 4 53 5 11 a;B 0 9 5 43 38 3 w;B 0 34 4 15 5 8 a;O 0 36 8 3 1 m xy;CANVAS;R -24 -27 4 24 -27 4 1.6 t
+ drafting_table|364B67|D5B277|A27848|303A40|.04,.41,.30|B 0 -35 0 69 6 41 a;R -24 -32 0 -24 3 0 3 m;R 24 -32 0 24 3 0 3 m;R -24 3 0 24 3 0 3 m;TILTBOARD;O 27 4 0 12 1.7 w yz;GEARADJUST;R -24 -18 -13 -24 -18 13 2 a;R 24 -18 -13 24 -18 13 2 a
+ mannequin|BD8857|E5C896|8F603B|333B3B|.08,.30,-.08|ARTICULATEDBODY
+ dress_form|B84E69|E1CBA4|986D45|34414A|-.04,.34,.18|FORMTORSO;R 0 -15 0 0 -33 0 2 m;TRIPODBASE 0 -31 0 20 m;O 0 6 0 9 .6 w xz;FORMSEAMS;C 0 35 0 4 4 t
+chaise_longue|3E7B75|D8B97B|956139|2F3C43|.05,.55,.15|CHAISESURFACE;T -34,-10,-14/-24,-26,-14/18,-26,-14/31,-9,-14 2.5 m;T -34,-10,14/-24,-26,14/18,-26,14/31,-9,14 2.5 m;CUSH -29 18 0 18 8 27 w;R -24 -25 -14 -24 -25 14 2 m;R 23 -22 -14 23 -22 14 2 m
+ottoman|B25D3D|E7C58B|85552F|343936|.06,.66,.18|CUSH 0 -3 0 53 28 43 a;OTTOMANSEAMS;B 0 -19 0 46 4 36 t;TURNEDFEET 19 -25 14 3 t;TUFTBUTTONS
+folding_screen|36568F|DFD5B5|936333|273845|-.02,.30,.17|SCREENPANELS
+shoe_cabinet|E8E1CE|567A91|9C6D43|313C41|.03,.45,.18|CABINET 0 0 0 53 59 28 a;TILTSHOEDOOR -15 -.15;TILTSHOEDOOR 15 .55;B 0 -34 0 51 6 25 t;B 0 32 0 59 5 31 t
+wine_rack|85553A|D4B27B|AA7947|303A3D|.04,.46,.15|WINERACK;B -32 0 0 5 55 28 t;B 32 0 0 5 55 28 t;B 0 -29 0 69 5 32 a;B 0 29 0 69 5 32 a;R -30 -26 -13 30 26 -13 1.5 m
+ display_case|31434D|D3AD65|A77A4A|263A48|.03,.50,.15|VITRINE;B 0 -31 0 62 9 39 a;B 0 -35 0 55 4 33 w;B 0 26 -7 62 4 25 a;B 0 -12 0 55 1 34 v;B 0 7 0 55 1 34 v;R -28 -26 -16 -28 24 -16 1.4 m;R 28 -26 -16 28 24 -16 1.4 m;R -28 -26 16 -28 24 8 1.4 m;R 28 -26 16 28 24 8 1.4 m;E -14 -8 0 5 7 5 w;E 12 13 0 6 6 6 w
+folding_cot|6D8144|D8B479|9A6C42|303D3E|-.03,.72,.22|COTFABRIC;COTSCISSORS;CUSH -22 7 0 17 6 27 w;T -30,3,-14/30,3,-14 2 m;T -30,3,14/30,3,14 2 m
+vanity_table|D7A7A9|E5DAC2|AD8050|3E4249|.02,.48,.16|KIDNEYTOP;VANITYMIRRORS;B -19 -12 0 16 17 25 a;B 19 -12 0 16 17 25 a;B -19 -11 15 13 12 2 w;B 19 -11 15 13 12 2 w;E -19 -11 18 2 2 2 g;E 19 -11 18 2 2 2 g;CABRIOLE -25 -21 -10;CABRIOLE 25 -21 -10;CABRIOLE -25 -21 10;CABRIOLE 25 -21 10
+baby_high_chair|DF8239|E8DFC7|B18250|333D3C|.04,.42,.17|HIGHCHAIRSIDES;CUSH 0 -2 0 31 6 27 w;CUSH 0 17 -10 29 28 7 a;TRAY;B 0 -18 11 29 4 13 t;B 0 -31 12 35 4 17 t;R -12 -5 7 -12 11 10 1.5 m;R 12 -5 7 12 11 10 1.5 m;B 0 5 10 4 15 4 d
+ music_stand|D6C39A|3E5867|A37949|232B33|-.06,.35,.27|R 0 -35 0 0 5 0 2 m;TRIPODBASE 0 -31 0 23 m;FOLDINGBOOKREST;R 0 -6 0 9 -4 0 1.4 w;E 11 -4 0 2 2 2 d
+step_stool|C64A36|E5C99A|AD7946|363C3A|.03,.68,.16|STEPFRAME;B 0 11 -7 41 4 22 w;B 0 -7 12 41 4 21 t;R -18 -27 -13 18 -27 -13 1.5 a;R -18 -27 19 18 -27 19 1.5 a
+umbrella_stand|D6B5A6|C09355|A37649|2D3B42|.04,.58,.17|C 0 -30 0 20 5 a;O 0 28 0 18 1.6 m xz;UMBRELLABASKET;O 0 -24 0 18 1.5 m xz;B 0 -34 0 35 3 31 d
+"""
+DATA={}
+for row in ROWS.strip().splitlines():
+    key,a,w,t,d,pose,recipe=row.strip().split('|');DATA[key]=(a,w,t,d,tuple(map(float,pose.split(','))),recipe)
+assert set(DATA)==set(base._GROUPS['furniture'])
+all_specs={**decade_objects46.SUBJECTS,**decade_objects_b02_46.SUBJECTS,**decade_objects_b03_46.SUBJECTS}
+COLORS=MappingProxyType({k:'#'+r[0] for k,r in DATA.items()})
+SUBJECTS=MappingProxyType({k:replace(all_specs[k],color=COLORS[k]) for k in DATA})
+
+def _pose(b,start,roll=0,pitch=0,yaw=0,p=(0,0,0)):
+    cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);m=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
+    for part in b.parts[start:]:vv=part[0][0];vv[:,:3]=vv[:,:3]@m.T+p;vv[:,3:]=vv[:,3:]@m.T
+
+def _face(b,pts,c):base._sport_face(b,pts,c)
+
+def _cushion(b,p,w,h,d,c):
+    vs=[];ix=[];n=32;q=16;axes=np.array((w,h,d))/2
+    for j in range(q):
+        for i in range(n):
+            start=len(vs)
+            for jj,ii in ((j,i),(j,i+1),(j+1,i+1),(j+1,i)):
+                phi=np.clip(-math.pi/2+jj/q*math.pi,-math.pi/2+.0001,math.pi/2-.0001);th=ii/n*math.tau;u=np.array((math.cos(phi)*math.cos(th),math.sin(phi),math.cos(phi)*math.sin(th)));u/=np.sum(np.abs(u)**4)**.25;pos=u*axes;normal=np.sign(u)*np.abs(u)**3/axes;normal/=np.linalg.norm(normal);vs.append((* (pos+np.array(p)),*normal))
+            ix.extend((start,start+1,start+2,start,start+2,start+3))
+    b.add((np.array(vs,'f4'),np.array(ix,'u4')),c=c)
+
+def _fabric(b,length,width,profile,c,lines=False):
+    # ruled textile surface with a real longitudinal sag/bend profile
+    xx=np.array([p[0] for p in profile]);yy=np.array([p[1] for p in profile]);pts=[]
+    for i in range(32):
+        x0=-length/2+i*length/32;x1=x0+length/32;y0=float(np.interp(x0,xx,yy));y1=float(np.interp(x1,xx,yy))
+        for j in range(12):
+            z0=-width/2+j*width/12;z1=z0+width/12;drop=lambda z:2*(1-(z/(width/2))**2)
+            _face(b,[(x0,y0-drop(z0),z0),(x1,y1-drop(z0),z0),(x1,y1-drop(z1),z1),(x0,y0-drop(z1),z1)],c)
+    if lines:
+        for z in np.linspace(-width/2,width/2,11):b.add(b.tube([(x,float(np.interp(x,xx,yy))-2*(1-(z/(width/2))**2)+.25,z) for x in np.linspace(-length/2,length/2,40)],.35,False,8),c='w')
+
+def _cabinet(b,p,w,h,d,c):
+    x,y,z=p;b.B((x-w/2,y,z),(4,h,d),c);b.B((x+w/2,y,z),(4,h,d),c);b.B((x,y-h/2,z),(w+4,4,d+3),c);b.B((x,y+h/2,z),(w+4,4,d+3),c);b.B((x,y,z-d/2+1),(w,h,2),c)
+
+def _drawer(b,x,y,z,w,h,d,c):
+    b.B((x,y-h/2,z-d/2),(w,2,d),c);b.B((x-w/2,y,z-d/2),(2,h,d),c);b.B((x+w/2,y,z-d/2),(2,h,d),c);b.B((x,y,z-d),(w,h,2),c);b.B((x,y,z),(w+2,h+2,3),c);b.R((x-w*.23,y,z+3),(x+w*.23,y,z+3),1,'m')
+
+def _command(b,command):
+    a=command.split();op=a[0]
+    if op=='CUSH':_cushion(b,tuple(map(float,a[1:4])),*map(float,a[4:7]),a[7])
+    elif op=='CABINET':_cabinet(b,tuple(map(float,a[1:4])),*map(float,a[4:7]),a[7])
+    elif op=='DRAWER':_drawer(b,*map(float,a[1:7]),a[7])
+    elif op=='B':b.B(tuple(map(float,a[1:4])),tuple(map(float,a[4:7])),a[7])
+    elif op=='E':b.E(tuple(map(float,a[1:4])),tuple(map(float,a[4:7])),a[7])
+    elif op=='R':b.R(tuple(map(float,a[1:4])),tuple(map(float,a[4:7])),float(a[7]),a[8])
+    elif op=='O':b.O(tuple(map(float,a[1:4])),float(a[4]),float(a[5]),a[6],a[7])
+    elif op=='L':b.L(tuple(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
+    elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
+    elif op=='C':b.C(tuple(map(float,a[1:4])),float(a[4]),float(a[5]),a[6])
+    elif op=='BENCHSLATS':
+        for z in np.linspace(-13,13,6):b.B((0,0,z),(75,3,4),'t')
+        for y in (10,17,24,31):b.B((0,y,-15-(y-10)*.12),(75,4,3),'t')
+        for x in (-29,29):b.R((x,-3,-14),(x,32,-19),2,'d')
+    elif op=='BENCHENDS':
+        for x in (-32,32):
+            b.add(b.tube([(x,-28,-14),(x,-17,-10),(x,-4,-12),(x,6,-8),(x,11,1),(x,10,14)],2.5,False,12),c='d');b.R((x,-28,17),(x,-3,12),2.5,'d');b.R((x,-2,-13),(x,-2,14),2.5,'d');b.O((x,-11,0),8,1.5,'d','yz')
+    elif op=='ROCKERS':
+        for x in (-15,15):
+            pts=[(x,-29+12*(z/31)**2,z) for z in np.linspace(-31,31,40)];b.add(b.tube(pts,2.8,False,12),c='a');b.R((x,-24,-16),(x,-2,-12),2.2,'t')
+    elif op=='SPINDLES':
+        for x in np.linspace(-10,10,7):b.R((x,0,-12),(x,33,-17),1.1,'t')
+    elif op=='CANESEAT':
+        for x in np.linspace(-13,13,14):b.R((x,-1,-12),(x,-1,13),.7,'w')
+        for z in np.linspace(-12,13,13):b.R((-13,0,z),(13,0,z),.7,'w')
+        b.add(b.tube([(-14,-1,-13),(-14,-1,14),(14,-1,14),(14,-1,-13)],2,True,12),c='a')
+    elif op=='MESHBACK':
+        b.add(b.tube([(-17,1,-13),(-18,26,-17),(-11,37,-16),(11,37,-16),(18,26,-17),(17,1,-13)],2,False,12),c='d')
+        for y in np.linspace(4,32,13):w=17-3*max(0,y-24)/10;b.R((-w,y,-14-y*.07),(w,y,-14-y*.07),.65,'w')
+        for x in np.linspace(-14,14,11):b.R((x,3,-14),(x,33,-16),.6,'d')
+        b.B((0,8,-12),(27,5,4),'d')
+    elif op=='CASTERSTAR':
+        for t in np.linspace(0,math.tau,5,endpoint=False):x,z=23*math.cos(t),23*math.sin(t);b.R((0,-25,0),(x,-30,z),2,'m');b.O((x,-33,z),3,1.3,'d','xy')
+    elif op=='SADDLESEAT':
+        for i in range(20):
+            x=-20+i*2;xx=x+2;y=4+5*(x/20)**2;yy=4+5*(xx/20)**2;_face(b,[(x,y,-14),(xx,yy,-14),(xx,yy,14),(x,y,14)],'a')
+        b.B((0,1,0),(34,5,25),'w')
+    elif op=='COATHOOKS':
+        for t in np.linspace(0,math.tau,6,endpoint=False):
+            pts=[(r*math.cos(t),y,r*math.sin(t)) for r,y in ((2,14),(8,22),(15,31),(16,37),(13,41),(10,38))];b.add(b.tube(pts,1.8,False,12),c='a');b.E(pts[-1],(2.6,2.6,2.6),'w')
+    elif op=='HANGERSHOULDERS':
+        for sign in (-1,1):b.add(b.tube([(0,6,0),(sign*10,4,0),(sign*22,-3,0),(sign*29,-9,0)],4,False,16),c='t')
+        b.R((-26,-10,0),(26,-10,0),1.8,'w')
+    elif op=='CRIBENDS':
+        for x in (-28,28):
+            b.B((x,4,0),(4,42,32),'a');b.add(b.tube([(x,25,-16),(x,31,0),(x,25,16)],2,False,12),c='t')
+    elif op=='CRIBRAIL':
+        b.B((0,22,-16),(56,4,3),'a')
+        for x in np.linspace(-24,24,13):b.R((x,-10,-16),(x,22,-16),1,'a')
+        start=len(b.parts);b.B((0,15,17),(51,4,3),'a');b.B((0,-8,17),(51,3,3),'a')
+        for x in np.linspace(-23,23,12):b.R((x,-8,17),(x,15,17),1,'a')
+        for x in (-25,25):b.O((x,-8,17),2.5,.7,'m','xy')
+    elif op=='BUNKFRAME':
+        for x in (-32,32):
+            for z in (-17,17):b.add(b.tube([(x,-32,z),(x,35,z),(x*.9,40,z)],2.2,False,12),c='a')
+    elif op=='BUNKGUARD':
+        for z in (-18,18):b.R((-29,36,z),(29,36,z),1.7,'a');b.R((-29,29,z),(29,29,z),1.3,'a')
+    elif op=='LADDER':
+        x,y,z,h,n=map(float,a[1:6]);b.R((x-6,y,z),(x-6,y+h,z),1.6,'a');b.R((x+6,y,z),(x+6,y+h,z),1.6,'a')
+        for yy in np.linspace(y+4,y+h-4,int(n)):b.R((x-6,yy,z),(x+6,yy,z),1.3,'w')
+    elif op=='HAMMOCKFABRIC':
+        _fabric(b,70,27,[(-35,8),(-28,-3),(0,-15),(28,-3),(35,8)],'a',True)
+        for x in (-35,35):
+            b.R((x,8,-14),(x,8,14),1.5,'t')
+            for z in np.linspace(-13,13,11):b.R((x,8,z),(x/35*42,21,0),.5,'w')
+    elif op=='HAMMOCKSTAND':
+        for z in (-7,7):b.add(b.tube([(-44,24,z),(-32,-16,z),(0,-31,z),(32,-16,z),(44,24,z)],3,False,16),c='t')
+        b.R((-28,-25,-20),(-28,-25,20),3,'d');b.R((28,-25,-20),(28,-25,20),3,'d')
+    elif op=='HEADBOARD':
+        _cushion(b,(-35,12,0),8,45,45,'a')
+        for z in (-13,0,13):b.E((-29,15,z),(1,1.3,1.3),'w')
+        b.R((-34,-12,-20),(-34,34,-20),1,'t');b.R((-34,-12,20),(-34,34,20),1,'t')
+    elif op=='TURNEDFEET':
+        x,y,z,r=map(float,a[1:5]);c=a[5]
+        for xx in (-x,x):
+            for zz in (-z,z):b.L((xx,y,zz),[(0,-5),(r*.6,-5),(r,-2),(r*.7,2),(r,5),(0,5)],c)
+    elif op=='BEDSEAMS':
+        for z in (-18,18):b.R((-31,1,z),(31,1,z),.55,'t')
+        for x in (0,8,16,24):b.R((x,8,-18),(x,8,18),.5,'w')
+    elif op=='SOFAARMS':
+        for x in (-37,37):
+            _cushion(b,(x,0,0),13,24,40,'a');b.add(b.tube([(x,10,16),(x,15,11),(x,16,-8),(x,22,-15)],3,False,12),c='w')
+    elif op=='SOFATUFTS':
+        for x in (-24,-12,0,12,24):b.E((x,22,-6),(1.2,1.2,1),'w');b.add(b.tube([(x-5,28,-7),(x,22,-6),(x+5,28,-7)],.4,False,8),c='w')
+    elif op=='OVALTOP':
+        b.add(b.lathe([(0,-2),(1,-2),(1,2),(0,2)],64),(0,8,0),(43,1,25),'t')
+        for z in np.linspace(-18,18,8):x=40*math.sqrt(1-(z/24)**2);b.R((-x,10.2,z),(x,10.2,z),.20,'s')
+    elif op=='TRESTLES':
+        for x in (-25,25):
+            b.R((x,5,-15),(x,-29,-23),3.2,'a');b.R((x,5,15),(x,-29,23),3.2,'a');b.R((x,-15,-19),(x,-15,19),2.5,'t');b.R((x,4,-17),(x,4,17),3,'t')
+        b.R((-27,-15,0),(27,-15,0),3,'a')
+    elif op=='TABLEJOINERY':
+        for x in (-28,28):b.B((x,-14,0),(2,9,11),'w');b.R((x,5,-12),(x,5,12),.6,'d')
+    elif op=='SLEDLEG':
+        x=float(a[1]);b.add(b.tube([(x,5,-16),(x,-29,-17),(x,-29,17),(x,5,16)],2.4,False,12),c='d')
+    elif op=='DESKGRAIN':
+        for z in (-10,-4,3,9):b.R((-34,10.8,z),(34,10.8,z),.2,'t')
+    elif op=='ARCHCROWN':
+        b.add(b.tube([(-26,35,0),(-15,40,0),(0,42,0),(15,40,0),(26,35,0)],2.5,False,16),c='a')
+    elif op=='HINGEDDOOR':
+        x,y,z,w,h,angle=map(float,a[1:7]);c=a[7];start=len(b.parts);b.B((w/2,0,0),(w,h,3),c);b.B((w/2,0,2),(w-5,h-8,1),'w');b.E((w-4,0,4),(1.5,1.5,1.5),'g');_pose(b,start,0,0,angle,p=(x,y,z))
+        for yy in (-h*.32,h*.32):b.C((x,yy,z),1.3,5,'m')
+    elif op=='BOOKROWS':
+        for i,x in enumerate(np.linspace(-24,-4,5)):b.B((x,-27,3),(3,19+(i%2)*4,16),'w' if i%2 else 't')
+        for i,x in enumerate(np.linspace(-24,-4,6)):b.B((x,-1,3),(2.7,16,15),'a' if i%2 else 'w')
+        for i,x in enumerate((10,15,20,25)):b.B((x,27,3),(3,10,16),'t' if i%2 else 'w')
+        b.B((17,-32,3),(23,6,17),'w')
+    elif op=='DRAWERSLIDES':
+        x,y,z,w=map(float,a[1:5]);b.R((x-w,y-6,5),(x-w,y-6,z),1,'m');b.R((x+w,y-6,5),(x+w,y-6,z),1,'m')
+    elif op=='DRESSERHANDLES':
+        for y in (-20,-3):
+            for x in (-17,17):b.add(b.tube([(x-4,y+1,20),(x-3,y-2,22),(x+3,y-2,22),(x+4,y+1,20)],.9,False,10),c='g')
+        b.E((-17,13,21),(1.8,1.8,1.8),'g')
+    elif op=='LECTERNSHEET':
+        _face(b,[(-12,-32,-8),(12,-32,-8),(8,17,9),(-8,17,9)],'v');b.R((-12,-32,-8),(-8,17,9),1.3,'m');b.R((12,-32,-8),(8,17,9),1.3,'m')
+    elif op=='READINGTOP':_face(b,[(-26,19,-16),(26,19,-16),(26,27,20),(-26,27,20)],'v');b.R((-26,27,20),(26,27,20),1.2,'m')
+    elif op=='CANVAS':
+        _face(b,[(-19,-7,7),(19,-7,7),(19,25,7),(-19,25,7)],'w');_face(b,[(-15,-4,7.3),(14,-4,7.3),(14,9,7.3),(-15,15,7.3)],'a');b.E((8,18,7.5),(4,4,.3),'w')
+    elif op=='TILTBOARD':
+        start=len(b.parts);b.B((0,15,0),(67,4,45),'t');b.B((0,18,0),(57,1,36),'w');b.B((0,19,20),(65,3,3),'a');_pose(b,start,.0,.48,.0,p=(0,0,0));b.R((-24,1,0),(-24,10,14),2,'m');b.R((24,1,0),(24,10,14),2,'m')
+    elif op=='GEARADJUST':
+        for t in np.linspace(0,math.tau,16,endpoint=False):b.R((29,4+10*math.cos(t),10*math.sin(t)),(29,4+13*math.cos(t),13*math.sin(t)),.7,'w')
+        b.R((29,4,0),(36,4,0),1.5,'m');b.R((36,4,0),(36,12,0),1.5,'m');b.E((36,14,0),(2,3,2),'d')
+    elif op=='ARTICULATEDBODY':
+        b.E((0,9,0),(11,16,6),'t');b.E((0,32,0),(7,9,6),'w');b.E((0,-8,0),(9,6,6),'t')
+        joints=[(-9,18,0),(-17,4,3),(-13,-9,7),(9,18,0),(22,25,0),(17,38,2),(-5,-12,0),(-11,-27,1),(-10,-43,4),(5,-12,0),(12,-26,-7),(18,-38,-2)]
+        for j in joints:b.E(j,(3.4,3.4,3.4),'w')
+        for i in (0,3,6,9):b.R(joints[i],joints[i+1],2.7,'t');b.R(joints[i+1],joints[i+2],2.1,'t')
+        b.E((-10,-44,8),(4,2,7),'a');b.E((18,-39,2),(4,2,7),'a');b.R((0,23,0),(0,26,0),2,'m')
+    elif op=='FORMTORSO':
+        b.L((0,0,0),[(0,-16),(15,-16),(13,-8),(8,4),(11,16),(15,22),(8,28),(4,29),(4,34),(0,34)],'a');b.E((-6,18,7),(5,5,3),'a');b.E((6,18,7),(5,5,3),'a')
+    elif op=='TRIPODBASE':
+        x,y,z,r=map(float,a[1:5]);c=a[5]
+        for t in np.linspace(0,math.tau,3,endpoint=False):b.R((x,y,z),(x+r*math.cos(t),y-6,z+r*math.sin(t)),2,c)
+    elif op=='FORMSEAMS':
+        for t in np.linspace(0,math.tau,8,endpoint=False):b.add(b.tube([(r*math.cos(t),y,r*math.sin(t)) for r,y in ((15,-15),(13,-8),(8,4),(11,16),(14,22),(8,28))],.4,False,8),c='w')
+    elif op=='CHAISESURFACE':
+        _fabric(b,77,32,[(-38,31),(-29,15),(-18,-3),(7,-8),(24,-1),(38,-6)],'a',False)
+        for z in (-16,16):b.add(b.tube([(x,y,z) for x,y in ((-38,31),(-29,15),(-18,-3),(7,-8),(24,-1),(38,-6))],2,False,14),c='m')
+        for x in np.linspace(-20,30,9):y=float(np.interp(x,[-38,-29,-18,7,24,38],[31,15,-3,-8,-1,-6]));b.R((x,y+.3,-14),(x,y+.3,14),.5,'w')
+    elif op=='OTTOMANSEAMS':
+        for z in (-18,18):b.R((-22,10,z),(22,10,z),.6,'w')
+        for x in (-23,23):b.R((x,10,-18),(x,10,18),.6,'w')
+    elif op=='TUFTBUTTONS':
+        for x in (-12,0,12):
+            for z in (-10,10):b.E((x,11,z),(1.3,.8,1.3),'w')
+    elif op=='SCREENPANELS':
+        for x,ang in ((-24,-.43),(0,.38),(24,-.43)):
+            start=len(b.parts);b.B((-11,0,0),(3,65,5),'a');b.B((11,0,0),(3,65,5),'a');b.B((0,31,0),(21,3,5),'a');b.B((0,-31,0),(21,3,5),'a');b.B((0,0,0),(19,59,1),'w')
+            for xx in (-6,0,6):b.R((xx,-28,1),(xx,28,1),.7,'t')
+            for yy in (-20,-7,7,20):b.R((-9,yy,1),(9,yy,1),.7,'t')
+            _pose(b,start,0,0,ang,p=(x,0,0))
+        for x in (-12,12):
+            for y in (-22,22):b.C((x,y,2),1.2,6,'m')
+    elif op=='TILTSHOEDOOR':
+        y,ang=map(float,a[1:3]);start=len(b.parts);b.B((0,0,15),(46,25,3),'w');b.B((0,-10,5),(43,3,19),'t');b.B((0,8,18),(21,2,3),'d')
+        for x in (-15,-5,5,15):b.B((x,-1,17),(2,10,1),'a')
+        pivot=np.array((0,-12.5,15))
+        for part in b.parts[start:]:part[0][0][:,:3]-=pivot
+        _pose(b,start,0,ang,0,p=(0,y-12.5,15))
+    elif op=='WINERACK':
+        for x in (-22,0,22):
+            for y in (-17,8):
+                for z in (-10,10):b.O((x,y,z),11,1.8,'t','xy')
+                for t in np.linspace(0,math.tau,6,endpoint=False):b.R((x+11*math.cos(t),y+11*math.sin(t),-10),(x+11*math.cos(t),y+11*math.sin(t),10),1.3,'t')
+    elif op=='VITRINE':
+        for x in (-29,29):
+            b.add(b.tube([(x,-26,17),(x,4,16),(x,19,11),(x,25,3),(x,25,-17)],1.5,False,12),c='m')
+        for y,z in ((-23,16),(8,15),(22,8)):b.R((-29,y,z),(29,y,z),.6,'v')
+        b.B((0,0,-17),(56,50,.6),'v')
+    elif op=='COTFABRIC':_fabric(b,65,29,[(-32,3),(-22,1),(0,-1),(22,1),(32,3)],'a',True)
+    elif op=='COTSCISSORS':
+        for z in (-15,15):b.R((-27,0,z),(11,-29,z),2,'m');b.R((27,0,z),(-11,-29,z),2,'m');b.O((0,-20,z),3,1,'w','xy')
+        b.R((-11,-29,-15),(-11,-29,15),2,'m');b.R((11,-29,-15),(11,-29,15),2,'m')
+    elif op=='KIDNEYTOP':
+        pts=[(x,math.sin(t)*18*(1-.35*max(0,math.sin(t)))) for t in np.linspace(0,math.tau,48,endpoint=False) for x in [34*math.cos(t)]];base._tool_prism(b,pts,4,'t');vv=b.parts[-1][0][0];m=np.array(((1,0,0),(0,0,-1),(0,1,0)));vv[:,:3]=vv[:,:3]@m.T+(0,0,0);vv[:,3:]=vv[:,3:]@m.T
+    elif op=='VANITYMIRRORS':
+        for x,w,ang in ((-23,15,-.4),(0,25,0),(23,15,.4)):
+            start=len(b.parts);b.B((0,24,-12),(w,35,3),'a');b.B((0,24,-10),(w-4,31,1),'m');b.B((0,2,-12),(w+2,4,5),'w');_pose(b,start,0,0,ang,p=(x,0,0))
+    elif op=='CABRIOLE':
+        x,y,z=map(float,a[1:4]);sign=1 if x>0 else -1;b.add(b.tube([(x,y,z),(x+sign*3,y-5,z),(x,y-13,z),(x-sign*3,y-19,z)],2,False,12),c='t')
+    elif op=='HIGHCHAIRSIDES':
+        for x in (-18,18):
+            b.add(b.tube([(x,-34,22),(x,-29,19),(x,25,-12),(x,30,-13)],3,False,14),c='t');b.add(b.tube([(x,-34,-20),(x,-28,-17),(x,-2,-5)],3,False,14),c='t')
+            for y in (-27,-20,-13):b.E((x,y,12-y*.2),(1,1,1),'d')
+        b.R((-18,-28,-16),(18,-28,-16),2,'m')
+    elif op=='TRAY':
+        b.add(b.lathe([(0,-2),(1,-2),(1,1),(.9,2),(0,2)],48),(0,11,15),(24,1,13),'w');b.add(b.tube([(-21,13,13),(-18,13,23),(18,13,23),(21,13,13)],1,False,12),c='a')
+    elif op=='FOLDINGBOOKREST':
+        for sign in (-1,1):
+            b.R((0,6,0),(sign*25,6,0),1.2,'a');b.R((0,6,0),(sign*25,34,-5),1.2,'a');b.R((0,34,-5),(sign*25,6,0),1.2,'a');b.R((sign*25,6,0),(sign*25,34,-5),1.2,'a');b.R((0,34,-5),(sign*25,34,-5),1.2,'a');b.B((sign*12,5,3),(25,3,9),'a')
+        b.R((0,6,0),(0,34,-5),1.4,'m')
+    elif op=='STEPFRAME':
+        for x in (-20,20):
+            pts=[(x,-28,-19),(x,9,-19),(x,11,-7),(x,-5,4),(x,-7,21),(x,-28,21)];b.add(b.tube(pts,2.5,False,12),c='a');b.R((x,-28,-19),(x,-28,21),2.5,'a');b.R((x,-28,10),(x,-9,10),1.7,'a')
+    elif op=='UMBRELLABASKET':
+        for t in np.linspace(0,math.tau,16,endpoint=False):b.add(b.tube([(17*math.cos(t),-27,17*math.sin(t)),(15*math.cos(t),0,15*math.sin(t)),(18*math.cos(t),28,18*math.sin(t))],1.2,False,10),c='a')
+        b.O((0,0,0),15,1.2,'m','xz')
+    else:raise ValueError('Unimplemented furniture operation '+op)
+
+def geometry(spec,color,base_parts=None):
+    # Preserve the current accumulated renderer as the source of truth for fallback.
+    original=base.geometry(spec,color,base_parts)
+    if spec.key not in DATA:return original
+    a,w,t,d,pose,recipe=DATA[spec.key];b=_Builder(base._linear('#'+a));b.colors.update(a=base._linear('#'+a),w=base._linear('#'+w),t=base._linear('#'+t),d=base._linear('#'+d),m=base._linear('#C4CDCE'),v=base._linear('#9BB5BD'),g=base._linear('#C5A15C'),s=tuple(v*.62 for v in base._linear('#'+t)))
+    for command in recipe.split(';'):_command(b,command)
+    _pose(b,0,*pose)
+    return [(mesh,tint,.58 if tint==b.colors['m'] else .06 if tint==b.colors['v'] else .02,.27 if tint==b.colors['m'] else .17 if tint==b.colors['v'] else .62 if tint in (b.colors['a'],b.colors['w']) else .47) for mesh,tint,mm,rr in b.parts]
--- before/src/objects_visual46.py
+++ after/src/objects_visual46.py
@@ -0,0 +1,2668 @@
+"""Material-aware redesigns for the 573 original everyday-object sculptures.
+
+No hashes, date seeds or pseudo-random palettes. Authored finish families follow
+real materials and functions; dimensional contact surfaces, rims, panel seams,
+wheel sidewalls and object-specific components are rebuilt in the geometry hook.
+"""
+from __future__ import annotations
+import math
+import numpy as np
+from decade_objects_b02_46 import _Builder
+VERSION='46.visual.2'
+
+def _linear(h):
+    rgb=np.array([int(h[i:i+2],16)/255 for i in (1,3,5)],dtype=float)
+    return tuple(np.where(rgb<=.04045,rgb/12.92,((rgb+.055)/1.055)**2.4))
+
+# Main enamel / secondary finish / warm hardware / elastomer or shadow.
+_FINISHES={
+'lagoon':('#37AFA1','#F2E8CC','#CE9452','#193B48'),
+'coral':('#DF6956','#F4DDB6','#477C8E','#382C3D'),
+'cobalt':('#365FC2','#D0E8DF','#D9A44D','#202E44'),
+'ochre':('#D9AA40','#EEE4CB','#688783','#383E48'),
+'berry':('#923F58','#E9D3BB','#D2A76F','#2D3548'),
+'violet':('#8C79C1','#E5EAB5','#CEA78F','#30374D'),
+'olive':('#748A49','#E5D5A9','#BC745A','#303D36'),
+'clay':('#BE7556','#D2E2DF','#587A83','#3E3036'),
+'porcelain':('#E9E4D4','#58A6AC','#C5A164','#27394D'),
+'steel':('#6D879F','#E5DAC4','#C67A45','#283342'),
+'brass':('#C49B57','#EBD8BD','#466A78','#303443'),
+'carbon':('#374451','#B5D6CE','#D29B54','#1D2630'),
+}
+# group, default finish, manufacturing treatment. Membership is embedded below.
+_GROUPS={}
+_DESIGNS={}
+
+def _register(group,keys,finish,mode):
+    _GROUPS[group]=keys.split()
+    for key in keys.split():
+        if key in _DESIGNS:raise ValueError('visual key appears twice: '+key)
+        _DESIGNS[key]=(finish,mode)
+
+def _finish(name,keys):
+    for key in keys.split():
+        if key not in _DESIGNS:raise KeyError(key)
+        _DESIGNS[key]=(name,_DESIGNS[key][1])
+
+# Static, semantically curated assignments; every member has an existing unique
+# authored base structure. No generic object body is substituted here.
+_register('workshop', 'hammer claw_hammer mallet screwdriver adjustable_wrench pipe_wrench pliers locking_pliers scissors handsaw hacksaw axe pickaxe shovel garden_fork rake hoe crowbar spirit_level tape_measure vernier_caliper micrometer hand_drill power_drill soldering_iron bench_vise c_clamp paint_roller paintbrush putty_knife trowel staple_gun caulking_gun wheelbarrow ladder stepladder ball_peen_hammer adze wood_plane spokeshave wood_chisel gimlet coping_saw brace_drill bolt_cutter rivet_gun wire_stripper ratchet_socket_wrench hex_key pipe_cutter tile_cutter', 'cobalt', 'grip')
+_register('kitchen', 'frying_pan saucepan stockpot wok kettle teapot coffee_pot french_press coffee_grinder rolling_pin whisk ladle slotted_spatula colander strainer grater corkscrew can_opener nutcracker_tool mortar_pestle meat_grinder citrus_press food_scale pressure_cooker rotary_eggbeater pizza_cutter butter_churn cheese_press bundt_pan muffin_pan ice_cube_tray egg_cup chopsticks spoon fork butter_dish toast_rack napkin_holder dish_rack cleaver peeler garlic_press potato_masher kitchen_tongs skimmer fish_slice pasta_server pastry_wheel salad_spinner mandoline_slicer bamboo_steamer tagine samovar sugar_tongs', 'brass', 'kitchen')
+_register('appliances', 'toaster blender stand_mixer microwave refrigerator washing_machine vacuum_cleaner electric_iron sewing_machine desk_fan hair_dryer telephone camera computer_mouse keyboard monitor printer projector radio television game_controller flashlight table_lamp radiator boiler air_conditioner ceiling_fan dishwasher rice_cooker waffle_iron sandwich_press electric_kettle induction_hob electric_hotplate electric_blanket_controller dehumidifier humidifier air_purifier food_dehydrator', 'lagoon', 'panel')
+_register('office', 'abacus typewriter paperclip stapler hole_punch adhesive_tape_dispenser pencil_sharpener fountain_pen compass_drawing rubber_stamp ink_bottle book globe hourglass cash_register banknote_counter safe quill_pen dip_pen chalk chalkboard_eraser inkstone calligraphy_brush slide_rule calculator clipboard ring_binder letter_opener sealing_wax_stamp paper_guillotine book_press desk_organizer business_card_holder document_scanner', 'berry', 'document')
+_register('furniture', 'park_bench rocking_chair office_chair stool coat_stand coat_hanger crib bunk_bed hammock bed sofa table desk wardrobe bookshelf filing_cabinet dresser lectern easel drafting_table mannequin dress_form chaise_longue ottoman folding_screen shoe_cabinet wine_rack display_case folding_cot vanity_table baby_high_chair music_stand step_stool umbrella_stand', 'clay', 'furniture')
+_register('housecare', 'watering_can spray_bottle bucket toilet urinal bathtub washbasin shower_head faucet trash_can dustpan broom mop carpet_beater washboard plunger toilet_brush toilet_paper_holder towel_rack soap_dispenser toothbrush razor comb hairbrush hand_mirror ironing_board clothespin door_knob door_hinge squeegee feather_duster lint_roller laundry_basket clothes_drying_rack bathtub_stop sink_trap shower_caddy soap_dish nail_clippers', 'porcelain', 'housecare')
+_register('accessories', 'suitcase backpack umbrella spectacles padlock key zipper safety_pin shoehorn boot_jack shoe_last shopping_cart baby_stroller buttonhook tatting_shuttle belt_buckle suspender_clip cufflink brooch tie_clip pocket_watch wristwatch pocket_compass wallet coin_purse eyeglass_case thimble seam_ripper needle_threader spool pincushion embroidery_hoop', 'berry', 'accessory')
+_register('games', 'chess_knight chess_rook chess_bishop chess_queen chess_king chess_pawn domino die spinning_top yo_yo rubiks_cube go_board backgammon_board mancala_board mahjong_tile playing_card dice_cup dice_tower jigsaw_piece tangram soma_cube pentomino chinese_checkers_board connect_four tower_blocks cup_and_ball diabolo jacobs_ladder marble_run pinball_machine foosball_table air_hockey_table billiard_table', 'ochre', 'game')
+_register('sports', 'skateboard roller_skate ice_skate snowshoe ski sled tennis_racket badminton_racket baseball_glove baseball_bat golf_club bowling_pin bowling_ball basketball_hoop football_helmet fencing_mask archery_bow fishing_rod binoculars lifebuoy diving_fins scuba_tank parachute tent table_tennis_paddle squash_racket cricket_bat hockey_stick lacrosse_stick rugby_ball sports_discus shot_put javelin vaulting_pole', 'cobalt', 'sport')
+_register('vehicles', 'bicycle unicycle kick_scooter motorcycle car bus pickup_truck dump_truck fire_engine ambulance tractor excavator bulldozer forklift road_roller concrete_mixer_truck steam_locomotive tram cable_car sailboat canoe submarine tugboat airplane helicopter glider rocket space_shuttle satellite space_station anchor ship_wheel propeller tricycle tandem_bicycle recumbent_bicycle snowmobile snowplow garbage_truck tanker_truck tow_truck snowcat rickshaw dog_sled airship', 'steel', 'vehicle')
+_register('architecture', 'tower_crane wind_turbine water_wheel windmill lighthouse water_tower pagoda torii triumphal_arch suspension_bridge drawbridge igloo castle pyramid observatory radio_telescope oil_derrick cooling_tower grain_silo solar_panel greenhouse gazebo barn watermill quonset_hut truss_bridge cantilever_bridge aqueduct dam lock_gate weir harbor_breakwater stupa minaret bell_tower triumphal_column obelisk geodesic_dome yurt sod_house', 'porcelain', 'architecture')
+_register('physics', 'tesla_coil van_de_graaff orrery gyroscope newtons_cradle prism horseshoe_magnet electromagnet electric_motor transformer oscilloscope multimeter geiger_counter gears pulley piston crankshaft ball_bearing coil_spring chain bolt wing_nut lever inclined_plane screw_jack hydraulic_jack flywheel universal_joint rack_and_pinion worm_gear cam_follower leaf_spring flange_coupling capacitor vacuum_tube knife_switch electroscope', 'brass', 'mechanism')
+_register('laboratory', 'telescope microscope balance_scale erlenmeyer_flask round_bottom_flask beaker graduated_cylinder test_tube_rack retort_stand bunsen_burner funnel pipette centrifuge petri_dish desiccator distillation_apparatus anemometer rain_gauge barometer sextant surveying_theodolite volumetric_flask separatory_funnel burette wash_bottle buchner_funnel kipp_apparatus reagent_bottle laboratory_spatula crucible_tongs crucible muffle_furnace spectrophotometer refractometer thermometer', 'lagoon', 'laboratory')
+_register('healthcare', 'syringe stethoscope crutches walker prosthetic_leg first_aid_box wheelchair otoscope ophthalmoscope reflex_hammer tongue_depressor laryngoscope surgical_forceps hemostat scalpel surgical_retractor dental_mirror dental_probe dental_chair sphygmomanometer pulse_oximeter ecg_machine defibrillator nebulizer oxygen_mask iv_stand infusion_pump surgical_tray kidney_dish ambulance_stretcher hospital_bed cervical_collar hearing_aid', 'porcelain', 'medical')
+_register('street', 'fire_extinguisher street_lamp traffic_light mailbox postbox fire_hydrant vending_machine atm ticket_gate turnstile parking_meter bollard road_sign speed_bump manhole_cover drain_grate traffic_cone road_barrier guardrail pedestrian_signal street_name_sign bus_shelter telephone_booth public_drinking_fountain bicycle_rack parking_boom_gate speed_camera cctv_camera emergency_call_pillar sand_bin tree_grate utility_pole sewer_vent', 'cobalt', 'street')
+_finish('coral','claw_hammer power_drill staple_gun caulking_gun bolt_cutter rivet_gun wire_stripper paint_roller putty_knife trowel dustpan broom mop trash_can')
+
+_finish('ochre','hammer mallet spirit_level tape_measure shovel garden_fork rake hoe axe pickaxe wheelbarrow ladder stepladder tile_cutter pipe_cutter hand_drill brace_drill gimlet wood_chisel wood_plane spokeshave')
+_finish('carbon','adjustable_wrench pipe_wrench pliers locking_pliers vernier_caliper micrometer bench_vise c_clamp ratchet_socket_wrench hex_key crowbar soldering_iron')
+_finish('olive','handsaw hacksaw coping_saw ball_peen_hammer adze paintbrush screwdriver scissors')
+_finish('brass','frying_pan saucepan stockpot wok kettle coffee_pot french_press coffee_grinder butter_churn cheese_press samovar bamboo_steamer')
+_finish('lagoon','teapot egg_cup butter_dish toast_rack napkin_holder dish_rack salad_spinner mortar_pestle colander strainer')
+_finish('berry','rolling_pin whisk ladle slotted_spatula grater corkscrew can_opener nutcracker_tool meat_grinder rotary_eggbeater pizza_cutter cleaver peeler')
+_finish('ochre','citrus_press food_scale pressure_cooker bundt_pan muffin_pan ice_cube_tray chopsticks spoon fork garlic_press potato_masher kitchen_tongs skimmer fish_slice pasta_server pastry_wheel mandoline_slicer tagine sugar_tongs')
+_finish('coral','toaster stand_mixer sewing_machine electric_iron hair_dryer telephone electric_kettle')
+_finish('cobalt','blender microwave refrigerator washing_machine dishwasher rice_cooker')
+_finish('ochre','vacuum_cleaner desk_fan ceiling_fan table_lamp electric_hotplate electric_blanket_controller food_dehydrator')
+_finish('carbon','camera monitor printer projector radio television game_controller computer_mouse keyboard induction_hob')
+_finish('violet','flashlight radiator boiler air_conditioner waffle_iron sandwich_press dehumidifier humidifier air_purifier')
+_finish('cobalt','abacus typewriter slide_rule calculator cash_register banknote_counter document_scanner')
+_finish('lagoon','paperclip stapler hole_punch adhesive_tape_dispenser pencil_sharpener clipboard ring_binder desk_organizer business_card_holder')
+_finish('brass','fountain_pen compass_drawing rubber_stamp ink_bottle quill_pen dip_pen inkstone calligraphy_brush letter_opener sealing_wax_stamp')
+_finish('clay','book globe hourglass chalk chalkboard_eraser paper_guillotine book_press safe')
+_finish('lagoon','park_bench stool table bookshelf')
+
+_finish('berry','rocking_chair wardrobe dresser chaise_longue ottoman vanity_table')
+_finish('cobalt','office_chair desk filing_cabinet drafting_table folding_screen music_stand')
+_finish('ochre','coat_stand coat_hanger crib bunk_bed baby_high_chair step_stool umbrella_stand')
+_finish('olive','hammock bed sofa lectern easel mannequin dress_form shoe_cabinet wine_rack display_case folding_cot')
+_finish('lagoon','watering_can spray_bottle bucket toilet urinal bathtub washbasin shower_head faucet sink_trap shower_caddy soap_dish bathtub_stop')
+_finish('violet','toilet_brush toilet_paper_holder towel_rack soap_dispenser toothbrush razor comb hairbrush hand_mirror nail_clippers')
+_finish('coral','carpet_beater washboard plunger ironing_board clothespin squeegee feather_duster lint_roller laundry_basket clothes_drying_rack')
+_finish('brass','door_knob door_hinge padlock key spectacles belt_buckle suspender_clip cufflink brooch tie_clip pocket_watch wristwatch pocket_compass thimble needle_threader')
+_finish('coral','suitcase backpack umbrella shopping_cart baby_stroller wallet coin_purse eyeglass_case')
+_finish('lagoon','zipper safety_pin shoehorn boot_jack shoe_last seam_ripper spool pincushion embroidery_hoop buttonhook tatting_shuttle')
+_finish('porcelain','chess_knight chess_rook chess_bishop chess_queen chess_king chess_pawn domino die playing_card mahjong_tile')
+_finish('coral','spinning_top yo_yo rubiks_cube jigsaw_piece pentomino cup_and_ball diabolo')
+_finish('clay','go_board backgammon_board mancala_board dice_cup dice_tower tangram soma_cube chinese_checkers_board connect_four tower_blocks jacobs_ladder marble_run')
+_finish('cobalt','pinball_machine foosball_table air_hockey_table billiard_table')
+_finish('berry','skateboard roller_skate ice_skate snowshoe ski sled tennis_racket badminton_racket table_tennis_paddle squash_racket')
+_finish('clay','baseball_glove baseball_bat golf_club bowling_pin bowling_ball basketball_hoop football_helmet fencing_mask cricket_bat hockey_stick lacrosse_stick rugby_ball')
+_finish('lagoon','archery_bow fishing_rod binoculars lifebuoy diving_fins scuba_tank parachute tent sports_discus shot_put javelin vaulting_pole')
+_finish('ochre','dump_truck tractor excavator bulldozer forklift road_roller concrete_mixer_truck tower_crane snowplow tow_truck')
+
+_finish('coral','fire_engine ambulance steam_locomotive tram motorcycle snowmobile rickshaw tricycle')
+_finish('cobalt','bicycle unicycle kick_scooter car bus pickup_truck cable_car tandem_bicycle recumbent_bicycle snowcat garbage_truck tanker_truck')
+_finish('porcelain','sailboat canoe submarine tugboat airplane helicopter glider rocket space_shuttle satellite space_station airship anchor ship_wheel propeller dog_sled')
+_finish('brass','wind_turbine water_wheel windmill lighthouse water_tower pagoda torii triumphal_arch')
+_finish('steel','suspension_bridge drawbridge oil_derrick cooling_tower grain_silo solar_panel radio_telescope truss_bridge cantilever_bridge aqueduct dam lock_gate weir harbor_breakwater')
+_finish('clay','igloo castle pyramid observatory greenhouse gazebo barn watermill quonset_hut stupa minaret bell_tower triumphal_column obelisk geodesic_dome yurt sod_house')
+_finish('cobalt','tesla_coil van_de_graaff orrery gyroscope newtons_cradle prism horseshoe_magnet electromagnet electric_motor transformer oscilloscope multimeter geiger_counter')
+_finish('brass','gears pulley piston crankshaft ball_bearing coil_spring chain bolt wing_nut lever inclined_plane screw_jack hydraulic_jack flywheel universal_joint rack_and_pinion worm_gear cam_follower leaf_spring flange_coupling capacitor vacuum_tube knife_switch electroscope')
+_finish('lagoon','telescope microscope balance_scale erlenmeyer_flask round_bottom_flask beaker graduated_cylinder test_tube_rack retort_stand bunsen_burner funnel pipette centrifuge petri_dish desiccator distillation_apparatus')
+_finish('violet','anemometer rain_gauge barometer sextant surveying_theodolite volumetric_flask separatory_funnel burette wash_bottle buchner_funnel kipp_apparatus reagent_bottle laboratory_spatula crucible_tongs crucible muffle_furnace spectrophotometer refractometer thermometer')
+_finish('lagoon','stethoscope crutches walker prosthetic_leg first_aid_box wheelchair otoscope ophthalmoscope reflex_hammer tongue_depressor laryngoscope')
+_finish('steel','syringe surgical_forceps hemostat scalpel surgical_retractor dental_mirror dental_probe surgical_tray kidney_dish')
+_finish('coral','dental_chair sphygmomanometer pulse_oximeter ecg_machine defibrillator nebulizer oxygen_mask iv_stand infusion_pump ambulance_stretcher hospital_bed cervical_collar hearing_aid')
+_finish('coral','fire_extinguisher street_lamp traffic_light mailbox postbox fire_hydrant pedestrian_signal emergency_call_pillar telephone_booth')
+_finish('ochre','vending_machine atm ticket_gate turnstile parking_meter bollard road_sign speed_bump traffic_cone road_barrier guardrail street_name_sign bus_shelter parking_boom_gate speed_camera')
+_finish('lagoon','manhole_cover drain_grate public_drinking_fountain bicycle_rack cctv_camera sand_bin tree_grate utility_pole sewer_vent')
+COLORS={key:_FINISHES[finish][0] for key,(finish,mode) in _DESIGNS.items()}
+
+# Detailed parts are keyed individually, in the original coordinate systems.
+# B/E: position + size; R: endpoints + radius; O: rim; G: a physical row of parts.
+_DETAILS=r'''
+hammer|O 0 -17 0 2.4 0.6 d xz;B -9 12 0 2 9 9 m
+claw_hammer|B -10 12 0 3 9 9 m;O 0 -18 0 2.6 0.7 d xz
+mallet|O 0 -19 0 2.5 0.6 d xz;B -11 12 0 2 12 12 t;B 11 12 0 2 12 12 t
+screwdriver|G -3 -15 3 4 1 2 0 0.5 11 0.8 w;B 0 17 1 3 3 0.4 m
+adjustable_wrench|G -1 8 3 4 1 1 0 0.5 4 0.8 g;E 0 -18 2 1.5 2 0.5 d
+pipe_wrench|G -3 13 3 6 1 1.5 0 0.4 5 1 m;B 0 -14 2 3 12 1 d
+pliers|O 0 2 2 2 0.6 g xy;G -5 -17 2 5 1 2 0 0.6 6 1 w
+locking_pliers|R -4 -11 2 5 -5 2 0.7 g;C 7 -20 0 2.5 3 g
+scissors|O 0 1 2 2 0.7 g xy;R -7 -13 1 -9 -10 1 0.5 w
+handsaw|G -21 -9 1 15 1 2.5 0 1 2 0.6 m;E 17 2 2 2 2 0.5 g
+hacksaw|G -18 -7 1 18 1 2 0 0.6 1.5 0.5 m;B 20 -7 3 3 11 1 w
+axe|R -2 9 3 12 4 3 0.5 g;O 0 -19 0 2.6 0.6 d xz
+pickaxe|R -18 7 1 -10 13 1 0.5 w;O 0 -19 0 2.6 0.6 d xz
+shovel|R 0 -6 2 0 -19 2 0.6 g;R -6 -5 2 -5 -13 2 0.5 g;R 6 -5 2 5 -13 2 0.5 g
+garden_fork|R -8 -9 1 8 -9 1 0.5 g;O 0 17 0 2 0.6 d xz
+rake|G -16 -15 3 9 1 4 0 1.5 1 2 d;O 0 18 0 2 0.6 d xz
+hoe|B 0 -12 11 17 1 2 m;O 0 18 0 2 0.6 d xz
+crowbar|R -10 -23 0 -13 -23 0 0.5 g;R 4 25 0 7 25 0 0.6 g
+spirit_level|B -21 0 0 3 9 7 d;B 21 0 0 3 9 7 d;O 0 0 4 2 0.4 g xy
+tape_measure|G 7 -8 3 9 1 2 0 0.5 1.5 0.4 d;B 0 0 -6 11 15 2 m
+vernier_caliper|G -19 2 2 21 1 2 0 0.3 1.5 0.3 d;E 3 3 3 1.5 1.5 0.7 g
+micrometer|G 12 11 4 6 1 1 0 0.3 4 0.5 d;B -17 0 2 3 11 1 w
+hand_drill|O 4 0 1 6 0.5 g xy;E 0 23 0 7 2 5 d
+power_drill|G -8 10 5 5 1 2 0 0.8 4 0.6 d;B 7 -20 6 7 2 0.6 w;E -10 8 4 2 2 1 g
+soldering_iron|O 0 3 0 3 0.5 g xz;G 0 -13 4 1 4 0 3 3 0.5 0.8 w
+bench_vise|B -11 13 0 6 2 18 g;B 8 13 0 6 2 18 g;E 22 -10 0 2 2 2 d;E 22 8 0 2 2 2 d
+c_clamp|O 9 9 0 4 0.6 g xz;E 3 -24 0 2 2 2 d;E 16 -24 0 2 2 2 d
+paint_roller|O -12 15 0 4 0.5 w yz;O 12 15 0 4 0.5 w yz;B 0 -15 3 3 9 0.8 w
+paintbrush|G -5 10 3 11 1 1 0 0.2 15 0.5 w;O 0 -16 2 1.5 0.4 g xy
+putty_knife|R -9 18 1 9 18 1 0.6 g;E 0 -15 3 1 1 0.6 g
+trowel|R -15 -3 1 0 18 1 0.5 g;R 0 18 1 15 -3 1 0.5 g;G -5 2 14 6 1 2 0 0.7 3 0.6 w
+staple_gun|G -11 11 5 7 1 3 0 1 1 0.5 w;B -13 -9 5 5 3 1 g
+caulking_gun|G -12 12 4 9 1 3 0 0.7 1 1 w;O 0 7 0 5 0.5 g yz
+wheelbarrow|O -18 -12 2 3 0.7 g xy;B 22 4 -8 9 3 3 d;B 22 4 8 9 3 3 d
+ladder|G -10 -21 2 2 1 20 0 3 3 0.7 d;B 0 25 0 23 3 3 w
+stepladder|B -10 -24 0 5 3 7 d;B 10 -24 0 5 3 7 d;B 0 26 0 13 1 6 w
+ball_peen_hammer|O 0 -18 0 2.4 0.6 d xz;B -10 12 0 2 9 9 m
+adze|B 0 12 15 17 1 2 m;O 0 -19 0 2 0.6 d xz
+wood_plane|B 0 -12 3 37 1 3 g;E 0 6 5 2 2 1 g
+spokeshave|E -5 6 0 3 1 3 g;E 5 6 0 3 1 3 g;B 0 -4 4 11 1 2 m
+wood_chisel|B 0 26 0 10 2 1 m;O 0 -7 0 3 0.6 g xz
+gimlet|O 0 13 0 2 0.6 g xz;O 0 -13 0 1.6 0.4 g xz
+coping_saw|G -14 -12 1 16 1 2 0 0.5 1 0.4 g;B -15 -23 3 3 11 0.6 w
+brace_drill|O 0 22 0 3 0.6 g xz;B 12 6 3 2 9 0.6 w
+bolt_cutter|E 0 7 3 3 3 1 g;B -12 -23 2 3 9 1 w;B 12 -23 2 3 9 1 w
+rivet_gun|O 0 20 0 2 0.5 g xz;E 0 3 5 2 2 0.5 g
+wire_stripper|G -2 18 2 4 1 1.3 0 0.5 1.5 0.5 g;E 0 4 2 2 2 0.7 g
+ratchet_socket_wrench|E 0 16 3 3 3 0.7 g;B 0 -18 3 3 9 0.7 w
+hex_key|O -11 -18 0 2.1 0.4 g xz;B -11 -25 0 4 2 4 d
+pipe_cutter|E 8 12 2 2 2 0.5 g;G 5 -23 4 5 1 1.5 0 0.6 2 0.5 w
+tile_cutter|B 0 -15 11 31 1 0.6 w;B -9 23 2 3 7 1 d;E 0 -10 3 2 2 0.6 g
+'''
+
+_KITCHEN_DETAILS=r"""
+frying_pan|O 0 2.5 0 14 0.5 g xz;B 25 2 3 15 1 1 w
+saucepan|O 0 6.5 0 14 0.5 g xz;E 16 4 0 1.2 1.2 2 m;B 25 4 3 15 1 1 w
+stockpot|O 0 11.8 0 14 0.5 g xz;O 0 -8 0 11 0.4 d xz;B 0 16 0 7 2 4 d
+wok|O 0 4.5 0 14 0.6 g xz;R -19 5 0 -19 5 4 1.5 w;R 19 5 0 19 5 4 1.5 w
+kettle|O 0 5 0 8 0.5 g xz;B 0 20 0 13 3 4 w;O 22 10 0 2.5 0.4 g xz
+teapot|O 0 6 0 8 0.5 g xz;O 0 -13 0 8 0.5 g xz;E 0 10 0 3 1 3 g
+coffee_pot|O 0 -5 0 8 0.5 d xz;O 0 0 0 11 0.5 g xz;E 0 21 0 2 1 2 g
+french_press|O 0 -11 0 9 0.6 g xz;O 0 10 0 9 0.6 g xz;R -5 0 8 -5 -12 8 0.5 m
+coffee_grinder|B 0 -12 11 13 1 0.5 g;O 0 3 0 10 0.4 g xz;B 0 -18 10 17 1 0.5 d
+rolling_pin|O 0 -14 0 5 0.5 g xz;O 0 14 0 5 0.5 g xz
+whisk|O 0 -8 0 3 0.5 g xz;B 0 -17 3 2 9 0.6 w
+ladle|O 0 23 0 2.1 0.4 g xy;R -5 -12 3 5 -12 3 0.5 g
+slotted_spatula|B 0 20 0 14 1 2 m;E 0 -15 2 1 1 0.5 g
+colander|O 0 5 0 16 0.7 g xz;O 0 -10 0 7 0.6 g xz
+strainer|O 0 5 0 16 0.6 g xz;B 25 5 3 13 1 0.5 w
+grater|G -5 -12 6 3 5 5 5 2 1 1 g;B 0 21 0 9 2 3 w
+corkscrew|O 0 8 0 2 0.4 g xz;B 0 18 3 17 1 0.6 w
+can_opener|E 0 5 2 2 2 0.8 g;E 12 9 0 3 1 2 g
+nutcracker_tool|G -3 12 2 4 1 2 0 1 2 1 g;B 8 -16 1 3 7 1 w
+mortar_pestle|O 0 9 0 13 0.6 g xz;O 0 -16 0 9 0.5 g xz;E 14 23 0 3.5 2 3.5 g
+meat_grinder|O -12 -1 0 6 0.6 g yz;G -12 -4 -4 1 4 0 2.5 0.6 0.8 0.8 d;B 18 -15 3 5 1 1 w
+citrus_press|O 0 6 0 11 0.6 g xz;E -10 25 2 2 2 1 g;B 15 25 2 9 2 1 w
+food_scale|O 0 4 0 15 0.6 g xz;O 0 -13 13 5.8 0.4 g xy;R 0 -13 14 3 -10 14 0.4 d
+pressure_cooker|O 0 10 0 15 0.6 d xz;E -7 16 0 1.5 1.5 1.5 r;B 0 15 1 17 2 3 g
+rotary_eggbeater|O 0 5 1 5 0.4 g xy;B 0 23 3 3 6 0.6 w
+pizza_cutter|O 0 10 0 10.6 0.5 g xy;E 0 10 3 2 2 0.8 g
+butter_churn|O 0 13 0 10 0.6 g xz;R -7 -20 8 -7 10 8 0.3 d;R 7 -20 8 7 10 8 0.3 d
+cheese_press|O 0 2 0 11 0.5 g xz;G -10 -7 10 6 1 4 0 0.5 12 0.5 d
+bundt_pan|O 0 8 0 20 0.6 g xz;O 0 12 0 3.5 0.5 g xz
+muffin_pan|O -10 4 -5 4.5 0.4 g xz;O 0 4 -5 4.5 0.4 g xz;O 10 4 -5 4.5 0.4 g xz
+ice_cube_tray|B 0 -3 -17 41 2 2 w;B 0 -3 17 41 2 2 w;B -22 -3 0 2 2 29 w;B 22 -3 0 2 2 29 w
+egg_cup|O 0 12 0 10.5 0.5 g xz;O 0 -18 0 9 0.5 g xz
+chopsticks|O -6 21 0 1.2 0.3 g xz;O 6 21 0 1.2 0.3 g xz;O -6 17 0 1.2 0.3 g xz;O 6 17 0 1.2 0.3 g xz
+spoon|R -4 15 1 -2 19 1 0.3 g;O 0 -24 0 1.6 0.3 g xz
+fork|R -5 12 1 5 12 1 0.4 g;O 0 -24 0 1.6 0.3 g xz
+butter_dish|B 0 -5 -11 31 1 1 g;B 0 -5 11 31 1 1 g;E 0 8 0 5 1 3 g
+toast_rack|B 0 -12 -8 33 1 1 g;B 0 -12 8 33 1 1 g;E -14 -15 0 2 2 2 d;E 14 -15 0 2 2 2 d
+napkin_holder|B 0 -13 -7 25 1 1 g;B 0 -13 7 25 1 1 g;E -10 -16 0 2 2 2 d;E 10 -16 0 2 2 2 d
+dish_rack|B 0 -10 -13 36 1 1 g;B 0 -10 13 36 1 1 g;G -15 -8 0 7 1 5 0 0.5 1 21 m
+cleaver|R -10 0 1 10 0 1 0.6 g;G 0 -22 3 1 3 0 5 2 0.5 0.6 w
+peeler|O 0 -20 3 1.3 0.4 g xy;R -7 10 1 7 10 1 0.4 g
+garlic_press|G -4 14 5 3 3 4 3 1 0.5 1 d;E 0 7 6 2 2 0.8 g
+potato_masher|O 0 -15 0 10.6 0.4 g xz;B 0 19 3 3 10 0.6 w
+kitchen_tongs|G -8 -20 2 1 4 0 2 5 0.5 0.7 g;G 8 -20 2 1 4 0 2 5 0.5 0.7 g
+skimmer|O 0 13 0 9.5 0.4 g xy;O 0 -24 0 1.5 0.3 g xz
+fish_slice|G -6 17 1.2 5 1 3 0 1 7 0.4 d;E 0 -16 3 1 1 0.5 g
+pasta_server|O 0 13 0 7.5 0.4 g xy;B 0 -21 1 2 9 0.6 w
+pastry_wheel|O 0 17 0 7.5 0.5 g xy;E 0 17 2 1.7 1.7 0.7 g
+salad_spinner|O 0 10 0 19 0.6 g xz;O 0 -14 0 12 0.5 d xz;E 13 20 0 3.4 1.2 3.4 g
+mandoline_slicer|G -8 2 -12 9 1 2 0 0.3 0.5 17 g;B 0 6 13 9 1 7 g
+bamboo_steamer|O 0 -9 0 18 0.5 g xz;O 0 4 0 18 0.5 g xz;G -13 10 0 10 1 3 0 0.5 0.7 23 d
+tagine|O 0 -11 0 19 0.5 g xz;O 0 22 0 4 0.5 g xz;E 0 24 0 4.5 1.5 4.5 g
+samovar|O 0 21 0 9 0.6 g xz;O 0 -22 0 9 0.6 g xz;E 20 -2 0 2 1 2 d
+sugar_tongs|R -10 -20 1 -6 -20 1 0.4 g;R 6 -20 1 10 -20 1 0.4 g
+safety_pin|B 0 23 0 8 1 4 g;O 0 -20 0 3 0.45 g xy
+prism|R -18 -15 -13 18 -15 -13 0.3 v;R 18 -15 -13 0 19 -13 0.3 v;R 0 19 -13 -18 -15 -13 0.3 v;R -18 -15 13 18 -15 13 0.3 v;R 18 -15 13 0 19 13 0.3 v;R 0 19 13 -18 -15 13 0.3 v
+desiccator|O 0 3 0 20 0.6 g xz;O 0 -20 0 16 0.4 g xz
+folding_screen|C -10 -12 0 1 5 g;C -10 12 0 1 5 g;C 10 -12 0 1 5 g;C 10 12 0 1 5 g
+bell_tower|R 0 12 0 0 -4 0 0.5 g;E 0 -5 0 2 2 2 g;B 0 15 0 23 2 3 t
+"""
+
+_DETAIL_MAP={key:recipe for key,recipe in (row.split('|',1) for row in _DETAILS.strip().splitlines())}
+_DETAIL_MAP.update({key:recipe for key,recipe in (row.split('|',1) for row in _KITCHEN_DETAILS.strip().splitlines())})
+
+_APPLIANCE_DETAILS=r"""
+toaster|B 15 -1 0 3 2 5 g;G -8 -1 9 5 1 4 0 1 5 0.5 d;R 0 -8 -7 7 -15 -14 0.6 d
+blender|B 0 -16 10 10 3 1 w;O 0 -10 0 7 0.6 g xz;G -4 2 10 1 4 0 4 3 0.4 0.5 w
+stand_mixer|O -13 10 0 4 0.5 g yz;R 10 -3 0 5 -10 0 0.6 m;R 10 -3 0 15 -10 0 0.6 m;O 5 -4 0 13 0.5 g xz
+microwave|G 17 -8 -5 1 5 0 3 0.5 0.5 13 d;B 15 -8 13 3 2 1 g;E 15 8 13 2 2 0.6 w
+refrigerator|B 0 -24 12 23 2 2 d;B -11 -9 12 2 17 1 g;B -11 16 12 2 7 1 g;E 8 -2 14 1 1 0.5 w
+washing_machine|O 0 -4 16 10 0.6 g xy;B -9 13 15 11 1 1 g;B 0 -18 13 25 1 1 d;E 10 -13 14 2 2 0.5 w
+vacuum_cleaner|O -9 -12 9 3 0.6 g xy;B 0 -4 0 9 2 7 d;O 18 17 0 2.5 0.5 w xz;O 18 13 0 2.5 0.5 w xz
+sewing_machine|B -14 -14 0 11 1 11 g;E 17 5 1 2 2 1 g;R -13 18 0 9 21 0 0.3 w;G 5 -9 7 5 1 2 0 0.6 4 0.5 d
+electric_iron|B 0 -13 0 34 1 15 g;G -9 -11 7 7 1 3 0 1 0.5 1 d;E 3 9 2 3 1 3 g
+hair_dryer|O -14 8 0 5.5 0.5 g yz;G 10 8 6 1 5 0 2 7 0.5 0.5 d;B 7 -6 4 3 7 1 w
+telephone|O 0 -1 7 5 0.5 g xz;G -10 11 4 6 1 4 0 1 1 1 w;B 0 -13 12 15 1 1 g
+camera|O 0 0 15 7.5 0.5 g xy;G -14 0 9 1 6 0 3 2 0.7 1 w;E 12 13 0 3 1 2 g
+computer_mouse|B 0 4 -9 11 1 2 g;R -8 1 -9 -8 1 8 0.4 d;R 8 1 -9 8 1 8 0.4 d
+keyboard|B 0 3 9 41 1 1 g;B -21 0 0 1 5 15 w;B 21 0 0 1 5 15 w
+monitor|B 0 -7 4 35 1 1 g;B 0 -22 0 15 1 11 w;E 17 -5 4 0.7 0.7 0.4 r
+printer|G -13 -6 14 8 1 3.5 0 1 1 0.5 g;E 13 5 14 1 1 0.5 r;B -7 7 14 11 1 1 w

```
