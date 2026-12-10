"""Material-aware redesigns for the 573 original everyday-object sculptures.

No hashes, date seeds or pseudo-random palettes. Authored finish families follow
real materials and functions; dimensional contact surfaces, rims, panel seams,
wheel sidewalls and object-specific components are rebuilt in the geometry hook.
"""
from __future__ import annotations
import math
import numpy as np
from decade_objects_b02_46 import _Builder
VERSION='46.visual.2'

def _linear(h):
    rgb=np.array([int(h[i:i+2],16)/255 for i in (1,3,5)],dtype=float)
    return tuple(np.where(rgb<=.04045,rgb/12.92,((rgb+.055)/1.055)**2.4))

# Main enamel / secondary finish / warm hardware / elastomer or shadow.
_FINISHES={
'lagoon':('#37AFA1','#F2E8CC','#CE9452','#193B48'),
'coral':('#DF6956','#F4DDB6','#477C8E','#382C3D'),
'cobalt':('#365FC2','#D0E8DF','#D9A44D','#202E44'),
'ochre':('#D9AA40','#EEE4CB','#688783','#383E48'),
'berry':('#923F58','#E9D3BB','#D2A76F','#2D3548'),
'violet':('#8C79C1','#E5EAB5','#CEA78F','#30374D'),
'olive':('#748A49','#E5D5A9','#BC745A','#303D36'),
'clay':('#BE7556','#D2E2DF','#587A83','#3E3036'),
'porcelain':('#E9E4D4','#58A6AC','#C5A164','#27394D'),
'steel':('#6D879F','#E5DAC4','#C67A45','#283342'),
'brass':('#C49B57','#EBD8BD','#466A78','#303443'),
'carbon':('#374451','#B5D6CE','#D29B54','#1D2630'),
}
# group, default finish, manufacturing treatment. Membership is embedded below.
_GROUPS={}
_DESIGNS={}

def _register(group,keys,finish,mode):
    _GROUPS[group]=keys.split()
    for key in keys.split():
        if key in _DESIGNS:raise ValueError('visual key appears twice: '+key)
        _DESIGNS[key]=(finish,mode)

def _finish(name,keys):
    for key in keys.split():
        if key not in _DESIGNS:raise KeyError(key)
        _DESIGNS[key]=(name,_DESIGNS[key][1])

# Static, semantically curated assignments; every member has an existing unique
# authored base structure. No generic object body is substituted here.
_register('workshop', 'hammer claw_hammer mallet screwdriver adjustable_wrench pipe_wrench pliers locking_pliers scissors handsaw hacksaw axe pickaxe shovel garden_fork rake hoe crowbar spirit_level tape_measure vernier_caliper micrometer hand_drill power_drill soldering_iron bench_vise c_clamp paint_roller paintbrush putty_knife trowel staple_gun caulking_gun wheelbarrow ladder stepladder ball_peen_hammer adze wood_plane spokeshave wood_chisel gimlet coping_saw brace_drill bolt_cutter rivet_gun wire_stripper ratchet_socket_wrench hex_key pipe_cutter tile_cutter', 'cobalt', 'grip')
_register('kitchen', 'frying_pan saucepan stockpot wok kettle teapot coffee_pot french_press coffee_grinder rolling_pin whisk ladle slotted_spatula colander strainer grater corkscrew can_opener nutcracker_tool mortar_pestle meat_grinder citrus_press food_scale pressure_cooker rotary_eggbeater pizza_cutter butter_churn cheese_press bundt_pan muffin_pan ice_cube_tray egg_cup chopsticks spoon fork butter_dish toast_rack napkin_holder dish_rack cleaver peeler garlic_press potato_masher kitchen_tongs skimmer fish_slice pasta_server pastry_wheel salad_spinner mandoline_slicer bamboo_steamer tagine samovar sugar_tongs', 'brass', 'kitchen')
_register('appliances', 'toaster blender stand_mixer microwave refrigerator washing_machine vacuum_cleaner electric_iron sewing_machine desk_fan hair_dryer telephone camera computer_mouse keyboard monitor printer projector radio television game_controller flashlight table_lamp radiator boiler air_conditioner ceiling_fan dishwasher rice_cooker waffle_iron sandwich_press electric_kettle induction_hob electric_hotplate electric_blanket_controller dehumidifier humidifier air_purifier food_dehydrator', 'lagoon', 'panel')
_register('office', 'abacus typewriter paperclip stapler hole_punch adhesive_tape_dispenser pencil_sharpener fountain_pen compass_drawing rubber_stamp ink_bottle book globe hourglass cash_register banknote_counter safe quill_pen dip_pen chalk chalkboard_eraser inkstone calligraphy_brush slide_rule calculator clipboard ring_binder letter_opener sealing_wax_stamp paper_guillotine book_press desk_organizer business_card_holder document_scanner', 'berry', 'document')
_register('furniture', 'park_bench rocking_chair office_chair stool coat_stand coat_hanger crib bunk_bed hammock bed sofa table desk wardrobe bookshelf filing_cabinet dresser lectern easel drafting_table mannequin dress_form chaise_longue ottoman folding_screen shoe_cabinet wine_rack display_case folding_cot vanity_table baby_high_chair music_stand step_stool umbrella_stand', 'clay', 'furniture')
_register('housecare', 'watering_can spray_bottle bucket toilet urinal bathtub washbasin shower_head faucet trash_can dustpan broom mop carpet_beater washboard plunger toilet_brush toilet_paper_holder towel_rack soap_dispenser toothbrush razor comb hairbrush hand_mirror ironing_board clothespin door_knob door_hinge squeegee feather_duster lint_roller laundry_basket clothes_drying_rack bathtub_stop sink_trap shower_caddy soap_dish nail_clippers', 'porcelain', 'housecare')
_register('accessories', 'suitcase backpack umbrella spectacles padlock key zipper safety_pin shoehorn boot_jack shoe_last shopping_cart baby_stroller buttonhook tatting_shuttle belt_buckle suspender_clip cufflink brooch tie_clip pocket_watch wristwatch pocket_compass wallet coin_purse eyeglass_case thimble seam_ripper needle_threader spool pincushion embroidery_hoop', 'berry', 'accessory')
_register('games', 'chess_knight chess_rook chess_bishop chess_queen chess_king chess_pawn domino die spinning_top yo_yo rubiks_cube go_board backgammon_board mancala_board mahjong_tile playing_card dice_cup dice_tower jigsaw_piece tangram soma_cube pentomino chinese_checkers_board connect_four tower_blocks cup_and_ball diabolo jacobs_ladder marble_run pinball_machine foosball_table air_hockey_table billiard_table', 'ochre', 'game')
_register('sports', 'skateboard roller_skate ice_skate snowshoe ski sled tennis_racket badminton_racket baseball_glove baseball_bat golf_club bowling_pin bowling_ball basketball_hoop football_helmet fencing_mask archery_bow fishing_rod binoculars lifebuoy diving_fins scuba_tank parachute tent table_tennis_paddle squash_racket cricket_bat hockey_stick lacrosse_stick rugby_ball sports_discus shot_put javelin vaulting_pole', 'cobalt', 'sport')
_register('vehicles', 'bicycle unicycle kick_scooter motorcycle car bus pickup_truck dump_truck fire_engine ambulance tractor excavator bulldozer forklift road_roller concrete_mixer_truck steam_locomotive tram cable_car sailboat canoe submarine tugboat airplane helicopter glider rocket space_shuttle satellite space_station anchor ship_wheel propeller tricycle tandem_bicycle recumbent_bicycle snowmobile snowplow garbage_truck tanker_truck tow_truck snowcat rickshaw dog_sled airship', 'steel', 'vehicle')
_register('architecture', 'tower_crane wind_turbine water_wheel windmill lighthouse water_tower pagoda torii triumphal_arch suspension_bridge drawbridge igloo castle pyramid observatory radio_telescope oil_derrick cooling_tower grain_silo solar_panel greenhouse gazebo barn watermill quonset_hut truss_bridge cantilever_bridge aqueduct dam lock_gate weir harbor_breakwater stupa minaret bell_tower triumphal_column obelisk geodesic_dome yurt sod_house', 'porcelain', 'architecture')
_register('physics', 'tesla_coil van_de_graaff orrery gyroscope newtons_cradle prism horseshoe_magnet electromagnet electric_motor transformer oscilloscope multimeter geiger_counter gears pulley piston crankshaft ball_bearing coil_spring chain bolt wing_nut lever inclined_plane screw_jack hydraulic_jack flywheel universal_joint rack_and_pinion worm_gear cam_follower leaf_spring flange_coupling capacitor vacuum_tube knife_switch electroscope', 'brass', 'mechanism')
_register('laboratory', 'telescope microscope balance_scale erlenmeyer_flask round_bottom_flask beaker graduated_cylinder test_tube_rack retort_stand bunsen_burner funnel pipette centrifuge petri_dish desiccator distillation_apparatus anemometer rain_gauge barometer sextant surveying_theodolite volumetric_flask separatory_funnel burette wash_bottle buchner_funnel kipp_apparatus reagent_bottle laboratory_spatula crucible_tongs crucible muffle_furnace spectrophotometer refractometer thermometer', 'lagoon', 'laboratory')
_register('healthcare', 'syringe stethoscope crutches walker prosthetic_leg first_aid_box wheelchair otoscope ophthalmoscope reflex_hammer tongue_depressor laryngoscope surgical_forceps hemostat scalpel surgical_retractor dental_mirror dental_probe dental_chair sphygmomanometer pulse_oximeter ecg_machine defibrillator nebulizer oxygen_mask iv_stand infusion_pump surgical_tray kidney_dish ambulance_stretcher hospital_bed cervical_collar hearing_aid', 'porcelain', 'medical')
_register('street', 'fire_extinguisher street_lamp traffic_light mailbox postbox fire_hydrant vending_machine atm ticket_gate turnstile parking_meter bollard road_sign speed_bump manhole_cover drain_grate traffic_cone road_barrier guardrail pedestrian_signal street_name_sign bus_shelter telephone_booth public_drinking_fountain bicycle_rack parking_boom_gate speed_camera cctv_camera emergency_call_pillar sand_bin tree_grate utility_pole sewer_vent', 'cobalt', 'street')
_finish('coral','claw_hammer power_drill staple_gun caulking_gun bolt_cutter rivet_gun wire_stripper paint_roller putty_knife trowel dustpan broom mop trash_can')

_finish('ochre','hammer mallet spirit_level tape_measure shovel garden_fork rake hoe axe pickaxe wheelbarrow ladder stepladder tile_cutter pipe_cutter hand_drill brace_drill gimlet wood_chisel wood_plane spokeshave')
_finish('carbon','adjustable_wrench pipe_wrench pliers locking_pliers vernier_caliper micrometer bench_vise c_clamp ratchet_socket_wrench hex_key crowbar soldering_iron')
_finish('olive','handsaw hacksaw coping_saw ball_peen_hammer adze paintbrush screwdriver scissors')
_finish('brass','frying_pan saucepan stockpot wok kettle coffee_pot french_press coffee_grinder butter_churn cheese_press samovar bamboo_steamer')
_finish('lagoon','teapot egg_cup butter_dish toast_rack napkin_holder dish_rack salad_spinner mortar_pestle colander strainer')
_finish('berry','rolling_pin whisk ladle slotted_spatula grater corkscrew can_opener nutcracker_tool meat_grinder rotary_eggbeater pizza_cutter cleaver peeler')
_finish('ochre','citrus_press food_scale pressure_cooker bundt_pan muffin_pan ice_cube_tray chopsticks spoon fork garlic_press potato_masher kitchen_tongs skimmer fish_slice pasta_server pastry_wheel mandoline_slicer tagine sugar_tongs')
_finish('coral','toaster stand_mixer sewing_machine electric_iron hair_dryer telephone electric_kettle')
_finish('cobalt','blender microwave refrigerator washing_machine dishwasher rice_cooker')
_finish('ochre','vacuum_cleaner desk_fan ceiling_fan table_lamp electric_hotplate electric_blanket_controller food_dehydrator')
_finish('carbon','camera monitor printer projector radio television game_controller computer_mouse keyboard induction_hob')
_finish('violet','flashlight radiator boiler air_conditioner waffle_iron sandwich_press dehumidifier humidifier air_purifier')
_finish('cobalt','abacus typewriter slide_rule calculator cash_register banknote_counter document_scanner')
_finish('lagoon','paperclip stapler hole_punch adhesive_tape_dispenser pencil_sharpener clipboard ring_binder desk_organizer business_card_holder')
_finish('brass','fountain_pen compass_drawing rubber_stamp ink_bottle quill_pen dip_pen inkstone calligraphy_brush letter_opener sealing_wax_stamp')
_finish('clay','book globe hourglass chalk chalkboard_eraser paper_guillotine book_press safe')
_finish('lagoon','park_bench stool table bookshelf')

_finish('berry','rocking_chair wardrobe dresser chaise_longue ottoman vanity_table')
_finish('cobalt','office_chair desk filing_cabinet drafting_table folding_screen music_stand')
_finish('ochre','coat_stand coat_hanger crib bunk_bed baby_high_chair step_stool umbrella_stand')
_finish('olive','hammock bed sofa lectern easel mannequin dress_form shoe_cabinet wine_rack display_case folding_cot')
_finish('lagoon','watering_can spray_bottle bucket toilet urinal bathtub washbasin shower_head faucet sink_trap shower_caddy soap_dish bathtub_stop')
_finish('violet','toilet_brush toilet_paper_holder towel_rack soap_dispenser toothbrush razor comb hairbrush hand_mirror nail_clippers')
_finish('coral','carpet_beater washboard plunger ironing_board clothespin squeegee feather_duster lint_roller laundry_basket clothes_drying_rack')
_finish('brass','door_knob door_hinge padlock key spectacles belt_buckle suspender_clip cufflink brooch tie_clip pocket_watch wristwatch pocket_compass thimble needle_threader')
_finish('coral','suitcase backpack umbrella shopping_cart baby_stroller wallet coin_purse eyeglass_case')
_finish('lagoon','zipper safety_pin shoehorn boot_jack shoe_last seam_ripper spool pincushion embroidery_hoop buttonhook tatting_shuttle')
_finish('porcelain','chess_knight chess_rook chess_bishop chess_queen chess_king chess_pawn domino die playing_card mahjong_tile')
_finish('coral','spinning_top yo_yo rubiks_cube jigsaw_piece pentomino cup_and_ball diabolo')
_finish('clay','go_board backgammon_board mancala_board dice_cup dice_tower tangram soma_cube chinese_checkers_board connect_four tower_blocks jacobs_ladder marble_run')
_finish('cobalt','pinball_machine foosball_table air_hockey_table billiard_table')
_finish('berry','skateboard roller_skate ice_skate snowshoe ski sled tennis_racket badminton_racket table_tennis_paddle squash_racket')
_finish('clay','baseball_glove baseball_bat golf_club bowling_pin bowling_ball basketball_hoop football_helmet fencing_mask cricket_bat hockey_stick lacrosse_stick rugby_ball')
_finish('lagoon','archery_bow fishing_rod binoculars lifebuoy diving_fins scuba_tank parachute tent sports_discus shot_put javelin vaulting_pole')
_finish('ochre','dump_truck tractor excavator bulldozer forklift road_roller concrete_mixer_truck tower_crane snowplow tow_truck')

_finish('coral','fire_engine ambulance steam_locomotive tram motorcycle snowmobile rickshaw tricycle')
_finish('cobalt','bicycle unicycle kick_scooter car bus pickup_truck cable_car tandem_bicycle recumbent_bicycle snowcat garbage_truck tanker_truck')
_finish('porcelain','sailboat canoe submarine tugboat airplane helicopter glider rocket space_shuttle satellite space_station airship anchor ship_wheel propeller dog_sled')
_finish('brass','wind_turbine water_wheel windmill lighthouse water_tower pagoda torii triumphal_arch')
_finish('steel','suspension_bridge drawbridge oil_derrick cooling_tower grain_silo solar_panel radio_telescope truss_bridge cantilever_bridge aqueduct dam lock_gate weir harbor_breakwater')
_finish('clay','igloo castle pyramid observatory greenhouse gazebo barn watermill quonset_hut stupa minaret bell_tower triumphal_column obelisk geodesic_dome yurt sod_house')
_finish('cobalt','tesla_coil van_de_graaff orrery gyroscope newtons_cradle prism horseshoe_magnet electromagnet electric_motor transformer oscilloscope multimeter geiger_counter')
_finish('brass','gears pulley piston crankshaft ball_bearing coil_spring chain bolt wing_nut lever inclined_plane screw_jack hydraulic_jack flywheel universal_joint rack_and_pinion worm_gear cam_follower leaf_spring flange_coupling capacitor vacuum_tube knife_switch electroscope')
_finish('lagoon','telescope microscope balance_scale erlenmeyer_flask round_bottom_flask beaker graduated_cylinder test_tube_rack retort_stand bunsen_burner funnel pipette centrifuge petri_dish desiccator distillation_apparatus')
_finish('violet','anemometer rain_gauge barometer sextant surveying_theodolite volumetric_flask separatory_funnel burette wash_bottle buchner_funnel kipp_apparatus reagent_bottle laboratory_spatula crucible_tongs crucible muffle_furnace spectrophotometer refractometer thermometer')
_finish('lagoon','stethoscope crutches walker prosthetic_leg first_aid_box wheelchair otoscope ophthalmoscope reflex_hammer tongue_depressor laryngoscope')
_finish('steel','syringe surgical_forceps hemostat scalpel surgical_retractor dental_mirror dental_probe surgical_tray kidney_dish')
_finish('coral','dental_chair sphygmomanometer pulse_oximeter ecg_machine defibrillator nebulizer oxygen_mask iv_stand infusion_pump ambulance_stretcher hospital_bed cervical_collar hearing_aid')
_finish('coral','fire_extinguisher street_lamp traffic_light mailbox postbox fire_hydrant pedestrian_signal emergency_call_pillar telephone_booth')
_finish('ochre','vending_machine atm ticket_gate turnstile parking_meter bollard road_sign speed_bump traffic_cone road_barrier guardrail street_name_sign bus_shelter parking_boom_gate speed_camera')
_finish('lagoon','manhole_cover drain_grate public_drinking_fountain bicycle_rack cctv_camera sand_bin tree_grate utility_pole sewer_vent')
COLORS={key:_FINISHES[finish][0] for key,(finish,mode) in _DESIGNS.items()}

# Detailed parts are keyed individually, in the original coordinate systems.
# B/E: position + size; R: endpoints + radius; O: rim; G: a physical row of parts.
_DETAILS=r'''
hammer|O 0 -17 0 2.4 0.6 d xz;B -9 12 0 2 9 9 m
claw_hammer|B -10 12 0 3 9 9 m;O 0 -18 0 2.6 0.7 d xz
mallet|O 0 -19 0 2.5 0.6 d xz;B -11 12 0 2 12 12 t;B 11 12 0 2 12 12 t
screwdriver|G -3 -15 3 4 1 2 0 0.5 11 0.8 w;B 0 17 1 3 3 0.4 m
adjustable_wrench|G -1 8 3 4 1 1 0 0.5 4 0.8 g;E 0 -18 2 1.5 2 0.5 d
pipe_wrench|G -3 13 3 6 1 1.5 0 0.4 5 1 m;B 0 -14 2 3 12 1 d
pliers|O 0 2 2 2 0.6 g xy;G -5 -17 2 5 1 2 0 0.6 6 1 w
locking_pliers|R -4 -11 2 5 -5 2 0.7 g;C 7 -20 0 2.5 3 g
scissors|O 0 1 2 2 0.7 g xy;R -7 -13 1 -9 -10 1 0.5 w
handsaw|G -21 -9 1 15 1 2.5 0 1 2 0.6 m;E 17 2 2 2 2 0.5 g
hacksaw|G -18 -7 1 18 1 2 0 0.6 1.5 0.5 m;B 20 -7 3 3 11 1 w
axe|R -2 9 3 12 4 3 0.5 g;O 0 -19 0 2.6 0.6 d xz
pickaxe|R -18 7 1 -10 13 1 0.5 w;O 0 -19 0 2.6 0.6 d xz
shovel|R 0 -6 2 0 -19 2 0.6 g;R -6 -5 2 -5 -13 2 0.5 g;R 6 -5 2 5 -13 2 0.5 g
garden_fork|R -8 -9 1 8 -9 1 0.5 g;O 0 17 0 2 0.6 d xz
rake|G -16 -15 3 9 1 4 0 1.5 1 2 d;O 0 18 0 2 0.6 d xz
hoe|B 0 -12 11 17 1 2 m;O 0 18 0 2 0.6 d xz
crowbar|R -10 -23 0 -13 -23 0 0.5 g;R 4 25 0 7 25 0 0.6 g
spirit_level|B -21 0 0 3 9 7 d;B 21 0 0 3 9 7 d;O 0 0 4 2 0.4 g xy
tape_measure|G 7 -8 3 9 1 2 0 0.5 1.5 0.4 d;B 0 0 -6 11 15 2 m
vernier_caliper|G -19 2 2 21 1 2 0 0.3 1.5 0.3 d;E 3 3 3 1.5 1.5 0.7 g
micrometer|G 12 11 4 6 1 1 0 0.3 4 0.5 d;B -17 0 2 3 11 1 w
hand_drill|O 4 0 1 6 0.5 g xy;E 0 23 0 7 2 5 d
power_drill|G -8 10 5 5 1 2 0 0.8 4 0.6 d;B 7 -20 6 7 2 0.6 w;E -10 8 4 2 2 1 g
soldering_iron|O 0 3 0 3 0.5 g xz;G 0 -13 4 1 4 0 3 3 0.5 0.8 w
bench_vise|B -11 13 0 6 2 18 g;B 8 13 0 6 2 18 g;E 22 -10 0 2 2 2 d;E 22 8 0 2 2 2 d
c_clamp|O 9 9 0 4 0.6 g xz;E 3 -24 0 2 2 2 d;E 16 -24 0 2 2 2 d
paint_roller|O -12 15 0 4 0.5 w yz;O 12 15 0 4 0.5 w yz;B 0 -15 3 3 9 0.8 w
paintbrush|G -5 10 3 11 1 1 0 0.2 15 0.5 w;O 0 -16 2 1.5 0.4 g xy
putty_knife|R -9 18 1 9 18 1 0.6 g;E 0 -15 3 1 1 0.6 g
trowel|R -15 -3 1 0 18 1 0.5 g;R 0 18 1 15 -3 1 0.5 g;G -5 2 14 6 1 2 0 0.7 3 0.6 w
staple_gun|G -11 11 5 7 1 3 0 1 1 0.5 w;B -13 -9 5 5 3 1 g
caulking_gun|G -12 12 4 9 1 3 0 0.7 1 1 w;O 0 7 0 5 0.5 g yz
wheelbarrow|O -18 -12 2 3 0.7 g xy;B 22 4 -8 9 3 3 d;B 22 4 8 9 3 3 d
ladder|G -10 -21 2 2 1 20 0 3 3 0.7 d;B 0 25 0 23 3 3 w
stepladder|B -10 -24 0 5 3 7 d;B 10 -24 0 5 3 7 d;B 0 26 0 13 1 6 w
ball_peen_hammer|O 0 -18 0 2.4 0.6 d xz;B -10 12 0 2 9 9 m
adze|B 0 12 15 17 1 2 m;O 0 -19 0 2 0.6 d xz
wood_plane|B 0 -12 3 37 1 3 g;E 0 6 5 2 2 1 g
spokeshave|E -5 6 0 3 1 3 g;E 5 6 0 3 1 3 g;B 0 -4 4 11 1 2 m
wood_chisel|B 0 26 0 10 2 1 m;O 0 -7 0 3 0.6 g xz
gimlet|O 0 13 0 2 0.6 g xz;O 0 -13 0 1.6 0.4 g xz
coping_saw|G -14 -12 1 16 1 2 0 0.5 1 0.4 g;B -15 -23 3 3 11 0.6 w
brace_drill|O 0 22 0 3 0.6 g xz;B 12 6 3 2 9 0.6 w
bolt_cutter|E 0 7 3 3 3 1 g;B -12 -23 2 3 9 1 w;B 12 -23 2 3 9 1 w
rivet_gun|O 0 20 0 2 0.5 g xz;E 0 3 5 2 2 0.5 g
wire_stripper|G -2 18 2 4 1 1.3 0 0.5 1.5 0.5 g;E 0 4 2 2 2 0.7 g
ratchet_socket_wrench|E 0 16 3 3 3 0.7 g;B 0 -18 3 3 9 0.7 w
hex_key|O -11 -18 0 2.1 0.4 g xz;B -11 -25 0 4 2 4 d
pipe_cutter|E 8 12 2 2 2 0.5 g;G 5 -23 4 5 1 1.5 0 0.6 2 0.5 w
tile_cutter|B 0 -15 11 31 1 0.6 w;B -9 23 2 3 7 1 d;E 0 -10 3 2 2 0.6 g
'''

_KITCHEN_DETAILS=r"""
frying_pan|O 0 2.5 0 14 0.5 g xz;B 25 2 3 15 1 1 w
saucepan|O 0 6.5 0 14 0.5 g xz;E 16 4 0 1.2 1.2 2 m;B 25 4 3 15 1 1 w
stockpot|O 0 11.8 0 14 0.5 g xz;O 0 -8 0 11 0.4 d xz;B 0 16 0 7 2 4 d
wok|O 0 4.5 0 14 0.6 g xz;R -19 5 0 -19 5 4 1.5 w;R 19 5 0 19 5 4 1.5 w
kettle|O 0 5 0 8 0.5 g xz;B 0 20 0 13 3 4 w;O 22 10 0 2.5 0.4 g xz
teapot|O 0 6 0 8 0.5 g xz;O 0 -13 0 8 0.5 g xz;E 0 10 0 3 1 3 g
coffee_pot|O 0 -5 0 8 0.5 d xz;O 0 0 0 11 0.5 g xz;E 0 21 0 2 1 2 g
french_press|O 0 -11 0 9 0.6 g xz;O 0 10 0 9 0.6 g xz;R -5 0 8 -5 -12 8 0.5 m
coffee_grinder|B 0 -12 11 13 1 0.5 g;O 0 3 0 10 0.4 g xz;B 0 -18 10 17 1 0.5 d
rolling_pin|O 0 -14 0 5 0.5 g xz;O 0 14 0 5 0.5 g xz
whisk|O 0 -8 0 3 0.5 g xz;B 0 -17 3 2 9 0.6 w
ladle|O 0 23 0 2.1 0.4 g xy;R -5 -12 3 5 -12 3 0.5 g
slotted_spatula|B 0 20 0 14 1 2 m;E 0 -15 2 1 1 0.5 g
colander|O 0 5 0 16 0.7 g xz;O 0 -10 0 7 0.6 g xz
strainer|O 0 5 0 16 0.6 g xz;B 25 5 3 13 1 0.5 w
grater|G -5 -12 6 3 5 5 5 2 1 1 g;B 0 21 0 9 2 3 w
corkscrew|O 0 8 0 2 0.4 g xz;B 0 18 3 17 1 0.6 w
can_opener|E 0 5 2 2 2 0.8 g;E 12 9 0 3 1 2 g
nutcracker_tool|G -3 12 2 4 1 2 0 1 2 1 g;B 8 -16 1 3 7 1 w
mortar_pestle|O 0 9 0 13 0.6 g xz;O 0 -16 0 9 0.5 g xz;E 14 23 0 3.5 2 3.5 g
meat_grinder|O -12 -1 0 6 0.6 g yz;G -12 -4 -4 1 4 0 2.5 0.6 0.8 0.8 d;B 18 -15 3 5 1 1 w
citrus_press|O 0 6 0 11 0.6 g xz;E -10 25 2 2 2 1 g;B 15 25 2 9 2 1 w
food_scale|O 0 4 0 15 0.6 g xz;O 0 -13 13 5.8 0.4 g xy;R 0 -13 14 3 -10 14 0.4 d
pressure_cooker|O 0 10 0 15 0.6 d xz;E -7 16 0 1.5 1.5 1.5 r;B 0 15 1 17 2 3 g
rotary_eggbeater|O 0 5 1 5 0.4 g xy;B 0 23 3 3 6 0.6 w
pizza_cutter|O 0 10 0 10.6 0.5 g xy;E 0 10 3 2 2 0.8 g
butter_churn|O 0 13 0 10 0.6 g xz;R -7 -20 8 -7 10 8 0.3 d;R 7 -20 8 7 10 8 0.3 d
cheese_press|O 0 2 0 11 0.5 g xz;G -10 -7 10 6 1 4 0 0.5 12 0.5 d
bundt_pan|O 0 8 0 20 0.6 g xz;O 0 12 0 3.5 0.5 g xz
muffin_pan|O -10 4 -5 4.5 0.4 g xz;O 0 4 -5 4.5 0.4 g xz;O 10 4 -5 4.5 0.4 g xz
ice_cube_tray|B 0 -3 -17 41 2 2 w;B 0 -3 17 41 2 2 w;B -22 -3 0 2 2 29 w;B 22 -3 0 2 2 29 w
egg_cup|O 0 12 0 10.5 0.5 g xz;O 0 -18 0 9 0.5 g xz
chopsticks|O -6 21 0 1.2 0.3 g xz;O 6 21 0 1.2 0.3 g xz;O -6 17 0 1.2 0.3 g xz;O 6 17 0 1.2 0.3 g xz
spoon|R -4 15 1 -2 19 1 0.3 g;O 0 -24 0 1.6 0.3 g xz
fork|R -5 12 1 5 12 1 0.4 g;O 0 -24 0 1.6 0.3 g xz
butter_dish|B 0 -5 -11 31 1 1 g;B 0 -5 11 31 1 1 g;E 0 8 0 5 1 3 g
toast_rack|B 0 -12 -8 33 1 1 g;B 0 -12 8 33 1 1 g;E -14 -15 0 2 2 2 d;E 14 -15 0 2 2 2 d
napkin_holder|B 0 -13 -7 25 1 1 g;B 0 -13 7 25 1 1 g;E -10 -16 0 2 2 2 d;E 10 -16 0 2 2 2 d
dish_rack|B 0 -10 -13 36 1 1 g;B 0 -10 13 36 1 1 g;G -15 -8 0 7 1 5 0 0.5 1 21 m
cleaver|R -10 0 1 10 0 1 0.6 g;G 0 -22 3 1 3 0 5 2 0.5 0.6 w
peeler|O 0 -20 3 1.3 0.4 g xy;R -7 10 1 7 10 1 0.4 g
garlic_press|G -4 14 5 3 3 4 3 1 0.5 1 d;E 0 7 6 2 2 0.8 g
potato_masher|O 0 -15 0 10.6 0.4 g xz;B 0 19 3 3 10 0.6 w
kitchen_tongs|G -8 -20 2 1 4 0 2 5 0.5 0.7 g;G 8 -20 2 1 4 0 2 5 0.5 0.7 g
skimmer|O 0 13 0 9.5 0.4 g xy;O 0 -24 0 1.5 0.3 g xz
fish_slice|G -6 17 1.2 5 1 3 0 1 7 0.4 d;E 0 -16 3 1 1 0.5 g
pasta_server|O 0 13 0 7.5 0.4 g xy;B 0 -21 1 2 9 0.6 w
pastry_wheel|O 0 17 0 7.5 0.5 g xy;E 0 17 2 1.7 1.7 0.7 g
salad_spinner|O 0 10 0 19 0.6 g xz;O 0 -14 0 12 0.5 d xz;E 13 20 0 3.4 1.2 3.4 g
mandoline_slicer|G -8 2 -12 9 1 2 0 0.3 0.5 17 g;B 0 6 13 9 1 7 g
bamboo_steamer|O 0 -9 0 18 0.5 g xz;O 0 4 0 18 0.5 g xz;G -13 10 0 10 1 3 0 0.5 0.7 23 d
tagine|O 0 -11 0 19 0.5 g xz;O 0 22 0 4 0.5 g xz;E 0 24 0 4.5 1.5 4.5 g
samovar|O 0 21 0 9 0.6 g xz;O 0 -22 0 9 0.6 g xz;E 20 -2 0 2 1 2 d
sugar_tongs|R -10 -20 1 -6 -20 1 0.4 g;R 6 -20 1 10 -20 1 0.4 g
safety_pin|B 0 23 0 8 1 4 g;O 0 -20 0 3 0.45 g xy
prism|R -18 -15 -13 18 -15 -13 0.3 v;R 18 -15 -13 0 19 -13 0.3 v;R 0 19 -13 -18 -15 -13 0.3 v;R -18 -15 13 18 -15 13 0.3 v;R 18 -15 13 0 19 13 0.3 v;R 0 19 13 -18 -15 13 0.3 v
desiccator|O 0 3 0 20 0.6 g xz;O 0 -20 0 16 0.4 g xz
folding_screen|C -10 -12 0 1 5 g;C -10 12 0 1 5 g;C 10 -12 0 1 5 g;C 10 12 0 1 5 g
bell_tower|R 0 12 0 0 -4 0 0.5 g;E 0 -5 0 2 2 2 g;B 0 15 0 23 2 3 t
"""

_DETAIL_MAP={key:recipe for key,recipe in (row.split('|',1) for row in _DETAILS.strip().splitlines())}
_DETAIL_MAP.update({key:recipe for key,recipe in (row.split('|',1) for row in _KITCHEN_DETAILS.strip().splitlines())})

_APPLIANCE_DETAILS=r"""
toaster|B 15 -1 0 3 2 5 g;G -8 -1 9 5 1 4 0 1 5 0.5 d;R 0 -8 -7 7 -15 -14 0.6 d
blender|B 0 -16 10 10 3 1 w;O 0 -10 0 7 0.6 g xz;G -4 2 10 1 4 0 4 3 0.4 0.5 w
stand_mixer|O -13 10 0 4 0.5 g yz;R 10 -3 0 5 -10 0 0.6 m;R 10 -3 0 15 -10 0 0.6 m;O 5 -4 0 13 0.5 g xz
microwave|G 17 -8 -5 1 5 0 3 0.5 0.5 13 d;B 15 -8 13 3 2 1 g;E 15 8 13 2 2 0.6 w
refrigerator|B 0 -24 12 23 2 2 d;B -11 -9 12 2 17 1 g;B -11 16 12 2 7 1 g;E 8 -2 14 1 1 0.5 w
washing_machine|O 0 -4 16 10 0.6 g xy;B -9 13 15 11 1 1 g;B 0 -18 13 25 1 1 d;E 10 -13 14 2 2 0.5 w
vacuum_cleaner|O -9 -12 9 3 0.6 g xy;B 0 -4 0 9 2 7 d;O 18 17 0 2.5 0.5 w xz;O 18 13 0 2.5 0.5 w xz
sewing_machine|B -14 -14 0 11 1 11 g;E 17 5 1 2 2 1 g;R -13 18 0 9 21 0 0.3 w;G 5 -9 7 5 1 2 0 0.6 4 0.5 d
electric_iron|B 0 -13 0 34 1 15 g;G -9 -11 7 7 1 3 0 1 0.5 1 d;E 3 9 2 3 1 3 g
hair_dryer|O -14 8 0 5.5 0.5 g yz;G 10 8 6 1 5 0 2 7 0.5 0.5 d;B 7 -6 4 3 7 1 w
telephone|O 0 -1 7 5 0.5 g xz;G -10 11 4 6 1 4 0 1 1 1 w;B 0 -13 12 15 1 1 g
camera|O 0 0 15 7.5 0.5 g xy;G -14 0 9 1 6 0 3 2 0.7 1 w;E 12 13 0 3 1 2 g
computer_mouse|B 0 4 -9 11 1 2 g;R -8 1 -9 -8 1 8 0.4 d;R 8 1 -9 8 1 8 0.4 d
keyboard|B 0 3 9 41 1 1 g;B -21 0 0 1 5 15 w;B 21 0 0 1 5 15 w
monitor|B 0 -7 4 35 1 1 g;B 0 -22 0 15 1 11 w;E 17 -5 4 0.7 0.7 0.4 r
printer|G -13 -6 14 8 1 3.5 0 1 1 0.5 g;E 13 5 14 1 1 0.5 r;B -7 7 14 11 1 1 w
projector|G -12 -6 11 1 5 0 2 7 0.5 0.5 d;O 0 -7 14 6 0.5 g xy;R -9 13 2 9 13 2 0.5 w
radio|G -15 -7 8 8 1 2 0 0.5 15 0.5 g;R 4 4 9 13 4 9 0.4 w;E 9 -6 10 1 1 0.5 g
television|B -4 -12 13 23 1 1 g;G 13 -9 13 5 1 1 0 0.4 5 0.6 d;B -14 -17 0 5 6 7 d;B 14 -17 0 5 6 7 d
game_controller|O -5 -1 8 2.8 0.4 g xy;O 5 -1 8 2.8 0.4 g xy;B 0 6 7 5 2 1 w
desk_fan|O 0 7 2 11 0.5 w xy;O 0 7 2 6 0.5 w xy;E 0 7 3 3 3 1 g;B 0 -20 5 9 1 3 d
ceiling_fan|O 0 4 0 7 0.5 g xz;C 0 -4 0 4 2 g;R 3 -1 0 3 -16 0 0.3 g;E 3 -17 0 1 1 1 g
flashlight|O 0 18 0 9 0.5 g xz;O 0 -17 0 5 0.5 g xz;G -4 -5 4 5 1 2 0 0.5 9 0.5 w
table_lamp|O 0 10 0 13 0.6 g xz;O 0 25 0 6 0.5 g xz;B 0 -23 6 7 1 2 d;R 0 -22 -5 5 -27 -13 0.5 d
radiator|C 22 18 0 3 3 g;B 0 -18 -4 29 2 3 d;B 0 18 -4 29 2 3 d
boiler|G -10 14 10 7 1 3.3 0 1 5 0.5 d;O 0 -4 11 5 0.4 g xy;B 0 -16 11 21 1 1 g
air_conditioner|R -20 -7 9 20 -7 9 0.5 g;G -15 4 9 11 1 3 0 0.5 1 0.5 d;B 16 6 9 5 2 1 w
dishwasher|B -14 -2 15 1 29 1 g;B 14 -2 15 1 29 1 g;G -7 16 15 5 1 3 0 1 1 0.5 w
rice_cooker|O 0 9 0 16 0.6 g xz;B 0 -2 16 7 1 0.5 w;E 7 11 0 2 1 2 g
waffle_iron|B 0 -1 12 23 1 1 g;B 11 13 -3 3 1 2 r;B 6 13 -3 3 1 2 w
sandwich_press|B -14 -2 0 1 3 21 g;B 14 -2 0 1 3 21 g;B 10 13 -6 3 1 2 r
electric_kettle|O 0 -21 0 13 0.5 g xz;B 5 -8 11 3 16 1 v;B -2 16 0 7 2 5 d
induction_hob|B 0 -3 15 41 2 1 g;E 14 1 10 1 0.5 1 w;G -15 0 12 5 1 3 0 1 0.4 1 w
electric_hotplate|O 0 3 0 10 0.5 g xz;B 0 -11 11 23 1 1 d;R 0 -7 -12 5 -15 -17 0.5 d
electric_blanket_controller|B -5 -9 4 1 8 0.6 g;E 0 11 5 1.3 1.3 0.5 r;B 0 -3 4 9 1 0.6 w
dehumidifier|G -8 12 11 9 1 2 0 0.5 6 0.5 w;B 0 -17 11 17 1 1 g;E 0 -18 0 9 1 5 d
humidifier|O 0 -17 0 13 0.5 g xz;O 0 19 0 6 0.5 g xz;E 7 -7 11 2 2 0.7 g
air_purifier|G -7 -3 14 8 1 2 0 0.5 23 0.5 d;O 0 19 0 12 0.5 g xz;E 0 21 0 1 0.5 1 w
food_dehydrator|B 0 -16 14 17 4 1 d;B 0 -10 13 27 1 1 g;B 0 -3 13 27 1 1 g;B 0 4 13 27 1 1 g;B 0 11 13 27 1 1 g
tie_clip|B 0 2 1 17 1 2 w;E 13 2 2 1 0.5 1 g
book|R 15 -1 -18 15 -1 18 0.2 g;R 15 1 -18 15 1 18 0.2 g;B -16 0 -9 1 5 2 g;B -16 0 9 1 5 2 g
"""
_DETAIL_MAP.update({key:recipe for key,recipe in (row.split('|',1) for row in _APPLIANCE_DETAILS.strip().splitlines())})

_VESSELS=set('frying_pan saucepan stockpot wok kettle teapot coffee_pot french_press colander strainer mortar_pestle pressure_cooker bundt_pan egg_cup butter_churn cheese_press samovar bamboo_steamer tagine bucket watering_can toilet urinal bathtub washbasin soap_dish beaker graduated_cylinder erlenmeyer_flask round_bottom_flask volumetric_flask separatory_funnel burette reagent_bottle crucible desiccator petri_dish funnel buchner_funnel ink_bottle'.split())
_UPHOLSTERY=set('office_chair sofa bed bunk_bed crib chaise_longue ottoman baby_high_chair folding_cot hammock wheelchair baby_stroller dental_chair ambulance_stretcher hospital_bed'.split())
_OPTICS=set('camera binoculars telescope microscope projector refractometer dental_mirror ophthalmoscope otoscope spectacles hand_mirror'.split())
_LEATHER=set('suitcase backpack wallet coin_purse eyeglass_case baseball_glove rugby_ball football_helmet belt_buckle suspender_clip'.split())
_BALLS=set('bowling_ball rugby_ball shot_put'.split())
_PIPEWORK=set('faucet shower_head sink_trap bathtub_stop toilet_paper_holder towel_rack door_knob door_hinge stethoscope crutches walker'.split())
_BOARDS=set('go_board backgammon_board mancala_board chinese_checkers_board tangram soma_cube connect_four pinball_machine foosball_table air_hockey_table billiard_table'.split())
_AIRCRAFT=set('airplane glider helicopter rocket space_shuttle satellite space_station airship'.split())
_WATERCRAFT=set('sailboat canoe submarine tugboat anchor ship_wheel propeller'.split())
# Planned dimensions are preserved; small object-specific mounting attitudes
# open up bowls, controls, cutting edges and reading surfaces in a rotating view.
_POSE={
'grip':(-.12,.08),'kitchen':(.08,-.12),'panel':(.04,-.08),
'document':(.08,-.10),'furniture':(-.025,.10),'housecare':(.07,-.08),
'accessory':(-.13,.09),'game':(.11,-.10),'sport':(-.14,.08),
'vehicle':(.025,-.04),'architecture':(0,.06),'mechanism':(-.08,.10),
'laboratory':(.06,-.08),'medical':(-.07,.08),'street':(.025,-.05)}

_ATTITUDES={}
def _attitude(roll,pitch,keys):
    for key in keys.split():_ATTITUDES[key]=(roll,pitch)
_attitude(-.30,.10,'hammer claw_hammer mallet ball_peen_hammer pickaxe axe adze')
_attitude(.23,-.06,'screwdriver wood_chisel gimlet soldering_iron brace_drill hand_drill')
_attitude(.32,.12,'pliers locking_pliers scissors bolt_cutter rivet_gun wire_stripper')
_attitude(-.06,-.21,'handsaw hacksaw coping_saw wood_plane spokeshave tile_cutter')
_attitude(.10,-.12,'adjustable_wrench pipe_wrench ratchet_socket_wrench hex_key pipe_cutter')
_attitude(-.23,-.09,'shovel garden_fork rake hoe crowbar ladder stepladder')
_attitude(.02,-.035,'spirit_level tape_measure vernier_caliper micrometer bench_vise c_clamp')
_attitude(.16,-.18,'paint_roller paintbrush putty_knife trowel staple_gun caulking_gun power_drill wheelbarrow')
_attitude(-.10,-.28,'frying_pan saucepan stockpot wok colander strainer pressure_cooker bundt_pan muffin_pan ice_cube_tray bamboo_steamer')
_attitude(.09,-.12,'kettle teapot coffee_pot french_press coffee_grinder samovar tagine')
_attitude(-.25,.13,'rolling_pin whisk ladle slotted_spatula grater corkscrew can_opener nutcracker_tool rotary_eggbeater pizza_cutter')
_attitude(.29,-.06,'chopsticks spoon fork sugar_tongs peeler cleaver potato_masher kitchen_tongs skimmer fish_slice pasta_server pastry_wheel')
_attitude(.02,-.30,'mortar_pestle egg_cup butter_dish toast_rack napkin_holder dish_rack salad_spinner')
_attitude(-.09,.12,'meat_grinder citrus_press food_scale butter_churn cheese_press garlic_press mandoline_slicer')

_ROLE_COLORS={
'm':(.45,.49,.53),'d':(.018,.025,.033),'t':(.26,.105,.035),
'w':(.78,.76,.68),'r':(.55,.035,.02),'b':(.025,.10,.37),
'g':(.58,.35,.07),'v':(.18,.39,.43)}

def _role(tint,color):
    if np.allclose(tint,color,atol=1e-7):return 'a'
    for role,c in _ROLE_COLORS.items():
        if np.allclose(tint,c,atol=1e-6):return role
    return 'a'

def _box_loop(builder,lo,hi,c='m',plane='xy',inset=.08,r=.35):
    center=(lo+hi)/2;span=hi-lo
    if plane=='xy':
        x=span[0]*(.5-inset);y=span[1]*(.5-inset);z=hi[2]+r*.5
        pts=[(center[0]-x,center[1]-y,z),(center[0]+x,center[1]-y,z),(center[0]+x,center[1]+y,z),(center[0]-x,center[1]+y,z)]
    else:
        x=span[0]*(.5-inset);z=span[2]*(.5-inset);y=hi[1]+r*.5
        pts=[(center[0]-x,y,center[2]-z),(center[0]+x,y,center[2]-z),(center[0]+x,y,center[2]+z),(center[0]-x,y,center[2]+z)]
    if min(x,y if plane=='xy' else z)>.15:builder.add(builder.tube(pts,r,True,8),c=c)

def _ellipse_loop(builder,lo,hi,c='m',plane='xz',r=.45):
    center=(lo+hi)/2;span=(hi-lo)/2;pts=[]
    for i in range(40):
        a=i*math.tau/40
        if plane=='xz':p=(center[0]+span[0]*math.cos(a),hi[1],center[2]+span[2]*math.sin(a))
        elif plane=='xy':p=(center[0]+span[0]*math.cos(a),center[1]+span[1]*math.sin(a),center[2])
        else:p=(center[0],center[1]+span[1]*math.cos(a),center[2]+span[2]*math.sin(a))
        pts.append(p)
    builder.add(builder.tube(pts,r,True,8),c=c)

def _barrel_grip(v,axis):
    """Rebuild contact sections as tapered, gently barrelled ergonomic grips."""
    p=v[:,:3];n=v[:,3:];lo=p.min(0);hi=p.max(0);center=(lo+hi)/2;half=max((hi[axis]-lo[axis])/2,1e-3)
    q=(p[:,axis]-center[axis])/half;s=.88+.14*(1-q*q);ds=-.28*q/half
    others=[j for j in range(3) if j!=axis];old=p[:,others]-center[others]
    corrected=n.copy();corrected[:,axis]-=np.sum(n[:,others]*old,axis=1)*ds/s
    corrected[:,others]/=s[:,None];corrected/=np.linalg.norm(corrected,axis=1)[:,None]
    p[:,others]=center[others]+old*s[:,None];v[:,3:]=corrected


def _parse(builder,recipe):
    for command in recipe.split(';'):
        a=command.split();op=a[0]
        if op in ('B','E'):
            n=list(map(float,a[1:7]));getattr(builder,op)(n[:3],n[3:],a[7])
        elif op=='R':
            n=list(map(float,a[1:8]));builder.R(n[:3],n[3:6],n[6],a[8])
        elif op=='O':
            n=list(map(float,a[1:6]));builder.O(n[:3],n[3],n[4],a[6],a[7])
        elif op=='C':
            n=list(map(float,a[1:6]));builder.C(n[:3],n[3],n[4],a[6])
        elif op=='G':
            n=list(map(float,a[1:11]));builder.grid(n[:3],int(n[3]),int(n[4]),n[5:7],n[7:10],a[11])
        else:raise ValueError(op)


_WIRE=set('paperclip safety_pin crowbar hex_key coil_spring chain knitting_needle'.split())
def _round(v):
    return sum(len(np.unique(np.round(v[:,i],3)))>14 for i in range(3))>=2

def _rim(builder,v,c='g',fraction=1.):
    lo=v[:,:3].min(0);hi=v[:,:3].max(0);target=lo[1]+(hi[1]-lo[1])*fraction
    distance=np.abs(v[:,1]-target);near=v[distance<=max(float(distance.min())+.01,(hi[1]-lo[1])*.025),:3]
    a=near.min(0);z=near.max(0)
    if min(z[0]-a[0],z[2]-a[2])>.7:
        _ellipse_loop(builder,a,z,c,'xz',.35)

def _joint(builder,v,c='g'):
    lo=v[:,:3].min(0);hi=v[:,:3].max(0)
    if _round(v):_rim(builder,v,c,.55)
    else:_box_loop(builder,lo,hi,c,'xy',.06,.32)


_REBUILT=set('airplane glider space_shuttle ceiling_fan'.split())
def _rebuild(key,color,base_parts):
    if key not in _REBUILT:return base_parts
    b=_Builder(color)
    matrix=np.array(((1,0,0),(0,0,-1),(0,1,0)),dtype=float)
    if key in ('airplane','glider','space_shuttle'):
        if key=='airplane':polygons=[[(-27,-6),(-5,-2),(-5,7),(-27,-1)],[(5,-2),(27,-6),(27,-1),(5,7)]];remove={1}
        elif key=='glider':polygons=[[(-34,-2),(-5,-5),(-5,5),(-34,1)],[(5,-5),(34,-2),(34,1),(5,5)]];remove={1,5}
        else:polygons=[[(-25,-18),(-5,-5),(-5,13),(-25,-15)],[(5,-5),(25,-18),(25,-15),(5,13)]];remove={1,len(base_parts)-1}
        for polygon in polygons:
            b.P(polygon,1.2 if key=='glider' else 1.8,'a')
            vv=b.parts[-1][0][0];vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        return [part for i,part in enumerate(base_parts) if i not in remove]+b.parts
    # Correct four real fan blades: each has a tapered planform and its own
    # radial orientation, rather than four parallel rectangular blocks.
    remove={3,5,7,9}
    for i in range(4):
        b.P([(5,-2),(29,-4),(31,3),(5,2)],1.2,'t');vv=b.parts[-1][0][0]
        a=i*math.tau/4;c,s=math.cos(a),math.sin(a);yaw=np.array(((c,0,s),(0,1,0),(-s,0,c)))
        vv[:,:3]=(vv[:,:3]@matrix.T)@yaw.T+(0,3,0);vv[:,3:]=(vv[:,3:]@matrix.T)@yaw.T
    return [part for i,part in enumerate(base_parts) if i not in remove]+b.parts

def geometry(spec,color,base_parts):
    key=spec.key;base_parts=_rebuild(key,color,base_parts);finish,mode=_DESIGNS[key];swatches=tuple(_linear(c) for c in _FINISHES[finish]);body,secondary,trim,dark=swatches
    parts=[];roles=[];bounds=[];changed=0
    for (v,ix),tint,metal,rough in base_parts:
        v=v.copy();ix=ix.copy();role=_role(tint,color);lo=v[:,:3].min(0);hi=v[:,:3].max(0);span=hi-lo;axis=int(span.argmax())
        # Grip silhouettes are rebuilt per existing physical handle, never by key hash.
        if role in ('d','t') and span[axis]>12 and span[axis]>max(span[j] for j in range(3) if j!=axis)*2.4 and mode not in ('architecture','game'):
            _barrel_grip(v,axis);changed+=1
        roles.append(role);bounds.append((lo,hi,span))
        if role=='m':out=tuple(np.asarray(trim)*.4+np.asarray(secondary)*.25+np.asarray((.3,.34,.39))*.35);mm,rr=.92,.19
        elif role=='g':out=trim;mm,rr=.84,.24
        elif role=='d':out=dark;mm,rr=.01,.68
        elif role=='v':out=tuple(np.asarray(secondary)*.55+np.asarray(body)*.2+np.asarray((.12,.23,.29))*.25);mm,rr=.22,.10
        elif role=='w':out=secondary;mm,rr=.03,.29
        elif role=='t':out=tuple(np.asarray(body)*.6+np.asarray(secondary)*.4);mm,rr=.02,.46
        elif role=='r':out=body;mm,rr=.12,.32
        elif role=='b':out=secondary;mm,rr=.18,.30
        else:out=body;mm,rr=.14,.30
        parts.append(((v,ix),out,mm,rr))
    b=_Builder(color)
    if key in _DETAIL_MAP:_parse(b,_DETAIL_MAP[key])
    allv=np.vstack([p[0][0][:,:3] for p in parts]);lo=allv.min(0);hi=allv.max(0);span=hi-lo;center=(lo+hi)/2
    primary=max(range(len(bounds)),key=lambda i:float(np.prod(bounds[i][2])))
    plo,phi,pspan=bounds[primary];pc=(plo+phi)/2
    # Rolled mouths, lens retaining rings, upholstery welt, stitched leather,
    # casing joints and cast-metal ribs follow the REAL individual part bounds.
    if key in _VESSELS:
        if mode in ('laboratory','kitchen'):
            # Find the actual top opening, rather than drawing a giant circle at
            # the top of a spout or another accessory.
            candidates=[i for i,r in enumerate(roles) if r in ('m','g','v','w','t','a') and bounds[i][2][0]>5 and bounds[i][2][2]>4]
            i=max(candidates,key=lambda j:float(bounds[j][2][0]*bounds[j][2][2])) if candidates else primary
            _rim(b,base_parts[i][0][0],'g',1.)
        else:_rim(b,base_parts[primary][0][0],'m',1.)
    elif key=='chain':
        for y in (-22,-13,-4,5,14,23):b.E((0,y+5.8,0),(1.7,1.2,1.7),'g')
    elif key=='coil_spring':
        b.O((0,-25,0),10,1.5,'g','xz');b.O((0,25,0),10,1.5,'g','xz')
    elif key in _WIRE:
        pass
    elif key in _OPTICS:
        candidates=[i for i,r in enumerate(roles) if r=='v']
        for i in candidates or [primary]:
            a,z,s=bounds[i];plane=('yz','xz','xy')[int(s.argmin())];_ellipse_loop(b,a,z,'g',plane,.5)
    elif key in _UPHOLSTERY:
        for i,r in enumerate(roles):
            a,z,s=bounds[i]
            if r in ('a','d','w','t','b') and s[0]>9 and s[2]>7 and s[1]<s[0]:
                if _round(base_parts[i][0][0]):
                    aa=a.copy();zz=z.copy();aa[1]=zz[1]=(a[1]+z[1])/2;_ellipse_loop(b,aa,zz,'w','xz',.4)
                else:_box_loop(b,a,z,'w','xz',.06,.4)
    elif key in _LEATHER:
        if _round(base_parts[primary][0][0]):
            _ellipse_loop(b,plo,phi,'w','xy',.3)
            for a in np.linspace(0,math.tau,16,endpoint=False):
                p=pc+np.array((pspan[0]*.47*math.cos(a),pspan[1]*.47*math.sin(a),.5));q=pc+np.array((pspan[0]*.45*math.cos(a),pspan[1]*.45*math.sin(a),.5));b.R(p,q,.15,'g')
        else:
            _box_loop(b,plo,phi,'w','xy',.08,.35)
            for x in np.linspace(plo[0]+2,phi[0]-2,9):b.R((x,phi[1]-2,phi[2]+.3),(x+.5,phi[1]-3,phi[2]+.3),.17,'g')
    elif key in _PIPEWORK:
        for i,r in enumerate(roles):
            a,z,s=bounds[i]
            if s.max()>6 and s.min()>1 and r in ('m','g','w'):_ellipse_loop(b,a,z,'g',('yz','xz','xy')[int(s.argmin())],.3)
    elif key in _BALLS:
        _ellipse_loop(b,plo,phi,'w','xy',.25);_ellipse_loop(b,plo,phi,'g','xz',.25)
    elif key in _BOARDS:
        _box_loop(b,plo,phi,'g','xz',.025,.5)
    elif key in set('bicycle unicycle kick_scooter tricycle tandem_bicycle recumbent_bicycle rickshaw'.split()):
        for i,r in enumerate(roles):
            a,z,ss=bounds[i]
            if r=='d' and ss[0]>4 and ss[1]>4 and ss[2]<min(ss[0],ss[1])*.7:
                _ellipse_loop(b,a,z,'m','xy',.35);pp=(a+z)/2
                b.E((pp[0]+ss[0]*.28,pp[1],z[2]+.3),(1.5,.65,.3),'g');b.E((pp[0]-ss[0]*.28,pp[1],z[2]+.3),(1.5,.65,.3),'w')
    elif key=='dog_sled':
        b.R((-20,-19,-11),(25,-19,-11),.5,'m');b.R((-20,-19,11),(25,-19,11),.5,'m')
    elif mode=='vehicle':
        if key in _AIRCRAFT:
            for z in (-.25,.25):b.R((center[0]-.2*span[0],center[1],center[2]+z*span[2]),(center[0]+.2*span[0],center[1],center[2]+z*span[2]),.4,'g')
            _ellipse_loop(b,plo,phi,'m','xz',.4)
        elif key in _WATERCRAFT:
            _ellipse_loop(b,plo,phi,'g','xz',.5)
            b.R((center[0]-.3*span[0],lo[1]+span[1]*.25,hi[2]),(center[0]+.3*span[0],lo[1]+span[1]*.25,hi[2]),.5,'w')
        else:
            for i,r in enumerate(roles):
                a,z,s=bounds[i]
                if r=='d' and s[0]>4 and s[1]>4 and s[2]<min(s[0],s[1])*.7:_ellipse_loop(b,a,z,'m','xy',.4)
            # Safety lighting and bumper form use the actual front/rear envelope.
            for z in (-.3,.3):b.E((hi[0]-.5,lo[1]+span[1]*.35,center[2]+z*span[2]),(.8,1.3,1.8),'w');b.E((lo[0]+.5,lo[1]+span[1]*.35,center[2]+z*span[2]),(.7,1.2,1.5),'r')
    elif mode=='architecture':
        for i,r in enumerate(roles):
            a,z,s=bounds[i]
            if not _round(base_parts[i][0][0]) and s[0]>12 and s[1]>15 and s[2]>5:
                b.R((a[0],a[1]+s[1]*.35,z[2]+.25),(z[0],a[1]+s[1]*.35,z[2]+.25),.28,'g');b.R((a[0],a[1]+s[1]*.7,z[2]+.25),(z[0],a[1]+s[1]*.7,z[2]+.25),.28,'g')
        _rim(b,base_parts[primary][0][0],'m',.65) if _round(base_parts[primary][0][0]) else _box_loop(b,plo,phi,'m','xz',.015,.45)
    elif mode in ('panel','document','medical','street'):
        _joint(b,base_parts[primary][0][0],'g')
        # Deliberately visible, dimensional corner fixings: tailored to the real panel.
        for x in (plo[0]+pspan[0]*.12,phi[0]-pspan[0]*.12):
            for y in (plo[1]+pspan[1]*.12,phi[1]-pspan[1]*.12):
                if not _round(base_parts[primary][0][0]) and pspan[0]>8 and pspan[1]>8:b.E((x,y,phi[2]+.35),(.55,.55,.35),'m')
    elif mode=='furniture':
        # Mortise pins and a shaped edge belong to the existing boards, not a
        # repeated replacement furniture body.
        for i,r in enumerate(roles):
            a,z,s=bounds[i]
            if s[0]>10 and s[0]>s[1]*2 and s[2]>3:
                b.R((a[0]+1,z[1]+.25,a[2]+1),(z[0]-1,z[1]+.25,a[2]+1),.35,'g')
                for x in (a[0]+2,z[0]-2):b.E((x,z[1]+.4,(a[2]+z[2])/2),(.65,.35,.65),'m')
    elif mode=='laboratory':
        _box_loop(b,plo,phi,'g','xy',.10,.3)
        if pspan[1]>12:
            for y in np.linspace(plo[1]+2,phi[1]-2,7):b.R((phi[0]-3,y,phi[2]+.3),(phi[0]-.5,y,phi[2]+.3),.17,'w')
    elif mode=='mechanism':
        _ellipse_loop(b,plo,phi,'m',('yz','xz','xy')[int(pspan.argmin())],.45) if pspan.min()<pspan.max()*.35 else _rim(b,base_parts[primary][0][0],'m',.55)
        if key not in ('coil_spring','chain','prism','horseshoe_magnet'):
            for x in (-.28,.28):b.E((pc[0]+x*pspan[0],pc[1],phi[2]+.5),(.8,.8,.4),'g')
    elif mode=='grip':
        # Most tools also have individually authored hardware above.
        if key not in _DETAIL_MAP:_ellipse_loop(b,plo,phi,'g',('yz','xz','xy')[int(pspan.argmin())],.4)
    elif mode in ('accessory','sport','housecare','game','kitchen'):
        if mode=='game' and key.startswith('chess_'):_ellipse_loop(b,plo,phi,'g','xz',.4)
        else:_joint(b,base_parts[primary][0][0],'g')
    # Every open solid rod receives proper dimensional end ferrules. This also
    # corrects the visibly open cut ends of the original surface-tube rods.
    for (v,ix),tint,metal,rough in base_parts:
        if len(v)%10==0 and len(ix)==6*(len(v)-10):
            first=v[:10,:3];last=v[-10:,:3];p=first.mean(0);q=last.mean(0)
            r=float(np.linalg.norm(first-p,axis=1).mean())
            if .25<r<3.5 and np.linalg.norm(q-p)>r*3:
                b.E(p,(r,r,r),'m');b.E(q,(r,r,r),'m')
    # Added parts pass through the SAME semantic finish map, preserving rubber,
    # glass and machined-metal roughness instead of coating the whole sculpture.
    for mesh,tint,metal,rough in b.parts:
        role=_role(tint,color)
        if role=='m':tint=tuple(np.asarray(trim)*.5+np.asarray((.3,.34,.39))*.5);metal,rough=.92,.2
        elif role=='g':tint=trim;metal,rough=.8,.24
        elif role=='w':tint=secondary;metal,rough=.04,.32
        elif role=='d':tint=dark;metal,rough=.01,.67
        elif role=='r':tint=body;metal,rough=.12,.31
        elif role=='v':tint=secondary;metal,rough=.25,.10
        else:tint=body;metal,rough=.1,.35
        parts.append((mesh,tint,metal,rough))
    # Small mounting inclinations reveal functional faces in 360-degree rotation.
    roll,pitch=_POSE[mode]
    if key in _VESSELS:roll,pitch=.04,-.16
    if key in _BOARDS:roll,pitch=.02,-.23
    if key in _ATTITUDES:roll,pitch=_ATTITUDES[key]
    cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch)
    rz=np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)));rx=np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)));matrix=rx@rz
    result=[]
    for (v,ix),tint,metal,rough in parts:
        v=v.copy();v[:,:3]=v[:,:3]@matrix.T;v[:,3:]=v[:,3:]@matrix.T
        result.append(((v,ix),tint,metal,rough))
    return result
# GPU review correction: large-area, explicitly authored 96px tool designs.
# These rebuild the actual working head and contact surfaces, rather than adding
# tiny coloured end caps to the old beige/silver line silhouettes.
_TOOL_STYLES=r'''
hammer|#F16B4C|#55D5C3|#FFE49B|-0.26|0.08
claw_hammer|#3869E8|#FFB757|#D2F4E7|0.23|-0.08
mallet|#52CDB5|#C46AF0|#FFE4A1|-0.08|-0.15
screwdriver|#AC5CE8|#F6BD43|#EBDFFA|0.27|-0.06
adjustable_wrench|#12BEB4|#FF8057|#D9F1E7|-0.12|0.12
pipe_wrench|#EC5576|#57CBBE|#FFE3B8|0.18|-0.05
pliers|#F36BA1|#45C9CF|#FFF1A6|-0.22|-0.12
locking_pliers|#EFBF34|#7654D8|#E0F3EB|0.17|0.12
scissors|#29B8C9|#FF9266|#FFF0B3|-0.19|-0.05
handsaw|#FF8355|#436BE0|#F1E9C9|-0.08|-0.15
hacksaw|#9455E3|#2AD6B6|#FFE9B6|0.15|-0.10
axe|#FA9239|#27C9AB|#F5DEB0|-0.30|0.11
pickaxe|#E45CAE|#F7C638|#E8F4C8|0.14|-0.05
shovel|#26C5B4|#9565E5|#FFE3A4|-0.20|0.19
garden_fork|#EFC52D|#F46384|#D5F2D8|0.19|0.12
rake|#F26499|#4CCFBB|#FFF0AA|-0.16|0.26
hoe|#7989F0|#FFB43B|#C8F5DE|0.24|0.49
crowbar|#3976EA|#FF8249|#E5F3D9|0.31|0.12
spirit_level|#F3C82A|#315DE1|#DCFFF1|0.04|-0.16
tape_measure|#D65ABB|#4FD6BD|#FFF099|-0.11|0.08
vernier_caliper|#33BE9A|#FF9E53|#DFEEFF|0.48|0.07
micrometer|#F17486|#7264DB|#FFF3C7|-0.06|-0.14
hand_drill|#F38A35|#4D77D9|#FFF0A3|0.25|-0.09
power_drill|#E9674B|#23BFC2|#FFF0A4|-0.13|0.11
soldering_iron|#3D86E9|#FFA443|#D7F7E7|0.32|-0.12
bench_vise|#E25A70|#54C8BE|#FCE8AC|0.02|-0.17
c_clamp|#DFCC30|#875BE2|#E6F8D5|-0.11|0.13
paint_roller|#36BFC7|#F2C63E|#F7D8EA|0.22|-0.10
paintbrush|#F58B61|#426FE2|#FFF0AB|-0.25|0.10
putty_knife|#BD5CCA|#43CDB5|#FFE6B1|0.19|-0.12
trowel|#9ACF3B|#F66E86|#E3F1FF|-0.04|0.24
staple_gun|#4EA8E1|#F68A4D|#EAF4C8|0.08|-0.16
caulking_gun|#E9AC35|#A365D4|#D8F4E1|-0.12|0.15
wheelbarrow|#F17A53|#44BEB9|#EEE4B4|0.07|-0.13
ladder|#E6BF31|#4D79D4|#DEF5D8|-0.15|0.17
stepladder|#3ABBA9|#D36AA1|#FFE8B5|0.14|-0.16
ball_peen_hammer|#EF7E49|#4F90D6|#E8F5CE|0.16|-0.08
adze|#5879DB|#F2AF3C|#D4F4E3|-0.27|0.12
wood_plane|#27BBA9|#DE748C|#F8E1AD|0.08|-0.25
spokeshave|#B36ACF|#F1BA42|#DFEFC3|-0.04|-0.19
wood_chisel|#F2A134|#37BFB7|#ECE4FF|0.30|-0.08
gimlet|#D867B1|#5793DF|#FFF0AD|-0.29|0.10
coping_saw|#23B8C7|#F28451|#F1DFB4|0.12|-0.13
brace_drill|#D29B32|#8C67DA|#D8F5EA|-0.11|0.17
bolt_cutter|#E36C57|#4CBBB7|#FFE9AA|0.18|-0.10
rivet_gun|#9D65D6|#F4B53C|#D8F3DA|-0.13|0.09
wire_stripper|#4F8BDD|#ED799B|#FFF0B1|0.23|-0.06
ratchet_socket_wrench|#30BCA4|#F59B4A|#EDE5FF|-0.22|0.11
hex_key|#DE6E99|#4EBAC7|#F6E8AD|0.31|-0.08
pipe_cutter|#F0B832|#696FD4|#D7F5E3|-0.10|-0.16
tile_cutter|#D96C86|#42B8B0|#F4E5B1|0.04|-0.24
'''
_TOOL_ROWS=[r.split('|') for r in _TOOL_STYLES.strip().splitlines()]
_TOOL_COLORS={r[0]:r[1:4] for r in _TOOL_ROWS}
_TOOL_POSES={r[0]:(float(r[4]),float(r[5])) for r in _TOOL_ROWS}
COLORS.update({key:colors[0] for key,colors in _TOOL_COLORS.items()})
_TOOL_REBUILD=r'''
hammer|B 0 -5 0 6 25 6 a;E 0 -17 0 4 3 4 r;B 0 10 0 24 9 9 m;B -12 10 0 3 11 11 d;B 12 10 0 3 11 11 m;B 0 -4 3.2 3 15 1 r
claw_hammer|B 0 -5 0 6 25 6 a;E 0 -17 0 4 3 4 r;B -5 10 0 15 10 10 m;B -13 10 0 4 12 12 m;R 2 12 -2 13 9 -2 2.2 m;R 13 9 -2 15 5 -2 1.5 m;R 2 12 2 13 9 2 2.2 m;R 13 9 2 15 5 2 1.5 m;B 0 -4 3.2 3 15 1 r
mallet|B 0 -8 0 7 23 7 a;B 0 9 0 28 14 13 a;B -14 9 0 3 14 13 t;B 14 9 0 3 14 13 t;B 0 -7 4 3 14 1 r;E 0 -20 0 4 2 4 r
screwdriver|E 0 -8 0 6 13 5 a;B 0 -10 0 9 17 8 a;C 0 4 0 5 3 r;R 0 5 0 0 22 0 1.7 m;B 0 24 0 5 5 1 m;G -3 -12 5 3 1 3 0 1 11 1 r
adjustable_wrench|B 0 -10 0 8 21 6 a;B 0 2 0 10 7 7 a;B -8 12 0 6 19 7 m;B 0 21 0 20 5 7 m;B 8 11 0 6 11 7 m;B 0 6 0 13 7 8 a;C 1 7 0 3 6 g;B 0 -10 3.5 4 13 1 r
pipe_wrench|B 0 -9 0 8 25 7 a;B -8 12 0 6 21 8 a;B 0 22 0 22 6 8 a;B 8 10 0 6 13 8 m;B 0 3 0 13 7 8 a;G -6 19 5 7 1 2 0 1 3 1 d;G 4 13 5 3 1 2 0 1 4 1 d;B 0 -10 4 4 15 1 r
pliers|R -7 -17 0 -3 2 0 3 a;R 7 -17 0 3 2 0 3 a;E -8 -18 0 4 3 4 r;E 8 -18 0 4 3 4 r;B 0 3 0 11 8 6 m;R -3 6 0 -7 17 0 2.3 m;R 3 6 0 7 17 0 2.3 m;R -7 17 0 -3 21 0 2 m;R 7 17 0 3 21 0 2 m;E 0 3 4 3 3 1 g
locking_pliers|R -8 -19 0 -3 0 0 3 a;R 8 -19 0 3 0 0 3 a;B 0 4 0 13 9 7 m;R -4 6 0 -8 17 0 2.5 m;R 4 6 0 8 17 0 2.5 m;R -8 17 0 -3 21 0 2 m;R 8 17 0 3 21 0 2 m;R -5 -10 3 5 -4 3 1.2 r;C 8 -21 0 2.5 5 g;E 0 4 4 3 3 1 g
scissors|O -8 -12 0 6.8 2.5 a xy;O 8 -12 0 6.8 2.5 r xy;R -7 -6 0 7 21 0 1.8 m;R 7 -6 0 -7 21 0 1.8 m;E 0 3 2 3 3 1 g
handsaw|P -22,-8/10,-8/17,2/-19,9 2 m;O 18 1 0 8 3 a xy;B 19 1 0 3 15 5 a;G -21 -9 0 14 1 2.5 0 1 2.5 2 m;B -4 5 1.3 21 3 0.5 r;E 18 1 3 2 2 1 g
hacksaw|R -20 -8 0 -19 15 0 3 a;R -19 15 0 15 15 0 3 a;R 15 15 0 19 -8 0 3 a;R -20 -8 0 19 -8 0 0.8 m;B 20 -9 0 8 19 8 r;G -18 -9 0 18 1 2 0 0.7 1.5 1 m;B 20 -9 4.5 3 11 1 w
axe|B 0 -7 0 7 25 7 a;P -4,17/11,23/18,0/-4,8 6 m;R 17 1 3 12 21 3 0.6 g;B 0 -9 4 3 15 1 r;E 0 -21 0 4 2 4 r
pickaxe|B 0 -7 0 7 25 7 a;R -22 5 0 -12 13 0 3 m;R -12 13 0 0 17 0 3.5 m;R 0 17 0 13 12 0 3.5 m;R 13 12 0 23 5 0 2 m;B 0 -8 4 3 15 1 r
shovel|R 0 -1 0 0 15 0 2.4 a;O 0 20 0 6 2 r xy;P -10,-1/10,-1/11,-13/0,-24/-11,-13 4 a;R -10 -13 2 0 -23 2 1 m;R 0 -23 2 10 -13 2 1 m;R 0 -2 3 0 -17 3 0.8 r
garden_fork|R 0 -1 0 0 15 0 2.5 a;O 0 20 0 6 2 r xy;B 0 -5 0 23 6 6 a;R -10 -7 0 -10 -23 0 1.8 m;R -3 -7 0 -3 -23 0 1.8 m;R 3 -7 0 3 -23 0 1.8 m;R 10 -7 0 10 -23 0 1.8 m;B 0 8 3 3 9 1 r
rake|R 0 -3 0 0 22 0 2.7 a;B 0 -6 0 34 6 6 a;G -15 -13 2 9 1 3.75 0 2 11 3 m;B 0 10 3 4 13 1 r;E 0 24 0 3.2 2 3.2 r
hoe|R 0 -2 0 0 25 0 3 a;R 0 -2 0 0 -10 7 2.2 m;B 0 -13 9 28 4 19 a;B 0 -13 19 28 3 2 m;B 0 10 3.5 4 15 1 r
crowbar|R 3 24 0 -2 18 0 3 m;R -2 18 0 -2 -11 0 3 a;R -2 -11 0 -7 -19 0 3 a;R -7 -19 0 -16 -20 0 2.5 m;B -2 3 3 4 17 1 r;B -16 -20 0 7 3 5 m
spirit_level|B 0 0 0 45 12 9 a;B -22 0 0 4 13 10 r;B 22 0 0 4 13 10 r;E -13 0 5 5 3.2 1 d;E 0 0 5 5 3.2 1 d;E 13 0 5 5 3.2 1 d;E -13 0 6 3.8 2 0.5 v;E 0 0 6 3.8 2 0.5 v;E 13 0 6 3.8 2 0.5 v;B 0 5 4.5 31 1 1 w
tape_measure|B -4 0 0 24 26 13 a;B -4 0 7 16 18 2 r;O -4 0 8 5.5 1 d xy;B 14 -10 0 23 2 7 w;B 26 -8 0 3 6 9 m;G 6 -8 4 9 1 2 0 0.7 2 0.5 d;B -13 -11 0 5 5 14 d
vernier_caliper|B 0 0 0 45 6 5 a;B -18 11 0 6 23 6 a;B -12 -7 0 5 12 6 m;B 4 5 0 13 11 8 a;B 10 14 0 6 21 6 m;B 9 -8 0 5 13 6 m;G -19 2 3 21 1 2 0 0.4 2 0.6 w;B 2 5 5 6 5 1 r
micrometer|R -3 13 0 -16 13 0 4 a;R -16 13 0 -23 3 0 4 a;R -23 3 0 -21 -12 0 4 a;R -21 -12 0 -10 -18 0 4 a;R -10 -18 0 4 -15 0 4 a;R 4 -15 0 10 -8 0 4 a;R -3 13 0 25 13 0 2.3 m;R 14 13 0 24 13 0 4.5 r;O 14 13 0 4.5 0.7 g yz;B -20 -1 4 4 12 1 w
hand_drill|O -3 1 0 13 2.5 a xy;R -15 1 0 9 1 0 1.1 m;R -3 -11 0 -3 13 0 1.1 m;R -3 -21 0 -3 18 0 2.2 m;E -3 24 0 8 4 7 r;B -3 -15 0 6 9 6 d;R 10 1 0 19 1 0 1.7 m;B 20 1 0 6 13 6 a;E -3 1 3 3 3 1 g
power_drill|B 0 9 0 28 15 13 a;B 4 -8 0 10 23 10 r;B 5 -22 0 21 6 14 a;R -15 9 0 -27 9 0 2 m;R -12 9 0 -18 9 0 4.5 d;G -9 12 7 6 1 3 0 1 5 1 d;B 7 -7 6 4 11 1 w
soldering_iron|E 0 -10 0 6 13 5 a;B 0 -11 0 9 19 8 a;C 0 3 0 6 4 r;R 0 5 0 0 19 0 2.2 m;R 0 19 0 0 26 0 1 m;R 0 -23 0 7 -28 0 1.2 d;R 7 -28 0 18 -24 0 1.2 d;B 0 -10 5 3 11 1 w
bench_vise|B 0 -17 0 31 6 23 a;B 0 -6 0 18 20 15 a;B -12 7 0 9 17 23 a;B 10 7 0 9 17 23 a;B -12 16 0 9 3 25 m;B 10 16 0 9 3 25 m;R -18 -3 0 25 -3 0 2.8 m;R 25 -13 0 25 8 0 1.8 r;E 25 -13 0 2.6 2.6 2.6 r;E 25 8 0 2.6 2.6 2.6 r;B 0 -11 8 11 3 1 r
c_clamp|P 11,21/-10,21/-21,10/-21,-13/-9,-22/11,-22/11,-13/-7,-13/-12,-8/-12,7/-6,13/11,13 8 a;R 10 -29 0 10 10 0 2 m;B 10 10 0 12 4 12 m;R 1 -27 0 20 -27 0 1.7 r;B -17 -1 5 5 11 1 w
paint_roller|B 0 -17 0 9 19 8 r;R 0 -7 0 0 3 0 1.8 m;R 0 3 0 -15 3 0 1.8 m;R -15 3 0 -15 17 0 1.8 m;R -15 17 0 15 17 0 1.8 m;B 0 17 0 31 13 13 a;B 0 -17 4.5 4 11 1 w;O -15 17 0 6 0.5 w yz;O 15 17 0 6 0.5 w yz
paintbrush|B 0 -12 0 9 22 6 a;B 0 2 0 17 7 7 m;B 0 15 0 17 19 6 w;B 0 21 0 17 7 6 r;G -7 13 4 8 1 2 0 0.4 17 0.6 r;B 0 -12 3.7 4 13 1 r
putty_knife|B 0 -14 0 9 21 7 a;P -3,-4/3,-4/13,19/-13,19 2.5 m;R -12 19 2 12 19 2 0.6 g;B 0 -14 4 4 13 1 r;B 0 -4 0 11 3 8 r
trowel|P -20,-9/0,21/20,-9 3 m;R 0 1 1 0 1 11 2 m;B 0 1 15 23 8 8 a;B 0 1 19.5 13 3 1 r;E -9 1 15 2 4 4 r;E 9 1 15 2 4 4 r
staple_gun|P -18,-13/14,-13/14,14/-16,14/-16,5/3,5/3,-3/-18,-3 11 a;R -13 16 0 15 22 0 3 r;B -15 -12 0 7 4 12 m;G -12 12 6 7 1 4 0 1 1 0.8 w
caulking_gun|B 0 8 0 37 13 13 a;B 12 -9 0 8 25 8 r;R -26 8 0 20 8 0 2 m;P -30,6/-19,13/-19,4 5 w;R 20 8 0 25 16 0 1.5 m;B 0 8 7 21 5 1 w
wheelbarrow|E 0 0 0 19 10 13 a;E 0 7 0 16 3 10 r;O -22 -13 0 9 2.5 d xy;E -22 -13 0 3 3 3 m;R -20 -7 -10 28 6 -10 2 m;R -20 -7 10 28 6 10 2 m;B 25 6 -10 11 5 5 r;B 25 6 10 11 5 5 r;R 5 -7 -9 10 -23 -9 2 a;R 5 -7 9 10 -23 9 2 a
ladder|B -11 0 0 5 51 7 a;B 11 0 0 5 51 7 a;G 0 -20 0 1 6 0 8 22 3.5 5 r;B -11 -26 0 7 4 9 d;B 11 -26 0 7 4 9 d;B 0 27 0 27 3 7 r
stepladder|R -12 -26 9 -12 25 0 2.7 a;R 12 -26 9 12 25 0 2.7 a;R -12 25 0 -12 -26 -20 2.7 a;R 12 25 0 12 -26 -20 2.7 a;B 0 25 0 29 6 15 r;G 0 -19 6 1 5 0 9 25 3 11 w;R -12 0 7 -12 -5 -13 1.5 m;R 12 0 7 12 -5 -13 1.5 m
ball_peen_hammer|B 0 -6 0 7 25 7 a;B -5 10 0 16 10 10 m;E 9 10 0 6 6 6 m;B 0 -6 4 3 15 1 r;E 0 -20 0 4 2 4 r
adze|B 0 -6 0 7 25 7 a;B 0 13 -3 9 9 13 m;P -11,5/11,5/12,-6/-12,-6 3 m;R -11 -6 2 11 -6 2 0.7 g;B 0 -7 4 3 15 1 r
wood_plane|B 0 -7 0 43 13 19 a;B 0 -14 0 45 2 20 m;B 1 7 0 7 19 15 m;O -13 7 0 8 2.8 r xy;E 15 5 0 5 8 5 r;B 0 -1 10 25 3 1 w;E 1 9 8 3 3 1 g
spokeshave|B 0 0 0 21 11 13 a;R -10 0 0 -28 1 0 3.5 r;R 10 0 0 28 1 0 3.5 r;B 0 -6 4 17 3 9 m;E -6 8 0 3 2 3 g;E 6 8 0 3 2 3 g;B 0 1 7 9 3 1 w
wood_chisel|E 0 -12 0 5.5 13 5 a;B 0 -12 0 9 19 8 a;C 0 2 0 5 4 r;B 0 15 0 13 23 3 m;B 0 27 0 14 2 2 m;B 0 -12 5 3 13 1 w
gimlet|R 0 -28 0 0 9 0 1.8 m;R -15 14 0 15 14 0 4.5 a;E -16 14 0 3 5 5 r;E 16 14 0 3 5 5 r;O 0 -7 0 3 0.7 g xz;O 0 -13 0 2.6 0.7 g xz;O 0 -19 0 2.2 0.7 g xz
coping_saw|R -18 -10 0 -18 19 0 2.4 a;R -18 19 0 18 19 0 2.4 a;R 18 19 0 18 -10 0 2.4 a;R -18 -10 0 18 -10 0 0.7 m;B -18 -22 0 9 21 8 r;B -18 -22 4.5 3 13 1 w
brace_drill|R 0 -27 0 0 -10 0 2 m;R 0 -10 0 15 -1 0 2.5 m;R 15 -1 0 15 15 0 4 a;R 15 15 0 0 23 0 2.5 m;E 0 28 0 8 4 8 r;B 15 7 4.5 4 11 1 w;C 0 -17 0 4 7 d
bolt_cutter|R -3 3 0 -14 -26 0 3.5 a;R 3 3 0 14 -26 0 3.5 a;B 0 8 0 15 11 9 m;R -6 10 0 -9 21 0 3 m;R 6 10 0 9 21 0 3 m;R -9 21 0 -2 25 0 2 m;R 9 21 0 2 25 0 2 m;E 0 8 5 3 3 1 g;B -13 -20 3 4 9 1 r;B 13 -20 3 4 9 1 r
rivet_gun|B 0 12 0 23 11 13 a;R -6 7 0 -13 -23 0 3.5 a;R 6 7 0 13 -23 0 3.5 r;R 0 17 0 0 28 0 2.5 m;E 0 7 7 3 3 1 g;B 0 13 7 11 3 1 w
wire_stripper|R -4 1 0 -11 -22 0 3.5 a;R 4 1 0 11 -22 0 3.5 r;B -5 13 0 6 23 5 m;B 5 13 0 6 23 5 m;O 0 14 3 3 0.7 d xy;E 0 3 4 3 3 1 g;B -10 -14 3 3 9 1 w
ratchet_socket_wrench|B 0 -10 0 8 27 7 a;R 0 3 0 0 12 0 3 m;O 0 18 0 10 3 m xy;E 0 18 0 7 7 2.5 r;E 0 18 3 3 3 1 g;B 0 -10 4 4 17 1 r
hex_key|R -11 -25 0 -11 20 0 3 a;R -11 20 0 19 20 0 3 a;R -11 -25 0 -11 -19 0 3 m;R 14 20 0 21 20 0 3 m;B -11 0 3 3 17 1 r
pipe_cutter|P 11,20/-12,20/-22,10/-22,-16/12,-16/12,-8/-10,-8/-10,11/11,11 9 a;R 8 -28 0 8 11 0 2 m;O 8 13 0 6 2 m xy;B 8 -27 0 21 6 11 r;G 0 -27 6 7 1 2.5 0 1 3 1 w
tile_cutter|B 0 -16 0 49 7 27 a;R -22 -9 -8 22 -9 -8 1.8 m;R -22 -9 8 22 -9 8 1.8 m;B 0 -8 0 11 8 23 r;R 0 -3 0 -13 26 0 2.5 m;B -13 26 0 8 13 8 r;O 0 -11 0 4 1.4 m yz;B 0 -12 14 35 2 1 w
'''
_TOOL_RECIPES={key:recipe for key,recipe in (row.split('|',1) for row in _TOOL_REBUILD.strip().splitlines() if row.strip())}
assert set(_TOOL_RECIPES)==set(_TOOL_COLORS)
_PRE_TOOL_GEOMETRY=geometry


def _tool_prism(builder,points,depth,color):
    # Ear clipping preserves real C/U-shaped voids; triangle fans would fill
    # the clamp throat and staple-gun handle with erroneous overlapping faces.
    points=np.asarray(points,dtype=float)
    signed=sum(points[i,0]*points[(i+1)%len(points),1]-points[(i+1)%len(points),0]*points[i,1] for i in range(len(points)))
    if signed<0:points=points[::-1]
    remaining=list(range(len(points)));triangles=[]
    def cross(a,b):return a[0]*b[1]-a[1]*b[0]
    while len(remaining)>3:
        found=False
        for j,ib in enumerate(remaining):
            ia=remaining[j-1];ic=remaining[(j+1)%len(remaining)];a,b,c=points[[ia,ib,ic]]
            if cross(b-a,c-b)<=1e-8:continue
            inside=False
            for ip in remaining:
                if ip in (ia,ib,ic):continue
                p=points[ip]
                if min(cross(b-a,p-a),cross(c-b,p-b),cross(a-c,p-c))>=-1e-8:inside=True;break
            if inside:continue
            triangles.append((ia,ib,ic));remaining.pop(j);found=True;break
        if not found:raise ValueError('Invalid tool silhouette polygon')
    triangles.append(tuple(remaining))
    vertices=[];indices=[]
    for z,sign in ((-depth/2,-1),(depth/2,1)):
        start=len(vertices)
        vertices.extend((x,y,z,0,0,sign) for x,y in points)
        for a,b,c in triangles:indices.extend((start+a,start+b,start+c) if sign==1 else (start+a,start+c,start+b))
    for j,a in enumerate(points):
        b=points[(j+1)%len(points)];n=np.array((b[1]-a[1],a[0]-b[0],0.));n/=np.linalg.norm(n);start=len(vertices)
        for q,z in ((a,-depth/2),(b,-depth/2),(b,depth/2),(a,depth/2)):vertices.append((*q,z,*n))
        indices.extend((start,start+1,start+2,start,start+2,start+3))
    builder.add((np.asarray(vertices,dtype='f4'),np.asarray(indices,dtype='u4')),c=color)

def _tool_geometry(key):
    primary,secondary,light=map(_linear,_TOOL_COLORS[key]);b=_Builder(primary)
    b.colors.update(a=primary,r=secondary,w=light,g=_linear('#E8D296'),m=_linear('#9AADB8'),d=_linear('#233143'),t=_linear('#D6B985'),v=_linear('#8CDFCA'),b=secondary)
    for command in _TOOL_RECIPES[key].split(';'):
        a=command.split()
        if a[0]=='P':_tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
        else:_parse(b,command)
    roll,pitch=_TOOL_POSES[key];cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch)
    matrix=np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (v,ix),tint,metal,rough in b.parts:
        v=v.copy();v[:,:3]=v[:,:3]@matrix.T;v[:,3:]=v[:,3:]@matrix.T
        if np.allclose(tint,b.colors['m']):metal,rough=.64,.31
        elif np.allclose(tint,b.colors['g']):metal,rough=.55,.32
        elif np.allclose(tint,b.colors['v']):metal,rough=.12,.15
        else:metal,rough=.025,.46
        out.append(((v,ix),tint,metal,rough))
    return out

def geometry(spec,color,base_parts):
    return _tool_geometry(spec.key) if spec.key in _TOOL_RECIPES else _PRE_TOOL_GEOMETRY(spec,color,base_parts)

CANDIDATE_REVISION='46.visual.2.tools.2'


# b03 additions; the first573 definitions above are preserved verbatim.
_register('b03_landmarks','eiffel_tower statue_of_liberty leaning_tower_of_pisa colosseum parthenon pantheon_rome hagia_sophia sagrada_familia sydney_opera_house burj_khalifa taipei_101 petronas_towers marina_bay_sands cn_tower space_needle gateway_arch atomium lotus_temple fallingwater villa_savoye guggenheim_new_york brasilia_cathedral notre_dame_paris st_basils_cathedral taj_mahal angkor_wat borobudur el_castillo_chichen_itza tower_bridge_london golden_gate_bridge millau_viaduct pont_du_gard','porcelain','b03_landmarks')
_register('b03_weaving','drop_spindle spinning_wheel distaff hand_carders drum_carder wool_combs cotton_gin flax_break scutching_board flax_hackle niddy_noddy yarn_swift yarn_ball_winder warping_mill warping_board loom_shuttle loom_reed heddle_frame reed_hook warping_paddle tablet_weaving_card lucet knitting_needles crochet_hook knitting_dolly circular_knitting_machine flatbed_knitting_machine floor_loom backstrap_loom warp_weighted_loom rug_tufting_gun quilting_frame','olive','b03_weaving')
_register('b03_printshop','screw_printing_press platen_printing_press cylinder_printing_press offset_printing_press rotary_web_press linotype_machine monotype_keyboard type_case composing_stick printing_chase metal_type_sort galley_tray printers_quoin inking_balls lithographic_stone etching_press etching_needle mezzotint_rocker engraving_burin engraving_roulette drypoint_burnisher aquatint_box screenprinting_frame screenprinting_squeegee screenprinting_carousel plate_exposure_unit paper_folding_machine saddle_stitcher perfect_binder spiral_binding_machine foil_stamping_press book_sewing_frame','carbon','b03_printshop')
_register('b03_agriculture','mouldboard_plough disc_harrow row_crop_cultivator seed_drill broadcast_spreader rice_transplanter combine_harvester reaper_binder hay_baler hay_rake_machine hay_tedder forage_harvester potato_digger beet_harvester cotton_picker corn_picker grain_auger bucket_grain_elevator threshing_machine winnowing_fan rice_huller corn_sheller feed_chopper oilseed_expeller sugarcane_crusher milking_machine cream_separator beehive_smoker honey_extractor egg_incubator poultry_feeder livestock_waterer sheep_shearing_machine','ochre','b03_agriculture')
_FINISHES.update({
'patina':('#6DA593','#DFD9BC','#D8B86A','#304C53'),
'iron':('#65564B','#D3C9AD','#9DADA9','#242D35'),
'curtain_glass':('#71ABBB','#DCE5E6','#B1BFC7','#284C63'),
'vermilion':('#C9583B','#E7C59A','#8EAAB7','#3B4049'),
'marble':('#F1ECE0','#D8C3A5','#7DA9B1','#40576D'),
'brick':('#B55743','#ECD7A2','#4E9B88','#304862'),
'basalt':('#6C7169','#DBD2AD','#83A19C','#343D42'),
'bridge_blue':('#DCD1B8','#5288B2','#ACB9BE','#2E465D')})
_finish('iron','eiffel_tower gateway_arch atomium')
_finish('patina','statue_of_liberty taipei_101')
_finish('curtain_glass','burj_khalifa petronas_towers marina_bay_sands')
_finish('marble','leaning_tower_of_pisa parthenon pantheon_rome hagia_sophia sydney_opera_house cn_tower space_needle lotus_temple villa_savoye guggenheim_new_york brasilia_cathedral notre_dame_paris taj_mahal millau_viaduct')
_finish('brick','st_basils_cathedral sagrada_familia')
_finish('clay','fallingwater colosseum angkor_wat el_castillo_chichen_itza pont_du_gard')
_finish('basalt','borobudur')
_finish('bridge_blue','tower_bridge_london')
_finish('vermilion','golden_gate_bridge')
_finish('berry','drop_spindle distaff hand_carders wool_combs niddy_noddy loom_shuttle lucet knitting_dolly')
_finish('lagoon','spinning_wheel drum_carder cotton_gin yarn_ball_winder circular_knitting_machine flatbed_knitting_machine rug_tufting_gun')
_finish('ochre','flax_break scutching_board flax_hackle warping_mill warping_board loom_reed heddle_frame warping_paddle')
_finish('clay','yarn_swift tablet_weaving_card floor_loom backstrap_loom warp_weighted_loom quilting_frame')
_finish('cobalt','reed_hook knitting_needles crochet_hook')
_finish('berry','screw_printing_press type_case composing_stick galley_tray inking_balls book_sewing_frame')
_finish('lagoon','platen_printing_press cylinder_printing_press etching_press screenprinting_carousel plate_exposure_unit paper_folding_machine')
_finish('cobalt','offset_printing_press rotary_web_press linotype_machine monotype_keyboard saddle_stitcher perfect_binder spiral_binding_machine')
_finish('brass','printing_chase metal_type_sort printers_quoin lithographic_stone etching_needle mezzotint_rocker engraving_burin engraving_roulette drypoint_burnisher aquatint_box screenprinting_frame screenprinting_squeegee foil_stamping_press')
_finish('olive','mouldboard_plough disc_harrow row_crop_cultivator seed_drill combine_harvester hay_baler forage_harvester cotton_picker feed_chopper')
_finish('coral','broadcast_spreader rice_transplanter reaper_binder hay_rake_machine potato_digger corn_picker threshing_machine corn_sheller')
_finish('ochre','hay_tedder beet_harvester grain_auger bucket_grain_elevator winnowing_fan rice_huller oilseed_expeller sugarcane_crusher')
_finish('lagoon','milking_machine cream_separator beehive_smoker honey_extractor egg_incubator poultry_feeder livestock_waterer sheep_shearing_machine')
COLORS={key:_FINISHES[finish][0] for key,(finish,mode) in _DESIGNS.items()}
COLORS.update({key:colors[0] for key,colors in _TOOL_COLORS.items()})
_B03_KEYS={key for key,(finish,mode) in _DESIGNS.items() if mode.startswith('b03_')}
_SITE_STONE={
'colosseum':'#B9AB91','parthenon':'#DBD5BE','pantheon_rome':'#C7B49B',
'sagrada_familia':'#D1B69B','fallingwater':'#A79B83','marina_bay_sands':'#89664D',
'notre_dame_paris':'#637D81','angkor_wat':'#A89A82','borobudur':'#6B6E65',
'el_castillo_chichen_itza':'#C9C6B4','tower_bridge_london':'#DDD2B9','pont_du_gard':'#D0B78B'}
_SITE_METAL={
'eiffel_tower':'#6D594B','burj_khalifa':'#7FA9B8','petronas_towers':'#9DADB7',
'marina_bay_sands':'#D4D6CD','cn_tower':'#5A8DA7','gateway_arch':'#B4C1C7',
'atomium':'#AFBAC1','tower_bridge_london':'#4A8BB9'}
_B03_FINISH_REASONS={
'b03_landmarks':'고유한 실존 건축 재료의 밝은 석재·벽돌·청동 녹청·강재·유리·금박을 원본 실제 부품 역할로 분리.',
'b03_weaving':'도장·옻칠 목재와 금속 바늘·북·잉아, 실제 섬유 경로·실타래의 크림색 실을 분리.',
'b03_printshop':'주철 프레임의 유색 에나멜, 가공 롤러·활자 금속, 종이·잉크·목재 손잡이를 분리.',
'b03_agriculture':'작업 프레임 도장, 흙을 가르는 강재 날·디스크, 검은 타이어·밝은 호퍼·유리 운전석을 분리.'}
_B03_DETAILS=r'''
eiffel_tower|R -13 -9 -9 13 -9 -9 0.6 w;R -13 -9 9 13 -9 9 0.6 w;B 0 15 0 9 3 7 d
statue_of_liberty|B 0 -31 0 31 2 25 w;G -8 -20 10 5 1 4 0 1 8 0.7 d;B 7 3 7 7 11 0.7 w
leaning_tower_of_pisa|G -5 -28 16 5 1 3 0 2 1 5 w;O 0 -25 0 16 0.5 g xz
colosseum|B 0 -24 0 61 3 47 t;B 0 -22 23 43 1 5 w
parthenon|G -20 10 16 10 1 4.5 0 2 3 1 t;B 0 -26 0 55 2 37 w;B 0 -29 0 59 2 41 t
pantheon_rome|O 0 23 -4 5 1 d xz;B 0 -25 24 47 2 17 t;B 0 -28 26 51 2 19 w
hagia_sophia|O 0 8 0 14.5 0.6 g xz;B 0 -12 16 11 17 1 d;G -14 -1 15 5 1 7 0 3 7 0.7 v
sagrada_familia|O -15 23 8 3.5 0.5 a xz;O -5 31 8 3.5 0.5 g xz;O 5 31 8 3.5 0.5 r xz;O 15 23 8 3.5 0.5 b xz;B 0 -26 0 43 2 33 w
sydney_opera_house|B 0 -22 0 61 2 41 t;B 0 -24 24 47 2 9 w;B 0 -26 27 51 2 9 w
burj_khalifa|G 0 -21 11 1 9 0 6 17 0.5 0.6 d;G 1 3 8 1 6 0 5 11 0.5 0.6 w;B 0 -30 0 39 2 31 w
taipei_101|G 0 -3 10 1 5 0 11 21 1 1 g;G 0 -3 -10 1 5 0 11 21 1 1 g;B 0 -32 0 29 3 29 t
petronas_towers|O -12 15 0 8 0.6 w xz;O 12 15 0 8 0.6 w xz;B 0 2 3 25 1 1 g;B 0 -31 0 49 2 27 w
marina_bay_sands|G -21 -17 9 1 7 0 6 9 0.5 0.6 d;G 0 -17 9 1 7 0 6 9 0.5 0.6 d;G 21 -17 9 1 7 0 6 9 0.5 0.6 d;B 0 30 -4 43 0.8 5 v
cn_tower|O 0 16 0 12 0.5 d xz;O 0 20 0 9 0.5 g xz;B 0 -32 0 23 2 19 w
space_needle|O 0 20 0 15 0.5 d xz;O 0 17 0 16 0.5 g xz;B 0 -32 0 31 2 27 t
gateway_arch|B -26 -31 0 11 2 13 w;B 26 -31 0 11 2 13 w;B 0 -33 0 67 1 29 a
atomium|O -17 17 -11 7 0.4 d xy;O 17 -17 11 7 0.4 d xy;B 0 -32 0 59 2 45 w
lotus_temple|C 0 -24 0 29 2 w;O 0 -22 0 27 1 v xz;B 0 -26 0 65 2 57 a
fallingwater|B 14 -12 17 17 3 5 a;B -15 2 11 15 3 5 a;R -20 -16 20 24 -16 20 0.5 m;R -23 -2 14 16 -2 14 0.5 m
villa_savoye|B 0 -30 0 59 2 45 a;R -22 18 17 22 18 17 0.5 m;R -22 18 -17 22 18 -17 0.5 m;B 0 -26 0 19 2 37 t
guggenheim_new_york|O 0 -17 0 15 0.5 d xz;O 0 -4 0 19 0.5 d xz;O 0 10 0 23 0.5 d xz;B 0 -28 0 59 3 45 t
brasilia_cathedral|O 0 -24 0 25 0.7 v xz;R 0 28 0 0 37 0 0.6 g;R -3 34 0 3 34 0 0.6 g;B 0 -29 0 61 2 51 w
notre_dame_paris|O 0 2 15 5.5 0.4 v xy;G -19 19 20 2 1 30 0 2 9 0.7 d;B 0 -27 0 51 3 41 w
st_basils_cathedral|B 0 -27 0 51 3 39 w;G -17 -17 17 6 1 7 0 2 7 0.6 w;O 0 0 0 7 0.6 g xz
taj_mahal|B 0 -25 0 61 2 45 w;B 0 -27 21 47 2 9 t;B 0 -29 30 7 1 21 v;G -10 -5 14 3 1 10 0 3 11 0.7 t
angkor_wat|G -17 -15 17 9 1 4 0 1 9 0.6 d;B 0 -29 0 65 2 45 t;B 0 -27 26 19 2 13 w
borobudur|B 0 -29 0 65 3 55 t;G -17 -17 22 9 1 4 0 2 3 1 d;B 0 -25 27 9 2 7 w
el_castillo_chichen_itza|G 0 -21 25 1 9 0 4 9 1 3 w;B 0 25 0 21 3 19 t;B 0 -29 0 61 3 57 t
tower_bridge_london|G -22 -8 11 2 4 38 7 2 4 0.7 d;R -19 20 -5 19 20 -5 0.5 b;R -19 20 5 19 20 5 0.5 b;B 0 -12 0 71 2 19 t
golden_gate_bridge|R -22 13 -8 -22 13 8 1 r;R 22 13 -8 22 13 8 1 r;B 0 -8 -7 73 1 1 w;B 0 -8 7 73 1 1 w
millau_viaduct|B 0 6 -7 79 1 1 m;B 0 6 7 79 1 1 m;B -27 -33 0 13 3 17 t;B 0 -33 0 13 3 17 t;B 27 -33 0 13 3 17 t
pont_du_gard|B 0 31 -5 73 3 2 t;B 0 31 5 73 3 2 t;B 0 30 0 71 0.5 7 v;B 0 -27 0 79 3 21 w

drop_spindle|O 0 -5 0 4.5 0.5 w xz;O 0 -1 0 4.5 0.5 a xz;R 1 -1 2 11 17 2 0.3 w
spinning_wheel|R -22 -11 0 4 15 0 0.6 g;R -22 15 0 4 -11 0 0.6 g;R -9 20 0 18 15 0 0.3 w;R -9 -17 0 18 11 0 0.3 w;B 1 -21 11 15 1 1 w
distaff|O 0 8 0 5.5 0.4 r xz;O 0 17 0 7 0.4 a xz;R 4 25 2 9 31 2 0.3 w
hand_carders|G -17 7 -7 7 1 2 0 0.5 5 0.5 m;G 5 -1 7 7 1 2 0 0.5 5 0.5 m;B -11 4 24 3 1 9 w
wool_combs|E -9 -6 3 1.3 1.3 0.5 g;E 10 4 -1 1.3 1.3 0.5 g;G -16 14 1 8 1 2 0 0.4 3 0.4 g
drum_carder|O -5 -3 13 14 0.5 g xy;O 16 -7 13 6 0.5 g xy;B 24 -9 0 11 1 19 w;B 0 -18 -13 33 1 1 w
cotton_gin|G -10 3 14 11 1 2 0 0.4 17 0.5 m;B 0 -7 20 23 1 5 w;B 0 19 -5 23 1 13 a
flax_break|B 0 -6 -8 43 1 1 w;B 0 -6 8 43 1 1 w;E -23 -5 3 2 2 1 g;B 23 23 3 5 1 7 w
scutching_board|G -8 -11 3 9 1 2 0 0.3 23 0.4 w;B 18 4 2 5 23 0.5 g;B 0 -26 0 23 1 13 d
flax_hackle|B 0 -6 -12 25 1 1 g;B 0 -6 12 25 1 1 g;G -10 15 0 6 1 4 0 0.6 3 19 m
niddy_noddy|R -17 24 0 0 -24 -17 0.4 a;R 17 24 0 0 -24 17 0.4 a;O 0 0 0 2 0.4 g xz
yarn_swift|R -24 10 0 0 10 -24 0.5 w;R 0 10 -24 24 10 0 0.5 w;R 24 10 0 0 10 24 0.5 w;R 0 10 24 -24 10 0 0.5 w;C 0 -4 0 3 3 g
yarn_ball_winder|O -8 15 0 4 0.4 w xz;O -8 12 0 4 0.4 a xz;R -8 18 0 18 20 0 0.3 w;B 8 -13 3 3 5 0.7 w
warping_mill|R -19 17 0 0 15 -19 0.4 w;R 0 15 -19 19 13 0 0.4 w;R 19 13 0 0 11 19 0.4 a;R 0 11 19 -19 9 0 0.4 a;B 0 -30 0 27 2 23 t
warping_board|R -17 17 9 7 -17 9 0.3 a;R 7 -17 9 -9 17 9 0.3 a;R -9 17 9 15 -17 9 0.3 w;B 0 23 0 23 1 1 g
loom_shuttle|R -14 4 -2 14 4 -2 0.4 w;R -14 4 2 14 4 2 0.4 w;E -21 0 0 1 1 1 g;R 12 4 0 24 12 0 0.3 a
loom_reed|B 0 15 0 41 1 1 g;B 0 -15 0 41 1 1 g;G -18 0 1 19 1 2 0 0.2 21 0.5 w
heddle_frame|O -20 0 0 1.3 0.4 g xy;O 20 0 0 1.3 0.4 g xy;R -20 0 1 20 0 1 0.3 w
reed_hook|B 0 -17 3 3 11 0.5 w;O 0 -7 0 2 0.4 g xz;R 5 23 0 8 21 0 0.3 g
warping_paddle|G -6 10 3 5 1 3 0 0.3 19 0.3 w;E 0 -22 3 1.3 1.3 0.4 g
tablet_weaving_card|R -8 8 1 -8 27 1 0.3 w;R 8 8 1 8 27 1 0.3 a;B -10 0 1 1 13 0.3 g;B 10 0 1 1 13 0.3 g
lucet|R -6 7 2 6 12 2 0.5 w;R 6 12 2 -6 17 2 0.5 a;R -6 17 2 6 22 2 0.5 w;O 0 -21 2 1.5 0.4 g xy
knitting_needles|O -8 -24 0 1.2 0.3 g xz;O 8 -24 0 1.2 0.3 g xz;R -6 6 0 6 10 0 0.4 w;R 6 10 0 -6 14 0 0.4 a
crochet_hook|B 0 -10 2 2 13 0.5 w;O 0 7 0 1.2 0.3 g xz;R -7 23 0 0 21 0 0.4 w
knitting_dolly|O 0 13 0 9 0.5 g xz;R -5 25 0 5 25 0 0.4 w;R 0 25 -5 0 25 5 0.4 a;E -3 13 7 1 1 0.5 d;E 3 13 7 1 1 0.5 d
circular_knitting_machine|O 0 10 0 17 0.5 g xz;O 0 4 0 17 0.5 w xz;B 0 -13 18 9 5 1 d;G -15 17 0 7 1 5 0 0.3 9 0.3 w
flatbed_knitting_machine|B -12 12 0 13 1 13 g;G -27 4 -3 28 1 2 0 0.3 1 5 w;B 0 -10 10 51 1 1 w;B 0 -26 0 27 2 19 t
floor_loom|G -16 0 5 17 1 2 0 0.3 1 17 a;R -21 15 16 21 15 16 0.5 g;B 0 -23 17 17 1 1 w;B -22 -28 14 5 2 7 d;B 22 -28 14 5 2 7 d
backstrap_loom|G -16 1 0 17 1 2 0 0.3 0.3 35 a;B 0 0 34 17 1 3 w;R -20 2 0 20 2 0 0.4 g
warp_weighted_loom|G -18 8 2 10 1 4 0 0.3 25 0.3 a;E -18 -17 2 0.7 0.7 0.5 g;E 18 -17 2 0.7 0.7 0.5 g;R -21 21 0 21 21 0 0.4 w
rug_tufting_gun|G -9 8 5 6 1 3 0 1 5 0.5 d;B 6 -13 4 3 11 0.7 w;R -2 26 1 -21 8 1 0.3 w;O -27 7 1 3 0.5 g xy
quilting_frame|G -20 4 0 11 1 4 0 0.2 0.3 31 a;B 0 4 -15 41 0.3 0.3 g;B 0 4 15 41 0.3 0.3 g;R -20 4 -15 20 4 15 0.2 r;R -20 4 15 20 4 -15 0.2 r
screw_printing_press|G -11 -13 15 7 3 3.5 3 2 1 2 d;B 0 -6 0 27 1 19 g;O 0 16 0 3 0.5 g xz;B -19 -28 0 8 2 17 d;B 19 -28 0 8 2 17 d
platen_printing_press|O 20 -1 0 14 0.5 g yz;B 0 5 12 19 19 0.6 w;B 0 -25 16 11 1 3 g;R -11 8 0 11 -9 7 0.7 m
cylinder_printing_press|O -2 7 15 12 0.5 g xy;B 0 -8 24 35 1 11 w;B -21 5 15 2 7 1 g;B 21 5 15 2 7 1 g
offset_printing_press|G -18 -10 13 3 1 18 0 11 7 1 d;G -18 13 0 3 1 18 0 10 1 17 g;B -31 -7 0 13 1 17 w
rotary_web_press|R -26 28 15 26 28 15 0.7 g;O 0 24 18 6 0.5 g xy;B 0 -26 0 51 1 21 d;B 0 2 17 27 1 1 w
linotype_machine|G -19 22 -4 9 1 3 0 0.5 15 0.6 w;B -10 -2 21 21 1 1 g;O 22 7 1 7 0.5 g yz;B 12 -13 10 11 5 1 d
monotype_keyboard|B 0 -7 15 37 1 1 g;B -7 25 -5 17 1 0.5 w;R 18 24 -7 18 24 8 0.5 w;O 18 15 -6 8 0.5 g xy
type_case|G -18 2 -9 7 4 6 6 3 1 3 m;B 0 0 19 13 2 3 g;B -24 -5 0 1 1 31 d
composing_stick|G -16 3 1 7 1 3 0 1 1 3 d;E 9 5 3 1 1 0.5 g;B 0 -4 6 39 1 1 g
printing_chase|B -24 3 0 1 1 31 g;B 24 3 0 1 1 31 g;G -12 3 0 9 1 3 0 2 1 11 m
metal_type_sort|B 0 -12 8 9 1 0.4 g;B 0 -6 8 9 1 0.4 g;B 0 12 0 12 1 12 g
galley_tray|B 0 -4 0 43 1 29 d;G -17 3 -7 12 4 3 4 1 1 2 d;B 0 0 17 13 2 1 g
printers_quoin|G -13 3 0 9 1 3 0 0.4 1 7 g;O 0 7 0 2 0.4 g xz;E -6 19 0 1.5 1.5 1.5 d;E 6 19 0 1.5 1.5 1.5 d
inking_balls|O -11 -8 0 8 0.5 g xz;O 11 -8 0 8 0.5 g xz;B -11 9 3 2 11 0.5 w;B 11 9 3 2 11 0.5 w
lithographic_stone|B 0 -10 0 45 1 33 d;R -13 2 0 13 2 0 0.3 a;O 0 2 0 5 0.3 a xz
etching_press|O 26 4 0 14 0.6 g yz;B 0 -13 27 33 1 15 w;C -11 25 0 3 2 g;C 11 25 0 3 2 g
etching_needle|O 0 3 0 3 0.5 g xz;G -2 -21 3 3 1 2 0 0.5 17 0.6 w;R 0 23 0 0 29 0 0.3 g
mezzotint_rocker|B 0 -15 1 21 1 0.6 g;G -10 -20 1 21 1 1 0 0.3 2 0.4 m;B 0 17 3 3 13 0.5 w
engraving_burin|O 0 -10 0 4 0.5 g xz;B 0 11 1 1 17 0.6 g;E 0 -23 0 5 2 5 a
engraving_roulette|G -5 19 1 11 1 1 0 0.3 1 0.5 g;E 0 19 2 1.5 1.5 0.6 g;B 0 -17 3 3 13 0.5 w
drypoint_burnisher|O 0 -1 0 3 0.5 g xz;R -1 18 1 0 27 1 0.3 g;B 0 -13 3 2 15 0.6 w
aquatint_box|B 0 -1 18 25 1 1 g;O 0 0 19 4.5 0.4 g xy;B 0 -22 24 23 1 1 w;B -18 -25 0 3 3 19 d;B 18 -25 0 3 3 19 d
screenprinting_frame|G -18 1 0 19 1 2 0 0.2 0.2 27 w;B 0 2 -17 35 1 1 g;B 0 2 17 35 1 1 g
screenprinting_squeegee|B 0 1 4 39 1 0.7 g;E -14 7 4 1 1 0.5 m;E 14 7 4 1 1 0.5 m
screenprinting_carousel|B -23 12 0 21 0.5 15 v;B 23 12 0 21 0.5 15 v;B 0 12 -23 15 0.5 21 v;B 0 12 23 15 0.5 21 v;O 0 11 0 5 0.5 g xz
plate_exposure_unit|B 0 1 0 35 0.5 23 w;G -17 20 -11 9 1 4 0 0.5 31 0.5 v;B 18 -4 17 1 3 0.5 r
paper_folding_machine|B 0 -9 24 23 1 17 w;B -13 7 -8 15 1 19 w;G -13 -2 14 9 1 3 0 1 1 0.7 g;R 15 -17 -8 15 -23 -8 1 m
saddle_stitcher|O -8 13 0 3 0.5 g yz;O 8 13 0 3 0.5 g yz;B 0 3 0 23 0.5 23 w;B 0 -27 0 29 1 21 d
perfect_binder|B -10 15 0 11 1 15 w;B 13 9 0 13 1 17 g;G -7 -12 17 5 1 3 0 1 3 0.5 w;B -23 -21 0 3 5 19 d
spiral_binding_machine|G -19 0 5 20 1 2 0 0.5 1 3 g;B 0 -2 14 35 0.5 19 w;B 0 26 9 31 1 1 w
foil_stamping_press|B 0 -12 0 25 1 19 w;B 0 5 0 17 1 13 g;B 0 35 11 9 1 0.6 w;O 0 18 -7 3 0.5 g xz
book_sewing_frame|B 0 -13 8 27 1 13 w;R -12 -12 1 0 -10 1 0.3 a;R 0 -10 1 12 -12 1 0.3 a;O -18 23 0 2 0.5 g xz;O 18 23 0 2 0.5 g xz
mouldboard_plough|B 0 6 -2 19 5 7 a;R -22 10 0 -11 6 0 2.3 a;P 1,-19/22,-19/8,1/-1,0 5 m;R -18 15 0 -12 27 0 2.5 r
disc_harrow|B 0 3 0 45 3 21 a;R -17 -7 -11 18 -7 -11 1.8 m;R -17 -7 11 18 -7 11 1.8 m;B 0 2 -15 11 3 13 r
row_crop_cultivator|B 0 8 0 53 3 9 a;B -17 -18 0 11 3 12 m;B -4 -18 0 11 3 12 m;B 10 -18 0 11 3 12 m;B 23 -18 0 11 3 12 m;B 0 9 -17 9 3 9 r
seed_drill|B 0 16 0 39 2 13 r;B 0 8 9 31 5 1 w;O -21 -13 2 5 0.6 g xy;O 21 -13 2 5 0.6 g xy;G -17 -13 1 6 1 7 0 2 5 2 m
broadcast_spreader|O 0 21 0 18 0.6 r xz;C 0 -11 0 13 2 m;R -11 -11 0 11 -11 0 1.4 g;B 0 -18 9 23 2 1 w
rice_transplanter|B -14 14 0 13 1 33 a;G -17 14 -12 1 6 0 5 9 1 1 w;B 7 9 0 11 3 11 r;B 12 18 0 9 3 15 d;O 15 -15 13 4 0.6 g xy
combine_harvester|B -8 16 0 21 5 19 r;B 16 24 0 19 3 23 a;G 25 -8 -18 1 10 0 4 12 2 2 m;B -5 -4 13 23 5 1 w;O -15 -17 14 5 0.7 g xy
reaper_binder|B 0 5 0 25 3 17 r;G 21 7 -12 1 7 0 4 1 1 2 g;B 0 -5 12 19 3 1 w;B -10 -15 -12 4 2 3 g
hay_baler|B -5 11 0 21 3 21 r;B -29 -7 0 17 7 15 w;G -12 0 14 5 1 5 0 1 9 0.5 d;B 11 2 13 7 3 1 w;O -3 -15 16 4 0.5 g xy
hay_rake_machine|O -19 -7 0 11 1 r xy;O -6 -7 0 11 1 r xy;O 7 -7 0 11 1 r xy;O 20 -7 0 11 1 r xy;B 0 3 -11 11 4 17 a
hay_tedder|B 0 7 0 43 3 11 a;O -14 -3 0 9 0.6 r xz;O 14 -3 0 9 0.6 r xz;R 0 7 0 0 13 -25 2 a;B 0 13 -21 7 3 7 w
forage_harvester|B 12 25 0 19 3 23 a;B 0 12 0 21 5 19 r;G 22 -7 -17 1 9 0 4 13 2 2 m;R -10 23 0 -27 29 0 2.5 a;O -15 -17 14 5 0.7 g xy
potato_digger|G -18 0 0 18 1 2 0 1.2 1 23 g;B 0 -7 -13 35 3 3 a;B 0 -7 13 35 3 3 a;P 19,-7/35,-13/19,-13 27 m;O -12 -15 14 4 0.5 g xy
beet_harvester|B -5 16 0 35 3 29 r;B 18 25 0 19 3 25 a;G 31 -2 -12 1 7 0 4 11 2 2 m;B -8 2 15 21 5 1 w;O 16 -17 16 6 0.7 g xy
cotton_picker|B -12 29 0 31 3 29 w;B -12 18 15 27 5 1 r;B 15 23 0 17 3 25 a;G 30 -5 -8 1 5 0 4 7 1 1 m;O -15 -18 16 5 0.7 g xy
corn_picker|B 15 22 0 17 3 23 a;B 0 12 0 23 3 21 r;R 24 -6 -12 37 -11 -12 2.7 a;R 24 -6 0 37 -11 0 2.7 a;R 24 -6 12 37 -11 12 2.7 a;B -7 0 13 13 4 1 w
grain_auger|R -26 -18 0 26 21 0 3.5 a;B -11 -19 0 15 7 13 r;O -14 -25 11 3.5 0.5 g xy;B 0 -1 4 11 3 1 w
bucket_grain_elevator|B 0 0 8 7 57 1 d;G 0 -24 10 1 9 0 6 9 3 4 r;B 0 33 0 19 2 19 a;B 0 -33 0 23 2 19 a;R 0 29 0 17 20 0 2.5 a
threshing_machine|B 0 12 14 35 5 1 r;B 0 -11 20 29 1 7 w;O -15 6 16 10 0.5 g xy;G 21 4 0 1 9 0 2 11 1 1 m;B -17 22 0 15 2 23 a
winnowing_fan|B -10 12 0 21 3 23 a;B 14 -7 11 21 3 1 r;O -10 3 17 7 0.5 g xy;O 12 18 0 12 0.5 g xz;B 0 -19 0 35 3 19 a
rice_huller|B 0 7 0 25 3 21 a;O 0 23 0 16 0.6 r xz;B 0 -5 11 17 5 1 w;B 15 -3 0 11 2 9 m;O -13 -4 14 7 0.5 g xy
corn_sheller|B 0 2 11 15 9 1 a;O 13 4 0 12 0.5 g yz;O 0 25 0 9 0.5 r xz;B 0 -21 0 31 2 25 a;B 24 -7 3 3 7 1 w
feed_chopper|B 0 7 0 27 3 23 a;B 22 5 0 23 1 13 w;O -16 3 0 15 0.5 r yz;B 0 -6 12 19 5 1 w;B -13 -28 -9 5 2 7 d;B 13 -28 9 5 2 7 d
oilseed_expeller|O -9 19 0 13 0.6 r xz;B 0 -1 7 21 4 1 a;B 13 -7 0 17 3 17 r;O 25 0 0 6 0.5 g yz;B 0 -22 0 41 2 21 d
sugarcane_crusher|B 0 15 0 37 3 25 a;O 23 6 0 16 0.5 r yz;B 0 -7 25 25 1 11 w;G -12 8 15 9 1 3 0 0.6 5 0.7 m;B 0 -21 0 35 2 23 d
milking_machine|O -8 8 0 11 0.5 g xz;B 13 -14 10 13 3 1 a;C 17 12 -6 2.4 4 r;C 23 12 0 2.4 4 r;C 17 12 6 2.4 4 r;B -8 -21 0 17 2 17 d
cream_separator|O 0 23 0 17 0.7 g xz;B 0 -11 6 7 11 1 a;E 19 7 0 2 2 2 r;E -17 11 0 2 2 2 r;B 0 -27 0 25 2 21 d
beehive_smoker|O 0 -4 0 9.5 0.6 g xz;O 0 6 0 9.5 0.6 g xz;B -20 -5 0 3 21 13 a;B -21 -5 0 1 15 9 r;O 0 22 0 2.5 0.4 d xz
honey_extractor|O 0 18 0 18 0.6 g xz;O 0 -17 0 18 0.6 g xz;B 0 0 19 21 9 1 a;B 0 0 20 11 2 0.5 w;C 24 -10 0 2 5 r
egg_incubator|B 0 1 16 29 7 1 a;B 0 2 17 15 3 0.5 w;B 0 11 0 39 2 29 g;E 0 17 0 2 1 2 r;B -17 -20 0 5 3 23 d;B 17 -20 0 5 3 23 d
poultry_feeder|O 0 -14 0 20 0.7 r xz;O 0 19 0 8 0.5 g xz;B 0 -2 11 11 5 1 a;B 0 -2 12 5 2 0.5 w
livestock_waterer|B 0 -15 0 33 2 25 a;B 0 12 -8 31 3 7 a;B 0 8 -5 7 3 1 r;B 0 -1 12 23 2 1 g
sheep_shearing_machine|B 0 -9 5 5 19 1 a;B 0 -9 6 2 11 0.6 w;B 0 12 4 15 2 1 g;G -8 24 0 9 1 2 0 0.7 3 3 m
'''
_B03_DETAIL_MAP={key:recipe for key,recipe in (row.split('|',1) for row in _B03_DETAILS.strip().splitlines() if row.strip())}
assert set(_B03_DETAIL_MAP)==_B03_KEYS
_PRE_B03_GEOMETRY=geometry
_B03_MAJOR_REBUILDS={'colosseum','sydney_opera_house','lotus_temple','st_basils_cathedral'}
_B03_POSES={
'b03_landmarks':(0.,-.06),
'b03_weaving':(-.09,-.13),
'b03_printshop':(.04,-.18),
'b03_agriculture':(.04,-.13)}
_SITE_POSES={
'eiffel_tower':(-.02,-.07),'statue_of_liberty':(.06,-.05),'leaning_tower_of_pisa':(0.,-.09),
'colosseum':(.03,-.22),'parthenon':(.02,-.17),'pantheon_rome':(-.03,-.13),
'hagia_sophia':(.025,-.11),'sagrada_familia':(-.025,-.10),'sydney_opera_house':(.02,-.22),
'burj_khalifa':(-.02,-.04),'taipei_101':(.02,-.07),'petronas_towers':(-.01,-.08),
'marina_bay_sands':(.015,-.14),'cn_tower':(-.04,-.06),'space_needle':(.03,-.12),
'gateway_arch':(.015,-.10),'atomium':(.06,-.12),'lotus_temple':(-.02,-.23),
'fallingwater':(.03,-.23),'villa_savoye':(-.02,-.18),'guggenheim_new_york':(.02,-.16),
'brasilia_cathedral':(-.015,-.14),'notre_dame_paris':(.01,-.11),'st_basils_cathedral':(-.02,-.15),
'taj_mahal':(.025,-.16),'angkor_wat':(-.01,-.19),'borobudur':(.03,-.25),
'el_castillo_chichen_itza':(-.02,-.24),'tower_bridge_london':(.015,-.16),
'golden_gate_bridge':(-.015,-.11),'millau_viaduct':(.02,-.15),'pont_du_gard':(-.02,-.12)}

def _sail(builder,pos,width,height,length,angle=0.,color='w'):
    # A tapered curved shell, with a true thin surface and shared smooth normals.
    rows,cols=24,20;points=[]
    ca,sa=math.cos(angle),math.sin(angle)
    for i in range(rows+1):
        u=.008+.992*i/rows
        for j in range(cols+1):
            v=j/cols
            x=width*u*(v-.5)
            y=height*(1-u)+height*.14*math.sin(math.pi*v)*math.sin(math.pi*u)
            z=length*u-length*.35*math.sin(math.pi*v)*math.sin(math.pi*u)
            points.append((pos[0]+ca*x+sa*z,pos[1]+y,pos[2]-sa*x+ca*z))
    points=np.array(points,dtype=float);ix=[]
    for i in range(rows):
        for j in range(cols):
            a=i*(cols+1)+j;b=a+cols+1;ix.extend((a,a+1,b,a+1,b+1,b))
    ix=np.array(ix,dtype='u4');tri=points[ix.reshape(-1,3)];face=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    normals=np.zeros_like(points)
    for k in range(3):np.add.at(normals,ix.reshape(-1,3)[:,k],face)
    normals/=np.maximum(np.linalg.norm(normals,axis=1)[:,None],1e-12)
    builder.add((np.column_stack((points,normals)).astype('f4'),ix),c=color)

def _b03_rebuild(key,color,base_parts):
    if key not in _B03_MAJOR_REBUILDS:return list(base_parts)
    b=_Builder(color)
    if key=='colosseum':
        b.B((0,-23,0),(61,3,47),'t')
        for y in (-20,-7,6,19):
            b.L((0,y,0),[(23,-1),(27,-1),(27,1),(23,1),(23,-1)],'t')
            vv=b.parts[-1][0][0];vv[:,2]*=.74;nn=vv[:,3:];nn[:,2]/=.74;nn/=np.linalg.norm(nn,axis=1)[:,None]
        for level,y in enumerate((-19,-6,7)):
            count=24 if level<2 else 17
            for i in range(count):
                a=math.tau*i/24;bb=math.tau*(i+1)/24
                b.R((26*math.cos(a),y,19.25*math.sin(a)),(26*math.cos(a),y+8,19.25*math.sin(a)),1.,'t')
                arc=[(26*math.cos(a+(bb-a)*u),y+8+3*math.sin(math.pi*u),19.25*math.sin(a+(bb-a)*u)) for u in np.linspace(0,1,10)]
                b.add(b.tube(arc,.75,False,8),c='t')
        return b.parts
    if key=='sydney_opera_house':
        b.B((0,-19,0),(57,6,37),'t')
        for pos,w,h,l,a in (((-16,-16,-11),15,30,18,-.2),((-2,-16,-10),19,40,22,-.08),((14,-16,-9),17,33,18,.12),((-11,-16,9),14,22,16,-.15),((8,-16,10),16,29,18,.15)):
            _sail(b,pos,w,h,l,a,'w')
        return b.parts
    if key=='lotus_temple':
        b.C((0,-21,0),26,3,'w')
        for i in range(9):
            a=i*math.tau/9
            _sail(b,(10*math.sin(a),-19,10*math.cos(a)),15,32,16,a,'w')
        for i in range(9):
            a=(i+.5)*math.tau/9
            _sail(b,(17*math.sin(a),-19,17*math.cos(a)),16,20,12,a,'w')
        return b.parts
    # Replace egg-like roof blobs with actual onion-dome profiles, necks and
    # Orthodox crosses. Distinct colour finishes follow the four towers.
    kept=[part for i,part in enumerate(base_parts) if i not in (2,4,6,8)]
    for p,r,h,c in (((0,9,0),9,25,'g'),((-17,4,0),7,20,'a'),((17,4,0),7,20,'b'),((0,-2,15),7,20,'r')):
        b.L(p,[(0,0),(r*.62,0),(r,6),(r*.9,10),(r*.5,15),(r*.18,18),(0,h)],c)
        b.R((p[0],p[1]+h,p[2]),(p[0],p[1]+h+6,p[2]),.45,'g')
        b.R((p[0]-2,p[1]+h+4,p[2]),(p[0]+2,p[1]+h+4,p[2]),.45,'g')
    return kept+b.parts

def _b03_role_finish(key,role,span,vertices):
    finish,mode=_DESIGNS[key];primary,secondary,trim,dark=map(_linear,_FINISHES[finish])
    if mode=='b03_landmarks':
        if role=='a' and key in ('fallingwater','villa_savoye','gateway_arch','lotus_temple','taj_mahal'):return _linear('#437E5A'),.015,.70
        if role=='a' and key in ('st_basils_cathedral','sagrada_familia'):return _linear('#42A88D'),.025,.36
        if role=='t':return _linear(_SITE_STONE.get(key,'#C3B397')),.03,.60
        if role=='w':return _linear('#EEEDE1'),.02,.37
        if role=='m':return _linear(_SITE_METAL.get(key,'#8198A5')),.62,.26
        if role=='g':return _linear('#CCAE63'),.65,.28
        if role=='v':return _linear('#5793AF'),.14,.13
        if role=='r':return _linear('#C65238'),.03,.48
        if role=='b':return _linear('#3D78AD'),.03,.36
        if role=='d':return _linear('#273E4A'),.015,.65
        return primary,.04,.45
    if role=='d':return _linear('#23323A'),.01,.70
    if role=='v':return _linear('#63ADC3'),.12,.14
    if role=='g':return trim,.37,.32
    if role=='m':
        # Cast frame boxes are enamel-coated. Rollers, needles, blades, discs,
        # thin tines and shafts stay actual machined metal.
        box_like=not _round(vertices)
        if box_like and span.min()>2.5 and span.max()>10:return primary,.035,.45
        if key in ('knitting_needles','crochet_hook','reed_hook'):return primary,.12,.34
        return _linear('#9EAFB8'),.65,.30
    if role=='w':
        if mode=='b03_printshop' and span.min()>2 and span.max()>10:return secondary,.025,.46
        return _linear('#F0E6C8'),.025,.65
    if role=='t':return primary,.02,.48
    if role in ('r','b'):return secondary,.025,.43
    return primary,.025,.45

def _b03_geometry(spec,color,base_parts):
    key=spec.key;raw=_b03_rebuild(key,color,base_parts)
    b=_Builder(color)
    for command in _B03_DETAIL_MAP[key].split(';'):
        a=command.split()
        if a[0]=='P':_tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
        else:_parse(b,command)
    if key=='taj_mahal':
        b.B((-8,-29,30),(7,1,21),'a');b.B((8,-29,30),(7,1,21),'a')
    if key=='sydney_opera_house':b.B((0,-25,-3),(67,1,43),'v')
    raw+=b.parts;out=[]
    roll,pitch=_SITE_POSES.get(key,_B03_POSES[_DESIGNS[key][1]])
    cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch)
    matrix=np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    for (vv,ix),tint,metal,rough in raw:
        vv=vv.copy();span=np.ptp(vv[:,:3],axis=0);role=_role(tint,color)
        # Important 96px contact tools are visibly thick, coloured shafts.
        if key in ('knitting_needles','crochet_hook','reed_hook','etching_needle','engraving_burin','drypoint_burnisher') and span[1]>20 and max(span[0],span[2])<4:
            center=vv[:,:3].mean(0);vv[:,0]=center[0]+(vv[:,0]-center[0])*1.7;vv[:,2]=center[2]+(vv[:,2]-center[2])*1.7
            vv[:,3]/=1.7;vv[:,5]/=1.7;vv[:,3:]/=np.linalg.norm(vv[:,3:],axis=1)[:,None]
        tint,metal,rough=_b03_role_finish(key,role,span,vv)
        vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        out.append(((vv,ix),tint,metal,rough))
    return out

def geometry(spec,color,base_parts):
    return _b03_geometry(spec,color,base_parts) if spec.key in _B03_KEYS else _PRE_B03_GEOMETRY(spec,color,base_parts)

CANDIDATE_REVISION='46.visual.2.b03.complete'

# Second visual pass: independent, full kitchen meshes, authored at widget scale.
# Actual enamel/ceramic/silicone colour occupies the body, not a tiny end cap.
_KITCHEN2=r'''
frying_pan|#E56C44|#333B43|#D7DEE1|-.28,.22|L 0 0 0 0,-7/12,-7/20,-2/20,1/18,1/12,-4/0,-4 a;B 30 -1 0 23 5 8 d;R 18 -2 0 23 -1 0 2 m
saucepan|#38B8AD|#F7EAD0|#C8D3D7|.24,.10|L 0 0 0 0,-12/13,-12/14,10/12,10/11,-9/0,-9 a;B 28 4 0 24 6 9 d;R 12 4 0 18 4 0 2 m;O 0 10 0 13 1 m xz
stockpot|#AD3D59|#E6D6B1|#D2D7D5|-.06,-.12|L 0 0 0 0,-20/16,-20/17,15/14,15/14,-17/0,-17 a;L 0 0 0 0,16/17,16/13,20/0,20 a;E 0 23 0 5 3 4 d;O -20 10 0 5 2 d yz;O 20 10 0 5 2 d yz
wok|#35434D|#D8793A|#B8C8D1|.18,.38|L 0 0 0 0,-11/7,-11/15,-5/23,7/22,8/14,-3/5,-8/0,-8 a;R 22 6 0 33 15 0 3 d;E 35 17 0 5 3 4 t;O -25 7 0 4 1.7 m yz
kettle|#E8BC3F|#334C5C|#CFD8D7|-.12,-.03|L 0 0 0 0,-17/12,-17/16,-8/14,6/8,12/0,12 a;C 0 13 0 9 3 m;E 0 17 0 3 3 3 d;R 12 -7 0 22 0 0 4 a;R 22 0 0 26 13 0 3 a;R -12 4 0 -12 25 0 2.5 d;R -12 25 0 10 25 0 3 d;R 10 25 0 13 4 0 2.5 d
teapot|#3A69B8|#F2E6CC|#CBAB64|.12,.08|E 0 -4 0 16 12 12 a;C 0 9 0 9 2 w;E 0 12 0 3 2 3 g;R 12 -5 0 21 2 0 3 a;R 21 2 0 24 11 0 2 a;O -20 1 0 8 2.2 w xy;C 0 -16 0 10 2 w
coffee_pot|#B14A3E|#242E37|#D1D8D4|.18,-.09|L 0 0 0 0,-22/11,-22/14,-5/8,-1/13,4/11,18/0,22 a;B -18 9 0 5 18 8 d;B -12 18 0 10 5 8 d;B -12 0 0 10 4 8 d;P 10,17/21,11/12,7 7 m;E 0 24 0 3 2 3 d
french_press|#4B9D8D|#243844|#C6D5DB|-.18,.13|L 0 0 0 0,-19/11,-19/11,15/10,15/10,-17/0,-17 v;C 0 -20 0 12 4 a;C 0 16 0 12 3 a;R 0 17 0 0 27 0 1.5 m;E 0 28 0 4 2 4 d;R 12 12 0 20 12 0 2 d;R 20 12 0 20 -10 0 2 d;R 20 -10 0 12 -10 0 2 d;R -8 -17 8 -8 14 8 1 a;R 8 -17 8 8 14 8 1 a
coffee_grinder|#6F4A84|#E0B26E|#C9D7D9|.06,-.12|B 0 -11 0 28 23 24 a;B 0 -12 13 20 11 2 t;E 0 -12 16 2 2 2 g;L 0 0 0 0,2/7,2/15,13/14,15/5,5/0,5 m;R 0 6 0 0 22 0 1.8 m;R 0 22 0 20 22 0 1.5 m;E 20 25 0 4 5 4 t
rolling_pin|#DFA261|#477A94|#C5D5D8|.65,.1|C 0 0 0 7 31 t;C 0 -22 0 3.8 12 a;C 0 22 0 3.8 12 a;O 0 -15 0 7 .8 g xz;O 0 15 0 7 .8 g xz
whisk|#E36A9A|#F3E1CA|#BECBD2|-.38,.1|E 0 -15 0 4.5 12 4 a;R 0 -4 0 0 2 0 2 m;R -7 10 0 0 2 0 1 m;R 7 10 0 0 2 0 1 m;O 0 14 0 8 1 m xy;O 0 14 0 7 1 m yz;R 0 22 0 0 24 0 1 m
ladle|#EE8D3C|#304354|#D6DDE0|.5,.3|E 0 -15 0 12 6 10 a;E 0 -12 0 10 2 8 d;R 0 -9 0 0 10 0 2.3 m;E 0 19 0 4.5 12 3.5 a;O 0 25 3 2 .6 d xy
slotted_spatula|#6D4FA0|#DDE9BD|#D4DEE0|-.5,.12|B 0 -15 0 7 22 6 a;R 0 -3 0 0 6 0 2 m;B -8 17 0 3 21 3 a;B 0 17 0 3 21 3 a;B 8 17 0 3 21 3 a;B 0 6 0 19 3 3 a;B 0 27 0 19 3 3 a
colander|#E65D4B|#F1DEB0|#CFD5D5|.12,.42|L 0 0 0 0,-13/9,-13/21,6/20,7/8,-10/0,-10 a;O 0 7 0 21 1.5 w xz;O -24 5 0 5 2 a xy;O 24 5 0 5 2 a xy;C 0 -15 0 8 3 w
strainer|#41A7AE|#EACD78|#B8C6CE|-.35,.55|O 0 4 0 17 1.6 a xz;R 16 4 0 24 4 0 2 m;B 32 4 0 17 6 7 a;R -16 4 0 0 -9 0 .8 m;R 16 4 0 0 -9 0 .8 m;R 0 4 -16 0 -9 0 .8 m;R 0 4 16 0 -9 0 .8 m;O 0 -3 0 9 .8 m xz
 grater|#D3DCDD|#DD764D|#2B414B|-.08,.1|P -15,-20/15,-20/10,15/-10,15 17 m;B 0 -22 0 32 5 21 a;R -8 16 0 -8 25 0 2 a;R -8 25 0 8 25 0 2 a;R 8 25 0 8 16 0 2 a;G -8 -13 9 4 5 5 5 2 1 1 d
corkscrew|#D6943E|#4A334B|#CFD8DC|.6,.02|E 0 20 0 18 5 5 a;R 0 20 0 0 10 0 2 m;S 0 9 0 4 7 2.7 1 m
can_opener|#2D8AB6|#EDD54B|#C3D0D4|-.3,-.05|E -5 -12 0 4 16 4 a;E 6 -12 0 4 16 4 a;O 0 7 0 7 2 m xy;E 0 7 0 4 4 1 d;R -7 11 0 13 11 0 2 m;E 15 11 0 3 6 3 w
nutcracker_tool|#B7567B|#E2B98B|#C6D5D9|.22,.05|R -2 5 0 -9 -23 0 3 a;R 2 5 0 9 -23 0 3 a;R -2 5 0 -10 22 0 2.5 m;R 2 5 0 10 22 0 2.5 m;G -7 12 0 4 1 4 0 2 3 5 m;E 0 5 2 3 3 1 g
mortar_pestle|#364F58|#C3B8A3|#B8C4C6|-.15,.25|L 0 0 0 0,-19/12,-19/18,6/16,12/12,11/8,-8/0,-8 a;R 0 -5 0 18 28 0 4.5 w;E 19 29 0 5 4 5 w
meat_grinder|#72ADA8|#DE7B4E|#C0CBD0|.15,.08|B 0 0 0 25 19 18 a;L 0 0 0 0,9/6,9/7,18/14,22/13,24/5,15/0,15 m;O -15 0 0 8 2 m yz;R 14 0 0 24 0 0 2 m;R 24 0 0 24 -17 0 2 m;E 24 -20 0 4 6 4 t;B 0 -20 0 6 23 8 a;B 0 -30 0 20 3 12 a
citrus_press|#D84D5A|#F3C959|#CAD5D9|-.12,.07|B 0 -25 0 31 5 26 a;R -9 -22 0 -9 24 0 3 a;R -9 23 0 16 23 0 3 m;R 16 23 0 27 17 0 3 d;L 0 0 0 0,-4/12,-4/15,4/14,5/10,-1/0,-1 m;L 0 0 0 0,1/6,1/0,13 w;R 0 21 0 0 13 0 2 m
food_scale|#F1C649|#3A919C|#D2DADA|.06,.10|B 0 -13 0 34 15 25 a;O 0 -11 13 9 1.3 d xy;E 0 -11 13 8 8 .7 w;R 0 -11 14 4 -6 14 .7 d;C 0 0 0 4 10 m;L 0 0 0 0,4/16,4/19,8/18,9/15,6/0,6 m
pressure_cooker|#6879AA|#C4D9D5|#D3DFDF|-.08,.20|L 0 0 0 0,-16/15,-16/17,10/15,12/13,-13/0,-13 a;C 0 13 0 18 3 m;B 0 17 0 23 5 7 d;B -24 5 0 14 6 8 d;B 24 5 0 14 6 8 d;C -8 19 0 2 5 r
rotary_eggbeater|#4DB1A4|#EFBA56|#CBD5D8|.28,.12|B 0 26 0 20 6 8 a;R -8 24 0 -8 9 0 2 a;R 8 24 0 8 9 0 2 a;O 0 9 0 9 1.7 m xy;R 0 9 0 15 9 0 1.6 m;E 16 9 0 3 4 3 a;R -5 1 0 -5 -12 0 1.3 m;R 5 1 0 5 -12 0 1.3 m;O -5 -20 0 5 1 m xy;O 5 -20 0 5 1 m xy;O -5 -20 0 4 1 m yz;O 5 -20 0 4 1 m yz
pizza_cutter|#E96834|#3E4651|#D4DBDA|-.55,.1|E 0 -16 0 5 13 4 a;R 0 -3 0 0 7 0 2 m;E 0 17 0 13 13 1.7 m;E 0 17 2 3 3 1 d;O 0 17 0 13 .6 m xy
butter_churn|#577A9A|#EDB66A|#CED8DC|.04,-.12|L 0 0 0 0,-22/11,-22/14,-15/12,14/10,18/0,18 t;C 0 19 0 13 3 a;R 0 20 0 0 33 0 2 a;B 0 34 0 19 4 5 a;O 0 -17 0 12 1.4 a xz;O 0 10 0 13 1.4 a xz
cheese_press|#82AB63|#E4B97F|#CBD4D4|-.10,.1|B 0 -26 0 39 5 28 t;B -16 -2 0 5 46 7 a;B 16 -2 0 5 46 7 a;B 0 20 0 37 6 12 a;R 0 30 0 0 -1 0 2.5 m;R -12 30 0 12 30 0 2 t;C 0 -9 0 13 20 w;C 0 1 0 14 3 t;G -11 -17 11 6 1 4 0 1.5 13 1 d
bundt_pan|#D49248|#562F46|#D3D8D8|-.12,.52|L 0 0 0 6,-11/18,-11/23,9/21,11/17,-8/8,-8/5,12/3,12/4,-11 a;O 0 10 0 22 1 m xz
muffin_pan|#526C87|#D3DADB|#DDB975|-.08,.55|B 0 -8 0 47 3 34 a;U -15 -3 -8 6 9 m;U 0 -3 -8 6 9 m;U 15 -3 -8 6 9 m;U -15 -3 8 6 9 m;U 0 -3 8 6 9 m;U 15 -3 8 6 9 m
ice_cube_tray|#55C6B5|#F2E7B2|#D4E0E1|.20,.58|B 0 -6 0 45 4 32 a;B -23 -1 0 3 8 35 a;B 23 -1 0 3 8 35 a;B 0 -1 -17 47 8 3 a;B 0 -1 17 47 8 3 a;B -8 -1 0 2 8 32 a;B 8 -1 0 2 8 32 a;B 0 -1 0 44 8 2 a
 egg_cup|#E36E95|#F4E8CE|#BFCFD3|.18,.15|L 0 0 0 0,-23/12,-23/12,-20/4,-18/4,-5/10,0/13,14/11,15/8,0/0,-5 a;O 0 11 0 12 1 w xz
chopsticks|#833E50|#D8B269|#DBD6C3|.52,.12|R -7 -27 0 -7 28 0 2 a;R 7 -27 0 7 28 0 2 w;O -7 20 0 2.2 .6 g xz;O 7 20 0 2.2 .6 g xz
spoon|#3F94B9|#D4DEE0|#DED6B8|-.55,.18|E 0 17 0 10 13 2.6 m;E 0 19 2 7 9 .7 d;R 0 6 0 0 -6 0 2 m;E 0 -17 0 4 13 3 a
fork|#A05B99|#D6DEDD|#E9C97A|.37,.12|E 0 -16 0 4 13 3 a;R 0 -4 0 0 9 0 2 m;B 0 12 0 16 5 3 m;R -7 12 0 -7 28 0 1.3 m;R -2.3 12 0 -2.3 28 0 1.3 m;R 2.3 12 0 2.3 28 0 1.3 m;R 7 12 0 7 28 0 1.3 m
butter_dish|#56ADA9|#F2E3B7|#CFB66A|.06,.3|B 0 -12 0 41 4 29 a;B 0 -3 0 29 14 20 w;E 0 5 0 15 4 10 w;E 0 11 0 5 3 3 a
 toast_rack|#455C7C|#D7AA65|#CED8DA|-.1,.35|B 0 -17 0 42 5 24 a;H -16 -13 0 10 25 1.5 m;H -8 -13 0 10 25 1.5 m;H 0 -13 0 10 25 1.5 m;H 8 -13 0 10 25 1.5 m;H 16 -13 0 10 25 1.5 m
napkin_holder|#ECBC48|#F1DFD3|#D4DBD6|.12,.13|B 0 -16 0 33 5 23 a;P -14,-13/14,-13/11,17/-11,17 4 a;B 0 -1 9 26 28 2 w;B 0 -1 -9 26 28 2 w
 dish_rack|#C86472|#F1DDAD|#C6D5D7|-.15,.47|B 0 -16 0 45 4 34 a;B 20 -8 0 8 14 32 a;H -17 -13 0 12 21 1.2 m;H -10 -13 0 12 21 1.2 m;H -3 -13 0 12 21 1.2 m;H 4 -13 0 12 21 1.2 m;H 11 -13 0 12 21 1.2 m
cleaver|#B73F43|#D5DCDD|#D9B579|.5,.1|P -15,3/15,3/15,29/-15,29 3 m;E 0 -14 0 4 16 4 a;O -10 24 2 2 .6 d xy
peeler|#9BBB4C|#D6DEDF|#F1D28A|-.35,.12|E 0 -15 0 5 14 4 a;R -10 13 0 -4 -2 0 2 a;R 10 13 0 4 -2 0 2 a;B 0 13 0 23 4 3 m
 garlic_press|#B565A8|#DFDDD0|#C7D2D7|.2,.15|B 0 12 0 18 15 14 a;R -5 4 0 -12 -24 0 3 a;R 5 4 0 12 -24 0 3 m;B 0 20 0 14 3 11 m;G -5 6 8 3 3 5 5 2 2 1 d
potato_masher|#F09A3E|#D1DBDE|#455D6C|-.4,.38|E 0 20 0 5 12 4 a;R 0 8 0 0 -8 0 2 m;O 0 -17 0 15 2 a xz;R -12 -17 -7 12 -17 -7 1.5 m;R -15 -17 0 15 -17 0 1.5 m;R -12 -17 7 12 -17 7 1.5 m
kitchen_tongs|#4BBAB2|#D3DFDD|#E2BA61|.28,.18|R -10 -21 0 0 25 0 2 m;R 10 -21 0 0 25 0 2 m;E -11 -23 0 6 9 3 a;E 11 -23 0 6 9 3 a;O 0 23 0 3 1 m xy
skimmer|#C54862|#D3DDDF|#E2B875|-.6,.42|E 0 -18 0 4 13 3 a;R 0 -5 0 0 4 0 1.7 m;O 0 16 0 13 1.5 m xy;G -8 8 0 5 4 4 5 1 1 1 m
fish_slice|#3C76B2|#D9DEDC|#E6B668|.48,.15|E 0 -17 0 4.5 13 4 a;R 0 -4 0 0 10 0 2 m;B 0 11 0 24 4 3 m;B -10 21 0 3 20 3 m;B -3.3 21 0 3 20 3 m;B 3.3 21 0 3 20 3 m;B 10 21 0 3 20 3 m
pasta_server|#8D5AA7|#CDE1D7|#E8C960|-.38,.18|E 0 -18 0 4.5 12 4 a;R 0 -6 0 0 4 0 2 a;O 0 16 0 11 2 a xy;R -10 16 0 -16 22 0 2 a;R 10 16 0 16 22 0 2 a;R -7 25 0 -9 31 0 2 a;R 7 25 0 9 31 0 2 a
pastry_wheel|#E49850|#D1D8D6|#7F4E6D|.5,.1|E 0 -16 0 5 13 4 a;R 0 -3 0 0 8 0 2 m;E 0 18 0 11 11 1.6 m;O 0 18 0 11 1.2 m xy;E 0 18 2 3 3 1 d
salad_spinner|#77B44F|#D5E9D1|#C7D6DE|-.1,.3|L 0 0 0 0,-19/12,-19/20,9/18,11/10,-16/0,-16 v;C 0 12 0 21 4 a;C 0 17 0 4 6 w;R 0 20 0 14 20 0 2 a;E 14 23 0 4 3 4 a
mandoline_slicer|#DE6843|#D0DCDD|#333F4C|.35,.58|B 0 0 0 25 5 46 a;B 0 4 0 23 2 8 m;B 0 7 14 17 6 10 d;R -10 -2 -15 -10 -19 -15 2 m;R 10 -2 -15 10 -19 -15 2 m
bamboo_steamer|#D2A65A|#456F69|#EBD6A5|.08,.36|L 0 0 0 0,-17/20,-17/20,6/18,6/18,-14/0,-14 t;C 0 8 0 21 4 t;O 0 13 0 5 1.8 a xy;G -17 11 0 12 1 3 0 .8 1 31 w;O 0 -12 0 20 1 a xz;O 0 3 0 20 1 a xz
tagine|#BF5637|#427C86|#EACB8C|-.08,.15|L 0 0 0 0,-22/21,-22/24,-17/22,-13/0,-13 a;L 0 0 0 0,-12/21,-12/7,19/5,23/0,23 a;E 0 26 0 5 3 5 w;O 0 -14 0 22 1.5 w xz;O 0 -3 0 17 .8 b xz;O 0 9 0 11 .8 b xz
samovar|#C09A4E|#46616A|#E0D4B5|.1,.08|L 0 0 0 0,-23/8,-23/9,-17/14,-10/16,6/9,18/0,18 g;C 0 20 0 11 3 g;C 0 -26 0 12 3 g;R 0 22 0 0 30 0 2 g;O -20 4 0 6 2 d xy;O 20 4 0 6 2 d xy;R 13 -10 0 24 -10 0 2 g;R 24 -10 0 24 -3 0 1.5 g
sugar_tongs|#C98D56|#536C79|#D6DCD7|.35,.2|R 0 25 0 -10 -20 0 2 g;R 0 25 0 10 -20 0 2 g;E -11 -23 0 5 6 2 g;E 11 -23 0 5 6 2 g;O 0 23 0 3 1 g xy
'''
_KITCHEN2_MAP={}
for row in _KITCHEN2.strip().splitlines():
    key,main,second,metal,pose,recipe=row.strip().split('|')
    _KITCHEN2_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
assert set(_KITCHEN2_MAP)==set(_GROUPS['kitchen'])
for key,(main,*_) in _KITCHEN2_MAP.items():COLORS[key]=main
_PRE_EXISTING2_GEOMETRY=geometry

def _kitchen2_geometry(spec):
    main,second,metal,pose,recipe=_KITCHEN2_MAP[spec.key];b=_Builder(_linear(main))
    b.colors.update(a=_linear(main),t=_linear(main),w=_linear(second),b=_linear(second),g=_linear(second),m=_linear(metal),d=_linear('#263E49'),v=_linear('#89B6BB'))
    for command in recipe.split(';'):
        a=command.split()
        if a[0]=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
        elif a[0]=='P':_tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
        elif a[0]=='S':
            x,y,z,r,turns,step,thick=map(float,a[1:8]);pts=[(x+r*math.cos(t),y-step*t/math.tau,z+r*math.sin(t)) for t in np.linspace(0,turns*math.tau,int(turns*20))];b.add(b.tube(pts,thick,False,10),c=a[8])
        elif a[0]=='U':
            x,y,z,r,h=map(float,a[1:6]);b.L((x,y,z),[(0,-h/2),(r*.65,-h/2),(r,h/2),(r-1,h/2),(r*.55,-h/2+1),(0,-h/2+1)],a[6])
        elif a[0]=='H':
            x,y,z,w,h,t=map(float,a[1:7]);b.add(b.tube([(x,y,z-w),(x,y+h,z-w),(x,y+h+2,z),(x,y+h,z+w),(x,y,z+w)],t,False,10),c=a[7])
        else:_parse(b,command)
    # True physical grater holes and the nonplanar mesh baskets stay visible at96px.
    if spec.key in ('colander','strainer','skimmer'):
        for a in np.linspace(0,math.tau,16,endpoint=False):
            x,z=12*math.cos(a),12*math.sin(a)
            if spec.key=='colander':b.E((x,-3,z),(1.2,1.1,1.2),'d')
        if spec.key=='strainer':
            for x in (-12,-8,-4,0,4,8,12):
                length=math.sqrt(16**2-x*x);b.R((x,3,-length),(x,3,length),.55,'m');b.R((-length,3,x),(length,3,x),.55,'m')
    if spec.key=='bundt_pan':
        for a in np.linspace(0,math.tau,14,endpoint=False):b.R((17*math.cos(a),-10,17*math.sin(a)),(22*math.cos(a),8,22*math.sin(a)),1.7,'a')
    roll,pitch=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);matrix=np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (vv,ix),tint,mm,rr in b.parts:
        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        mm,rr=(.62,.29) if tint==b.colors['m'] else (.40,.35) if spec.key=='samovar' else (.025,.47)
        out.append(((vv,ix),tint,mm,rr))
    return out

def geometry(spec,color,base_parts):
    return _kitchen2_geometry(spec) if spec.key in _KITCHEN2_MAP else _PRE_EXISTING2_GEOMETRY(spec,color,base_parts)
CANDIDATE_REVISION='46.visual.2.existing.kitchen.complete'

# Third visual pass: full appliance/furniture meshes; no generic-box fallback.
_HOME_ROWS=r'''
toaster|#EA7046|#F3DBA4|#D0DADB|-.08,.2|E 0 0 0 21 15 13 a;B 0 -12 0 36 5 24 d;B -7 13 0 5 2 18 d;B 7 13 0 5 2 18 d;B 22 0 0 4 4 8 w;R 20 -5 0 20 9 0 1 m;E 20 -7 7 3 3 2 d
blender|#468EBC|#E8DBA8|#D2DFDC|.12,.1|L 0 0 0 0,-25/13,-25/14,-17/8,-10/0,-10 a;L 0 0 0 0,-10/8,-10/13,18/12,21/10,20/6,-8/0,-8 v;C 0 22 0 14 3 d;E 0 25 0 5 2 5 d;T 12,16,0/21,15,0/22,0,0/15,-4,0 2.3 w;E 0 -18 13 4 4 2 w;R -8 -4 0 8 -4 0 1 m
stand_mixer|#BE4C66|#F1DDB6|#C8D4D8|.06,.15|E 0 -24 0 22 4 15 a;E -12 -5 0 7 21 8 a;E -1 16 0 22 7 10 a;R 13 10 0 13 -5 0 1.7 m;O 8 -6 0 5 1 m xy;L 7 0 0 0,-20/10,-20/17,-3/15,-2/8,-17/0,-17 m;E -18 15 0 4 4 11 w
microwave|#6478B1|#F5E7C6|#BBCAD2|-.06,.12|B 0 0 0 43 27 27 a;B -6 0 14 28 20 2 d;B -6 0 16 24 15 1 v;B 12 0 17 3 17 3 w;E 18 8 15 3 3 1 w;E 18 -4 15 3 3 1 w;G -15 10 -14 8 1 4 0 2 1 1 d;B 0 -15 0 37 3 23 d
refrigerator|#51AFA2|#F0D89D|#D2DCD9|.04,.10|B 0 0 0 30 55 27 a;B 0 13 15 28 25 2 a;B 0 -14 15 28 25 2 a;B 0 0 16 29 1 1 d;B 9 15 18 3 13 4 w;B 9 -8 18 3 17 4 w;B 0 -28 0 26 3 23 d;G -10 24 16 6 1 4 0 1.5 2 .6 m
washing_machine|#D7B44B|#F3E6C5|#C0D1DB|-.08,.1|B 0 0 0 38 41 30 a;B 0 15 16 35 9 2 w;O 0 -3 17 13 3 d xy;E 0 -3 18 11 11 2 v;O 0 -3 20 10 1 m xy;E 11 15 18 3 3 1 d;B -9 15 18 12 4 1 d;E 12 -3 21 2 5 2 w;B 0 -22 0 31 3 25 d
vacuum_cleaner|#854FA2|#E8BB65|#C7D2D6|.12,.15|E 0 -18 0 18 10 13 a;E -7 -26 10 5 5 3 d;E 9 -26 10 5 5 3 d;E -7 -26 -10 5 5 3 d;E 9 -26 -10 5 5 3 d;T 13,-13,0/25,-1,0/20,24,0/7,28,0/-1,14,0 2.6 d;R -1 14 0 -17 -19 0 2.1 m;B -18 -23 0 25 5 12 a;B 0 -9 0 14 4 8 w
 electric_iron|#DB6B8B|#EEE0BE|#CCD8DB|.20,.15|Q -23,-13/23,-13/19,8/0,24/-19,8 3 m;E 0 2 0 18 9 11 a;T -12,6,0/-10,19,0/10,19,0/15,6,0 3.5 w;E 11 9 0 4 3 4 d;T -12,6,-7/-20,6,-16/-24,-8,-17 1.2 d
sewing_machine|#429995|#F1D9B3|#C7D4D7|.04,.1|B 0 -23 0 44 5 24 w;E 15 -2 0 8 23 9 a;B 0 18 0 38 11 15 a;E -18 10 0 6 11 7 a;R -18 0 0 -18 -18 0 1 m;B -18 -20 0 11 1 12 m;O 24 7 0 9 2.2 w yz;C 13 28 0 3 9 r;G 3 17 8 5 1 3 0 1.4 4 .8 d
 desk_fan|#E7833B|#D2E3DC|#C6D4D9|-.10,.08|E 0 -25 0 17 4 12 a;R 0 -22 0 0 -2 0 3 a;O 0 10 0 19 1.5 a xy;O 0 10 2 16 1 m xy;E 0 10 3 4 4 3 w;F 0 10 0 4 17 5 w;G -16 -2 4 9 1 4 0 .7 25 .7 m
hair_dryer|#59ACA6|#D8B366|#CBD6D9|.45,.15|E 0 12 0 19 8 9 a;R 8 7 0 13 -20 0 4.3 a;B -22 12 0 10 9 13 d;O 18 12 0 7 1.6 m yz;G 21 7 -5 1 6 0 2 .8 .7 2 d;T 14,-24,0/21,-28,0/27,-22,0 1.1 d;B 12 -5 4 3 6 2 w
telephone|#A63D51|#F0D6A3|#C5D3D6|-.08,.12|E 0 -13 0 24 9 17 a;O 0 -4 7 10 1.8 m xz;C 0 -4 7 7 2 d;T -19,6,0/-13,13,0/13,13,0/19,6,0 4 a;E -19 3 0 7 5 8 d;E 19 3 0 7 5 8 d;S 23 3 1 2 8 2.5 .8 d
camera|#D99A43|#334D5B|#CDD7D9|.10,.12|B 0 0 0 39 26 19 a;B -12 0 10 10 24 3 d;B 0 16 0 14 7 12 m;O 3 0 15 12 2 d xy;O 3 0 19 10 2.5 m xy;E 3 0 21 8 8 2 v;B -11 9 11 7 5 2 v;E 14 15 0 4 2 4 d
computer_mouse|#6E62AE|#E6D7B6|#BCCED5|.22,.72|E 0 0 0 14 8 22 a;B 0 6 7 1 3 22 d;E 0 8 8 2 2 5 w;T 0,0,22/1,1,30/12,2,35 1.2 d;E -9 1 4 2 3 7 d
keyboard|#497882|#E6D6AF|#CCD7D9|-.12,.65|B 0 -4 0 54 6 24 a;G -23 1 -8 12 4 4 5 3.2 2 3.5 w;B 0 1 11 23 2 3 d;B 23 1 11 5 2 3 r
monitor|#48546A|#DE9155|#CDD8D8|-.06,.06|B 0 10 0 48 32 6 a;B 0 11 4 43 26 1 v;B 0 -5 4 46 4 2 w;R 0 -6 0 0 -22 0 3 m;E 0 -24 0 16 2 11 a;B -10 11 5 10 20 .4 b;B 8 5 5 20 8 .4 w
printer|#456EAD|#E5E5CD|#BECED3|.08,.18|B 0 -8 0 40 20 30 a;B 0 5 -4 35 8 23 w;B 0 -10 17 29 4 3 d;B 0 -14 26 29 2 22 w;B 0 20 -13 28 26 2 w;B 0 5 -12 30 4 8 d;B 13 8 8 9 4 4 v;G -10 19 -11 4 1 6 0 3 1 .4 d
projector|#B16B51|#F0D9AF|#C7D4D9|-.1,.15|B 0 -15 0 40 18 26 a;O 7 -13 17 10 2.5 d xy;E 7 -13 20 7 7 3 v;B -13 -10 15 8 9 2 d;O -12 13 0 13 2 m xy;O 13 13 0 13 2 m xy;E -12 13 0 3 3 1 d;E 13 13 0 3 3 1 d;R -12 0 0 -9 -7 0 2 m;R 13 0 0 10 -7 0 2 m
radio|#67A8A0|#E5B966|#C5D3D7|.08,.1|B 0 0 0 43 30 18 a;O -10 0 10 11 1.8 d xy;G -17 -7 11 8 1 2 0 .8 15 1 w;B 12 6 10 15 8 2 v;E 12 -6 11 4 4 2 w;T -12,16,0/-12,24,0/12,24,0/12,16,0 2 w;R 15 16 0 24 36 0 .9 m
television|#925968|#D6B578|#C5D5D9|-.06,.05|B 0 0 0 46 35 28 a;E -5 0 16 17 13 3 v;B 18 0 15 7 31 2 w;E 18 9 17 2.5 2.5 2 d;E 18 0 17 2.5 2.5 2 d;G 16 -13 17 3 1 2 0 .7 8 1 d;R -14 -17 0 -18 -25 0 2 t;R 14 -17 0 18 -25 0 2 t;R 0 18 0 -15 34 0 1 m;R 0 18 0 15 34 0 1 m
 game_controller|#6F68BB|#E6C8A3|#CAD8D8|.10,.15|E 0 4 0 21 8 10 a;E -15 -8 0 8 17 8 a;E 15 -8 0 8 17 8 a;B -11 7 10 4 12 2 d;B -11 7 10 12 4 2 d;E 12 11 10 2.3 2.3 1 r;E 17 6 10 2.3 2.3 1 w;E 7 6 10 2.3 2.3 1 w;E 12 1 10 2.3 2.3 1 b;E -5 0 10 3 3 2 d;E 5 0 10 3 3 2 d
flashlight|#E7B53E|#354B57|#D0DADB|-.48,.12|L 0 0 0 0,-29/6,-29/7,-23/7,8/12,18/13,25/0,25 a;C 0 26 0 11 2 m;C 0 27.5 0 9 1 w;B 0 0 7 5 8 2 d;O 0 -20 0 7 1.2 d xz
 table_lamp|#D16E63|#F0D8AD|#C6D5D9|.1,.12|E 0 -26 0 16 3 12 a;R 0 -23 0 0 -6 0 2.6 m;R 0 -6 0 -12 9 0 2.6 a;R -12 9 0 0 22 0 2.6 a;L 3 0 0 0,11/17,11/8,27/0,27 a;C 3 11 0 14 1 w;E 0 -6 0 4 4 3 w;E -12 9 0 4 4 3 w
radiator|#DA8953|#344F60|#C3D1D5|.06,.16|B 0 -17 0 43 4 10 a;B 0 18 0 43 4 10 a;G -18 -1 0 10 1 4 0 3 37 11 a;R -21 -21 0 -21 -28 0 2 d;R 21 -21 0 21 -28 0 2 d;R 23 13 0 30 13 0 2 m;O 30 13 0 4 1 w yz
boiler|#5196B0|#EDD7A7|#C2D1D6|-.05,.08|E 0 0 0 18 26 11 a;B 0 2 11 28 24 3 w;B 0 9 14 15 7 1 v;E 0 -5 14 4 4 1 d;R -8 -25 0 -8 -34 0 2 m;R 8 -25 0 8 -34 0 2 g;G -8 -12 14 5 1 4 0 1 4 .7 d
 air_conditioner|#9A82B1|#E1E4CB|#C8D5D8|.05,.18|E 0 0 0 32 11 11 a;B 0 -7 7 53 6 4 d;G -24 -5 10 13 1 4 0 1 4 .7 w;B 18 2 11 10 4 1 v;B -3 4 11 33 5 1 w
ceiling_fan|#52AAA7|#E8CC8B|#CED8D6|.15,.38|R 0 20 0 0 4 0 3 m;E 0 2 0 7 4 7 a;F 0 1 0 4 32 7 a;E 0 -5 0 5 4 5 w
 dishwasher|#BD5E79|#E6E1CC|#C7D3D7|-.08,.13|B 0 0 0 35 43 30 a;B 0 17 16 33 8 2 w;B 0 12 18 24 3 3 d;B 0 -5 16 32 31 2 a;G -11 17 18 4 1 7 0 3 2 .8 d;B 0 -23 0 30 3 25 d
rice_cooker|#EF9263|#ECDCB8|#C7D4D6|.08,.18|E 0 -4 0 20 18 17 a;E 0 14 0 20 5 17 w;T -8,18,0/-8,24,0/8,24,0/8,18,0 2 d;B 0 -4 17 16 11 3 d;B 0 -2 19 10 5 1 v;E -23 -3 0 4 5 6 d;E 23 -3 0 4 5 6 d;C 0 -22 0 14 2 d
waffle_iron|#52A68C|#E8CB7E|#C3D0D4|-.12,.52|B 0 -7 0 34 9 31 a;B 0 3 -1 34 8 31 a;B 0 11 10 22 5 7 d;B 0 -1 16 25 2 3 m;G -10 1 18 5 1 5 0 3 3 1 w;E 12 6 15 2 2 1 r
sandwich_press|#D2A03D|#475B67|#D1D8D7|.12,.44|E 0 -6 0 23 6 17 a;B 0 3 0 40 7 30 a;B 0 12 14 27 5 7 d;T -13,10,12/-13,14,12/13,14,12/13,10,12 2 d;P -10,1/0,9/10,1 2 m;P -10,-1/0,-9/10,-1 2 m
 electric_kettle|#657ABB|#E6D6A3|#C7D5D7|-.12,.15|L 0 0 0 0,-23/12,-23/17,-13/15,10/7,19/0,19 a;C 0 -25 0 17 3 d;C 0 19 0 8 3 w;T 14,13,0/25,15,0/25,-12,0/15,-15,0 3 d;P -13,8/-24,18/-14,15 7 a;B 0 0 16 5 19 1 v;E 0 -14 16 2 2 1 r
induction_hob|#304E60|#68BDB0|#D2DCD9|-.12,.65|B 0 -3 0 50 6 34 a;O -12 1 0 10 1.2 w xz;O 12 1 0 8 1.2 w xz;B 6 1 13 21 1 3 w;B 19 1 12 3 1 3 r
 electric_hotplate|#E47B45|#E6CF99|#C5D2D7|.08,.5|E 0 -7 0 21 8 18 a;C 0 2 0 14 4 d;O 0 5 0 10 1.1 m xz;O 0 5 0 6 1.1 m xz;E 10 -7 17 4 4 2 w;E -10 -7 17 2 2 1 r
 electric_blanket_controller|#A65C91|#E6D6B3|#BFD3D9|-.35,.15|E 0 0 0 12 23 7 a;B 0 8 7 12 9 2 v;O 0 -7 7 7 1.5 w xy;E 0 -7 8 5 5 1 d;T 0,-24,0/-3,-32,0/7,-37,0 1.4 d;B 10 -37 0 9 6 5 d
 dehumidifier|#5E91B2|#EBDFBE|#C8D7DA|-.05,.15|B 0 0 0 32 44 26 a;B 0 -12 14 27 17 2 v;G -11 12 14 9 1 3 0 1.2 11 1 d;B 0 24 0 20 4 8 w;B -12 -24 0 5 3 12 d;B 12 -24 0 5 3 12 d;E 10 -11 16 2 5 1 w
humidifier|#AE76B0|#D9E6D5|#C1D5DC|.1,.12|E 0 -17 0 21 9 17 a;L 0 0 0 0,-10/14,-10/15,0/10,19/5,25/0,25 v;C 0 24 0 6 3 w;T 0,27,0/4,31,0/2,35,0 1.5 w;B 0 -16 16 10 5 2 w
air_purifier|#4F9F8C|#E8D8A4|#C6D6DA|-.08,.2|L 0 0 0 0,-26/14,-26/16,-19/14,20/12,25/0,25 a;C 0 25 0 12 2 d;O 0 27 0 8 1.6 w xz;G -10 -13 14 8 6 3 4 1 1 1 d
 food_dehydrator|#D39A4E|#D8E1C8|#C1D2D6|.08,.2|C 0 -22 0 20 7 a;C 0 -13 0 19 5 v;C 0 -6 0 19 5 v;C 0 1 0 19 5 v;C 0 8 0 19 5 v;C 0 15 0 20 4 a;O 0 -10 0 19 .9 w xz;O 0 -3 0 19 .9 w xz;O 0 4 0 19 .9 w xz;O 0 11 0 19 .9 w xz;E 0 -23 19 4 3 1 d;E 0 19 0 7 3 4 w
park_bench|#2F8982|#D6A15F|#354D58|-.04,.20|B 0 -2 0 49 4 23 t;B 0 13 -9 50 15 4 a;R -20 -5 -8 -24 -25 -8 2.5 m;R 20 -5 -8 24 -25 -8 2.5 m;R -20 -5 9 -24 -25 9 2.5 m;R 20 -5 9 24 -25 9 2.5 m;T -23,2,8/-23,10,8/-23,10,-8/-23,19,-8 2 a;T 23,2,8/23,10,8/23,10,-8/23,19,-8 2 a;G -21 9 -6 8 1 6 0 1 11 1 w
rocking_chair|#C77650|#E4C391|#526C79|.08,.15|E 0 -3 0 14 4 13 w;P -12,0/-12,29/12,33/12,0 4 a;R -11 -6 -9 -12 -22 -11 2 t;R 11 -6 -9 12 -22 -11 2 t;R -11 -6 9 -12 -22 11 2 t;R 11 -6 9 12 -22 11 2 t;T -12,-16,-25/-12,-24,-14/-12,-27,0/-12,-24,16/-12,-16,25 2.5 a;T 12,-16,-25/12,-24,-14/12,-27,0/12,-24,16/12,-16,25 2.5 a;B -15 8 0 4 4 23 a;B 15 8 0 4 4 23 a
 office_chair|#7054A1|#D7AB71|#C9D6D8|-.08,.1|E 0 -4 0 18 6 16 a;E 0 17 -12 17 22 5 a;B -20 5 0 5 4 23 d;B 20 5 0 5 4 23 d;R -19 -3 0 -19 4 0 2 m;R 19 -3 0 19 4 0 2 m;R 0 -10 0 0 -25 0 3 m;J 0 -25 0 5 19 2 m
stool|#DDB447|#3A7E8D|#CBD5D5|.1,.35|C 0 5 0 18 5 a;R 0 2 0 0 -22 0 4 m;C 0 -24 0 16 3 w;O 0 -14 0 13 1.5 m xz
coat_stand|#496D87|#D5A562|#C9D8DA|.08,.1|R 0 -25 0 0 28 0 3 a;J 0 -19 0 3 17 2 a;T 0,14,0/-13,23,0/-15,29,0 2.5 a;T 0,20,0/13,29,0/15,34,0 2.5 w;T 0,25,0/0,31,14/0,35,15 2.5 a;E 0 29 0 4 4 4 w
coat_hanger|#D78B6B|#F1D8AB|#C6D4D7|-.12,.2|T -28,-11,0/0,6,0/28,-11,0/-28,-11,0 2.5 a;T 0,6,0/0,17,0/5,24,0/11,23,0/13,18,0 1.8 m;R -16 -8 0 16 -8 0 1.7 w
crib|#48A7A1|#F2D5A0|#D2DCD8|.05,.26|B 0 -8 0 48 5 28 w;B 0 -4 0 44 5 24 w;R -24 -25 -14 -24 25 -14 2.5 a;R 24 -25 -14 24 25 -14 2.5 a;R -24 -25 14 -24 25 14 2.5 a;R 24 -25 14 24 25 14 2.5 a;B 0 20 -14 48 4 4 a;B 0 20 14 48 4 4 a;G -20 -2 14 11 1 4 0 1.5 40 1.5 a;G -20 -2 -14 11 1 4 0 1.5 40 1.5 a;E -14 0 0 7 2 10 b
bunk_bed|#4869A3|#E9B165|#CFD7D6|-.06,.22|B 0 -14 0 55 5 28 w;B 0 19 0 55 5 28 w;B 0 -10 0 51 4 26 b;B 0 23 0 51 4 26 b;R -27 -28 -14 -27 34 -14 2 a;R 27 -28 -14 27 34 -14 2 a;R -27 -28 14 -27 34 14 2 a;R 27 -28 14 27 34 14 2 a;B 0 32 14 52 3 3 a;R 12 -28 18 12 30 18 1.5 a;R 24 -28 18 24 30 18 1.5 a;G 18 -22 18 1 7 0 8 13 1.5 2 w
hammock|#E19D4E|#408D91|#D0C3A1|.04,.35|T -31,8,0/-25,-2,0/0,-17,0/25,-2,0/31,8,0 4 a;T -31,8,-10/-25,-2,-10/0,-17,-10/25,-2,-10/31,8,-10 2 w;T -31,8,10/-25,-2,10/0,-17,10/25,-2,10/31,8,10 2 w;R -35 -28 0 -31 20 0 3 t;R 35 -28 0 31 20 0 3 t;R -31 14 0 31 14 0 .5 d;G -22 -5 0 12 1 4 0 1 2 20 a
bed|#9D587A|#EACD9A|#C8D6D7|-.04,.32|B 0 -6 0 57 7 32 t;B 0 0 0 54 8 30 w;E -17 6 0 9 3 14 w;B 8 5 0 31 4 30 a;B -30 7 0 5 33 35 a;R -25 -10 -12 -25 -24 -12 2 t;R -25 -10 12 -25 -24 12 2 t;R 25 -10 -12 25 -24 -12 2 t;R 25 -10 12 25 -24 12 2 t
sofa|#36958B|#E3AD66|#344C58|.04,.15|E 0 -7 0 29 8 17 a;E 0 10 -10 28 17 8 a;E -28 0 0 7 11 17 a;E 28 0 0 7 11 17 a;E -12 0 3 12 5 13 a;E 12 0 3 12 5 13 a;E -17 13 -3 7 7 4 w;R -22 -13 -10 -22 -23 -10 2 t;R 22 -13 -10 22 -23 -10 2 t;R -22 -13 10 -22 -23 10 2 t;R 22 -13 10 22 -23 10 2 t
 table|#E2B05B|#3D6E8B|#C8D5D5|.06,.4|C 0 5 0 29 4 t;R 0 3 0 0 -20 0 5 a;J 0 -21 0 3 22 2.5 a
 desk|#5B82B2|#E1AF70|#CCD7D6|-.04,.28|B 0 8 0 58 5 30 t;B 17 -7 0 20 27 26 a;B 17 0 14 17 9 2 a;B 17 -12 14 17 9 2 a;B 17 0 16 9 1.5 2 m;B 17 -12 16 9 1.5 2 m;R -24 6 -12 -28 -25 -12 2 m;R -24 6 12 -28 -25 12 2 m;B -6 8 -17 26 2 8 w
wardrobe|#A75068|#D8B16A|#CCD7D4|.04,.1|B 0 0 0 38 57 28 a;B -10 0 15 18 53 2 a;B 10 0 15 18 53 2 w;B -4 -2 18 2 13 3 g;B 4 -2 18 2 13 3 g;E 0 30 0 22 3 16 a;R -14 -28 9 -14 -35 9 2 t;R 14 -28 9 14 -35 9 2 t;R -14 -28 -9 -14 -35 -9 2 t;R 14 -28 -9 14 -35 -9 2 t
bookshelf|#63A69D|#E0AE65|#334E59|-.04,.16|B -20 0 0 4 56 20 a;B 20 0 0 4 56 20 a;B 0 0 -9 40 55 2 a;B 0 -27 0 43 3 23 a;B 0 27 0 43 3 23 a;B 0 -9 0 40 3 21 a;B 0 10 0 40 3 21 a;G -15 -17 1 4 1 7 0 5 13 16 t;G -15 0 1 5 1 6 0 4 14 16 w;G -15 18 1 4 1 7 0 5 12 16 b
filing_cabinet|#4D7DAD|#E1C17A|#CCD9D8|.04,.1|B 0 0 0 35 51 27 a;B 0 16 15 31 13 2 w;B 0 0 15 31 13 2 a;B 0 -16 15 31 13 2 w;B 0 15 18 13 2 3 d;B 0 -1 18 13 2 3 d;B 0 -17 18 13 2 3 d;B 0 -28 0 32 5 24 d
 dresser|#B66F4F|#E5C68D|#C9D6D5|-.04,.12|B 0 0 0 47 41 27 t;B 0 22 0 51 4 30 a;B 0 12 15 43 10 2 a;B 0 0 15 43 10 2 w;B 0 -12 15 43 10 2 a;E -12 12 17 2 2 2 g;E 12 12 17 2 2 2 g;E -12 0 17 2 2 2 g;E 12 0 17 2 2 2 g;E -12 -12 17 2 2 2 g;E 12 -12 17 2 2 2 g;B 0 -24 0 40 5 23 t
 lectern|#C48B4B|#3C6E83|#D0D7D4|.04,.16|B 0 -25 0 34 5 25 a;P -10,-23/11,-23/7,17/-5,17 18 t;B 0 20 0 39 4 26 a;B 0 23 12 39 4 3 w;B 0 24 -1 24 1 17 w
 easel|#508B8B|#D7AD6A|#CBD7D7|.08,.13|R -8 27 0 -24 -27 0 2.5 a;R 8 27 0 24 -27 0 2.5 a;R 0 24 -2 0 -27 -21 2.5 t;B 0 -6 3 42 4 8 a;B 0 10 3 33 31 2 w;B 0 28 2 13 4 5 a;E -3 14 5 9 6 1 b;E 5 3 5 8 7 1 r
 drafting_table|#8867A2|#DDBA7D|#C4D3D7|-.06,.42|B 0 12 0 54 4 36 a;B 0 15 0 45 1 28 w;R -20 10 -12 -24 -25 -16 2.5 m;R 20 10 -12 24 -25 -16 2.5 m;R -20 10 12 -24 -25 16 2.5 m;R 20 10 12 24 -25 16 2.5 m;B 0 -15 0 45 3 3 m;B 0 16 15 53 2 4 t
 mannequin|#D48B62|#E9CA91|#486873|.10,.1|E 0 6 0 10 15 6 t;E 0 27 0 6 8 6 w;R -7 14 0 -16 -2 0 3 t;R -16 -2 0 -15 -15 0 2.5 t;R 7 14 0 18 18 0 3 t;R 18 18 0 24 30 0 2.5 t;E 0 -8 0 8 5 6 a;R -5 -10 0 -8 -32 0 3 t;R 5 -10 0 11 -29 0 3 t;E -8 -33 3 4 2 6 a;E 11 -30 3 4 2 6 a
 dress_form|#A34E6F|#E8C990|#BFCFD6|-.06,.12|L 0 0 0 0,-10/13,-10/11,-3/7,6/11,17/6,24/3,25/3,31/0,31 a;R 0 -11 0 0 -29 0 2 m;J 0 -29 0 3 17 2 m;O 0 5 0 8 .7 w xz
chaise_longue|#626EA9|#E7BC78|#CCD7D8|.05,.20|E 0 -9 0 33 7 16 a;E -25 8 0 10 22 15 a;E -19 4 0 8 7 12 w;R -24 -14 -10 -20 -27 -10 2.5 t;R -24 -14 10 -20 -27 10 2.5 t;R 24 -14 -10 28 -25 -10 2.5 t;R 24 -14 10 28 -25 10 2.5 t
ottoman|#D49B3D|#685A82|#CFD9D6|.08,.28|E 0 0 0 23 13 19 a;C 0 -13 0 15 3 w;C 0 -20 0 12 12 w;E -7 10 4 1 1 1 d;E 7 10 -4 1 1 1 d
folding_screen|#447B87|#EDD0A5|#BFCFD5|.04,.10|B -22 0 2 20 51 4 a;B 0 0 -5 20 51 4 a;B 22 0 2 20 51 4 a;B -22 0 5 16 44 1 w;B 0 0 -2 16 44 1 w;B 22 0 5 16 44 1 w;R -28 -20 6 -17 20 6 1 a;R -6 20 -1 6 -20 -1 1 a;R 17 -20 6 28 20 6 1 a
 shoe_cabinet|#668C60|#E3B771|#C7D5D8|-.05,.15|B 0 0 -10 40 47 3 a;B -20 0 0 3 47 23 a;B 20 0 0 3 47 23 a;B 0 -23 0 42 3 25 a;B 0 23 0 42 3 25 a;B 0 11 8 37 18 6 w;B 0 -11 8 37 18 6 w;B 0 17 13 21 2 3 d;B 0 -5 13 21 2 3 d;G -14 8 12 8 1 4 0 2 1 1 d
wine_rack|#A46155|#DEC181|#C2D0D4|.08,.20|B -22 0 0 4 47 26 a;B 22 0 0 4 47 26 a;B 0 -23 0 47 4 29 a;B 0 23 0 47 4 29 a;R -20 -20 0 20 20 0 2 w;R -20 0 0 0 20 0 2 w;R 0 -20 0 20 0 0 2 w;R -20 20 0 20 -20 0 2 w;R -20 0 0 0 -20 0 2 w;R 0 20 0 20 0 0 2 w;O -10 -10 13 4 1 d xy;O 10 10 13 4 1 d xy;O 10 -10 13 4 1 d xy
 display_case|#384F68|#DEB56C|#C6D5D9|-.04,.18|B 0 -24 0 41 7 30 a;B 0 26 0 41 5 30 a;R -19 -20 -13 -19 24 -13 1.5 m;R 19 -20 -13 19 24 -13 1.5 m;R -19 -20 13 -19 24 13 1.5 m;R 19 -20 13 19 24 13 1.5 m;B 0 -7 0 37 1 27 v;B 0 10 0 37 1 27 v;B -19 0 0 1 43 26 v;B 19 0 0 1 43 26 v;E -8 -1 0 4 6 4 w;E 8 17 0 5 5 5 g
folding_cot|#73954D|#DDB46E|#C6D4D8|.08,.36|B 0 1 0 61 3 27 a;R -29 0 -13 29 0 -13 2 m;R -29 0 13 29 0 13 2 m;R -25 0 -13 -11 -25 -13 2 m;R -25 0 13 -11 -25 13 2 m;R 25 0 -13 11 -25 -13 2 m;R 25 0 13 11 -25 13 2 m;R -11 -25 -13 11 -25 -13 2 m;R -11 -25 13 11 -25 13 2 m;B -20 4 0 13 3 23 w
vanity_table|#C17B98|#EDD8A8|#C7D4D8|-.04,.15|B 0 -3 0 47 5 28 a;E 0 23 -11 18 23 2 w;E 0 23 -8 15 20 1 m;B -14 -11 0 15 12 24 a;B 14 -11 0 15 12 24 a;E -14 -11 14 2 2 2 g;E 14 -11 14 2 2 2 g;R -19 -17 -10 -21 -29 -10 2 t;R 19 -17 -10 21 -29 -10 2 t;R -19 -17 10 -21 -29 10 2 t;R 19 -17 10 21 -29 10 2 t
baby_high_chair|#E7A340|#58A9A0|#CBD6D8|.06,.18|E 0 0 0 14 4 13 a;E 0 16 -10 14 18 5 a;B 0 12 14 37 4 16 w;R -10 -3 -9 -18 -33 -14 2.5 t;R 10 -3 -9 18 -33 -14 2.5 t;R -10 -3 9 -18 -33 14 2.5 t;R 10 -3 9 18 -33 14 2.5 t;B 0 -17 16 24 3 9 w;B 0 4 11 4 11 3 d
 music_stand|#815B98|#E7C485|#C4D3D7|-.12,.18|R 0 -27 0 0 6 0 2.5 m;J 0 -20 0 3 19 2 m;B 0 20 0 43 29 3 a;B 0 5 3 43 3 7 a;B -10 19 2 17 23 .6 w;B 10 19 2 17 23 .6 w;G -15 12 3 7 3 5 5 3 .6 .3 d
step_stool|#4A9BAE|#DAB370|#C7D6D8|.1,.28|P -18,-25/18,-25/18,9/4,9/4,-6/-18,-6 24 a;B 11 11 0 17 4 28 w;B -8 -4 0 23 4 28 w;B 0 -25 0 40 3 28 d
 umbrella_stand|#C26B57|#E2BC75|#C4D3D8|-.05,.15|L 0 0 0 0,-25/13,-25/15,-20/17,20/15,23/13,22/11,-21/0,-21 a;O 0 23 0 16 1.2 w xz;G -9 -10 15 5 4 4 7 1.4 3 1 d
'''
_HOME_MAP={}
for row in _HOME_ROWS.strip().splitlines():
    key,main,second,metal,pose,recipe=row.strip().split('|');_HOME_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
assert set(_HOME_MAP)==set(_GROUPS['appliances']+_GROUPS['furniture'])
for key,(main,*_) in _HOME_MAP.items():COLORS[key]=main
_PRE_HOME_GEOMETRY=geometry

def _home_geometry(spec):
    main,second,metal,pose,recipe=_HOME_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),t=_linear(second),w=_linear(second),b=_linear('#73B6C3'),g=_linear('#CCA65B'),m=_linear(metal),d=_linear('#263E49'),v=_linear('#76B0C3'),r=_linear('#D9634D'))
    for command in recipe.split(';'):
        a=command.split();op=a[0]
        if op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
        elif op in ('P','Q'):
            _tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
            if op=='Q':
                vv=b.parts[-1][0][0];matrix=np.array(((1,0,0),(0,0,-1),(0,1,0)));vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
        elif op=='S':
            x,y,z,r,turns,step,thick=map(float,a[1:8]);pts=[(x+r*math.cos(t),y-step*t/math.tau,z+r*math.sin(t)) for t in np.linspace(0,turns*math.tau,int(turns*20))];b.add(b.tube(pts,thick,False,10),c=a[8])
        elif op=='J':
            x,y,z,n,r,t=map(float,a[1:7])
            for angle in np.linspace(0,math.tau,int(n),endpoint=False):
                end=(x+r*math.cos(angle),y-5,z+r*math.sin(angle));b.R((x,y,z),end,t,a[7]);b.E((end[0],end[1]-2,end[2]),(2.5,2.5,2.5),'d')
        elif op=='F':
            x,y,z,n,r,w=map(float,a[1:7]);c=a[7]
            for angle in np.linspace(0,math.tau,int(n),endpoint=False):
                _tool_prism(b,[(3,-2),(r*.8,-w),(r,w*.6),(r*.65,w),(3,2)],1.8,c);vv=b.parts[-1][0][0]
                if spec.key=='ceiling_fan':
                    rot=np.array(((math.cos(angle),0,math.sin(angle)),(0,1,0),(-math.sin(angle),0,math.cos(angle))))@np.array(((1,0,0),(0,0,-1),(0,1,0)))
                else:rot=np.array(((math.cos(angle),-math.sin(angle),0),(math.sin(angle),math.cos(angle),0),(0,0,1)))
                vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
        else:_parse(b,command)
    roll,pitch=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);matrix=np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (vv,ix),tint,mm,rr in b.parts:
        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        mm,rr=(.62,.28) if tint==b.colors['m'] else (.07,.14) if tint==b.colors['v'] else (.025,.50)
        out.append(((vv,ix),tint,mm,rr))
    return out

def geometry(spec,color,base_parts):return _home_geometry(spec) if spec.key in _HOME_MAP else _PRE_HOME_GEOMETRY(spec,color,base_parts)
CANDIDATE_REVISION='46.visual.2.home.complete'

# Transport: longitudinal designs use x for travel, z for width, y up.
# Every row is a full new assembly, with its own chassis/body/working equipment.
_TRANSPORT_ROWS=r'''
bicycle|#37ADA0|#E8B965|#CAD8DB|.06,.24,.1|W -25,25 -12 0 13 2;R -25 -12 0 -12 12 0 2 a;R -12 12 0 0 -12 0 2 a;R 0 -12 0 -25 -12 0 2 a;R -12 12 0 15 12 0 2 a;R 15 12 0 0 -12 0 2 a;R 15 12 0 25 -12 0 2 m;R -12 12 0 -12 19 0 1.5 m;E -13 20 0 8 2 4 d;R 15 12 0 17 22 0 1.5 m;R 17 22 -7 17 22 7 1.7 d;O 0 -12 0 5 1.1 m xy;R -4 -15 2 4 -9 2 1 m
unicycle|#D371A4|#E9C06E|#CAD7D8|-.10,.10,.12|W 0 -10 0 17 3;R -4 -10 -3 -4 16 -3 2 a;R 4 -10 3 4 16 3 2 a;R 0 16 0 0 29 0 2 m;E 0 30 0 11 3 6 a;R -7 -13 0 7 -7 0 1.5 m;B -9 -13 0 6 3 7 d;B 9 -7 0 6 3 7 d
kick_scooter|#E7A53C|#477A96|#C6D4D8|.08,.25,.08|W -24,24 -17 0 7 3;B -2 -13 0 39 4 11 a;R 23 -17 0 14 27 0 2.5 m;R 14 27 -13 14 27 13 2.5 a;R 16 -8 0 23 -17 0 2 a;B -20 -9 0 8 4 9 d
motorcycle|#B74F62|#E7BE75|#C3D1D5|-.06,.25,.08|W -25,25 -13 0 13 4;R -23 -13 0 -13 8 0 2.5 a;R -13 8 0 9 3 0 2.5 a;R 9 3 0 22 -13 0 2.5 a;R -23 -13 0 9 -10 0 2.5 m;E 0 8 0 14 7 8 a;B -17 11 0 17 4 12 d;B 0 -6 0 14 14 13 m;R 14 14 0 25 -13 0 2 m;R 14 14 0 11 22 0 2 m;R 11 22 -9 11 22 9 2 d;E 18 14 0 4 4 5 w;R -18 -15 6 18 -15 6 2.5 m
car|#E4784B|#E9DAB0|#C2D4DB|.03,.34,.06|P -34,-9/34,-9/34,1/21,6/10,18/-13,18/-25,6/-34,3 25 a;P -21,7/-12,16/8,16/17,7 26 v;B -3 18 0 23 2 26 a;W -23,23 -11 14 9 4;B 34 -3 0 3 6 22 m;E 35 3 -8 1 2 4 w;E 35 3 8 1 2 4 w
bus|#318C99|#E9CA7B|#C5D5D8|-.03,.24,.07|P -39,-14/39,-14/39,20/33,25/-34,25/-39,19 26 a;W -27,2,28 -17 15 8 3;G -29 12 14 9 1 7 0 5 13 1 v;G -29 12 -14 9 1 7 0 5 13 1 v;B 39 11 0 1 18 21 v;B 25 -1 14 10 29 1 d;B 0 -9 14 69 3 1 w;B 0 27 0 66 3 21 w
pickup_truck|#6371A9|#E4C075|#C5D3D6|.04,.35,.08|B 0 -12 0 65 5 25 a;P 2,-9/32,-9/32,7/20,24/2,24 24 a;P 5,11/5,21/18,21/27,11 25 v;B -21 -6 0 28 3 23 d;B -21 1 -13 28 16 3 a;B -21 1 13 28 16 3 a;B -36 1 0 3 16 27 a;W -24,23 -15 15 9 4;B 33 -3 0 2 8 23 m
 dump_truck|#DCA438|#9F525C|#C6D3D5|-.04,.32,.1|B 0 -13 0 68 5 28 d;B 24 1 0 21 30 26 a;B 28 9 14 13 14 1 v;B -14 -5 0 46 4 27 w;B -14 8 -15 46 25 3 w;B -14 8 15 46 25 3 w;B -38 8 0 3 25 32 w;B 9 8 0 3 25 32 w;G -32 10 17 5 1 9 0 2 19 2 a;W -27,-11,25 -17 17 10 4
fire_engine|#C74546|#E2CE94|#C9D7D9|.04,.24,.06|B 0 -12 0 73 5 29 d;B 25 1 0 24 32 28 a;B -15 -1 0 45 27 28 a;B 30 9 15 13 15 1 v;G -30 -2 15 4 1 10 0 8 20 1 m;R -35 17 -9 16 17 -9 1.8 m;R -35 17 9 16 17 9 1.8 m;G -31 17 0 11 1 4.5 0 1.4 1 18 m;B 27 20 0 18 4 5 b;O -19 -2 17 8 1.5 d xy;W -26,0,27 -17 17 9 4
ambulance|#E2E0CC|#B9484E|#C9D7D9|-.04,.28,.08|P -34,-14/34,-14/34,8/22,23/-34,23 28 a;B -12 6 15 35 4 1 w;B -12 6 -15 35 4 1 w;B -13 8 16 4 15 1 r;B -13 8 16 15 4 1 r;P 10,9/10,20/21,20/29,9 29 v;B 4 26 0 24 4 8 b;W -23,23 -17 17 9 4
tractor|#4E9B61|#E9BB5D|#C1D1D5|.02,.35,.12|B 1 -5 0 45 6 19 d;E 14 4 0 18 8 10 a;B -13 2 0 19 4 19 a;B -17 21 0 24 3 25 a;R -22 1 -11 -22 20 -11 1.5 m;R -4 1 11 -4 20 11 1.5 m;B -13 8 0 10 3 11 d;R 2 2 0 -2 13 0 1.3 m;O -2 13 0 4 1 d yz;R 18 8 -8 18 24 -8 1.5 d;W -19 -13 13 15 6;W 24 -18 11 9 4
 excavator|#E79B30|#4B6E84|#C2D2D6|-.02,.3,.1|K -3 -23 15 33 8;B -6 -10 0 35 7 28 a;B -16 4 -3 20 25 20 a;B -16 8 8 16 14 1 v;R 1 -5 0 9 22 0 4 a;R 9 22 0 32 8 0 3.5 a;R 32 8 0 35 -13 0 3 a;R 0 0 4 9 20 4 1.5 m;R 12 20 4 31 7 4 1.5 m;P 29,-11/43,-15/39,-25/27,-22 20 d;E 9 22 0 4 4 5 m
bulldozer|#C98D36|#414C59|#C2D2D5|.04,.35,.13|K -4 -22 16 35 9;B -7 -9 0 43 8 28 a;E 10 -1 0 16 8 12 a;R -21 -8 -11 -21 20 -11 2 m;R -21 -8 11 -21 20 11 2 m;R -2 -8 -11 -2 20 -11 2 m;R -2 -8 11 -2 20 11 2 m;B -12 21 0 27 4 28 a;B -12 0 0 13 4 14 d;P 30,-3/38,-5/38,-22/30,-23 43 m;R 0 -16 -16 32 -18 -16 2 a;R 0 -16 16 32 -18 16 2 a
forklift|#DA6A3C|#3C687C|#CCD7D8|-.02,.36,.05|B -5 -10 0 36 10 24 a;E -18 -3 0 9 9 12 a;R -13 -5 -11 -13 21 -11 2 m;R 4 -5 -11 4 21 -11 2 m;R -13 -5 11 -13 21 11 2 m;R 4 -5 11 4 21 11 2 m;B -5 23 0 26 3 27 a;B -7 1 0 12 4 12 d;R 20 -23 -11 20 29 -11 2.5 m;R 20 -23 11 20 29 11 2.5 m;R 26 -22 -9 26 18 -9 2 m;R 26 -22 9 26 18 9 2 m;B 36 -22 -9 22 3 4 m;B 36 -22 9 22 3 4 m;W -17,12 -18 15 8 4
road_roller|#D0AA42|#506E7E|#B9CAD2|-.03,.38,.12|B -4 -10 0 48 7 26 a;B -14 5 0 20 27 23 a;B -14 22 0 27 4 28 a;B -14 8 13 17 14 1 v;W -20 -19 16 10 5;D 22 -17 0 13 36 m;R 12 -9 -20 22 -17 -20 2 a;R 12 -9 20 22 -17 20 2 a
concrete_mixer_truck|#66A3AA|#E3AD53|#C4D4D8|.03,.33,.1|B 0 -14 0 76 6 27 d;B 28 0 0 22 31 26 a;B 29 8 14 18 13 1 v;E -10 5 0 26 15 15 w;O -12 5 0 15 2 a yz;O 3 5 0 13 1.7 a yz;B -32 -2 0 8 4 20 m;R -33 -5 0 -43 -17 0 2 m;W -29,-12,28 -18 17 10 4
steam_locomotive|#A43D48|#D6A75D|#C6D4D7|.04,.28,.07|B 0 -16 0 72 5 27 d;E 11 0 0 25 12 12 d;B -23 1 0 20 32 26 a;B -23 19 0 27 4 31 a;B -23 7 14 13 12 1 v;C 19 20 0 5 15 d;C 1 16 0 6 8 g;D 35 0 0 11 3 a;W -24,-5,14 -19 16 10 3;R -26 -20 19 17 -20 19 1.5 m;P 33,-14/43,-24/27,-24 28 a
tram|#3A928B|#E2C078|#C5D4D8|-.04,.22,.06|P -40,-15/40,-15/40,20/33,25/-33,25/-40,20 25 a;G -30 10 14 9 1 7 0 5 14 1 v;G -30 10 -14 9 1 7 0 5 14 1 v;B 0 -8 14 75 4 1 w;W -27,-12,12,27 -19 15 7 3;R -11 26 0 0 38 0 1.5 m;R 0 38 0 11 26 0 1.5 m;R -9 38 0 9 38 0 1.5 m
cable_car|#8B5B9C|#E8CA88|#C4D5D9|.06,.26,.12|P -21,-18/21,-18/24,-8/19,15/-19,15/-24,-8 27 a;B 0 6 15 34 14 1 v;B 0 6 -15 34 14 1 v;B 0 17 0 49 3 32 w;R 0 19 0 0 35 0 3 m;R -11 36 0 11 36 0 2 m;O -8 38 0 4 1.2 d xy;O 8 38 0 4 1.2 d xy
sailboat|#3C95B0|#EFDBA4|#C6D4D8|.03,.42,.12|H 60 13 12 a;B 0 3 0 37 3 18 t;R -3 1 0 -3 45 0 1.6 m;P -1,43/-1,8/29,8 1 w;P -6,38/-29,7/-6,7 1 a;R -29 7 0 29 7 0 1 t;R -30 3 -11 29 3 -11 .8 m;R -30 3 11 29 3 11 .8 m
canoe|#C7754E|#E0B76D|#CAD7D8|-.04,.55,.16|H 70 11 11 a;B -15 1 0 6 2 17 t;B 15 1 0 6 2 17 t;R -27 5 -17 27 5 17 1.5 t;E 30 5 19 9 1.5 5 t
submarine|#D2A844|#4D7487|#C2D3D7|.08,.30,.12|E 0 -3 0 36 12 13 a;E -3 13 0 9 10 7 a;T -3,20,0/-3,32,0/5,32,0 1.5 m;B -27 -2 0 4 28 3 a;B -27 -2 0 10 3 33 a;O 12 -2 12 3 1 m xy;O 2 -2 13 3 1 m xy;O -8 -2 13 3 1 m xy;F -38 -3 0 4 8 3 m
 tugboat|#A6494C|#F0D9AF|#C5D4D8|-.03,.36,.12|H 62 16 15 a;B -4 8 0 26 17 22 w;B -4 19 0 33 4 29 a;B -4 11 12 20 9 1 v;C -18 21 0 4 18 d;O 25 -3 15 5 2 d xy;O 12 -3 16 5 2 d xy;O -14 -3 16 5 2 d xy;R 11 7 0 11 28 0 1.5 m
 airplane|#E2DDD0|#387EA6|#CAD8DC|.04,.48,-.14|E 0 0 0 39 6 7 a;Q -10,-7/4,-7/-8,-33/-19,-33 2 w;Q -10,7/4,7/-8,33/-19,33 2 w;Q -29,-3/-19,-3/-26,-16/-34,-16 1.5 w;Q -29,3/-19,3/-26,16/-34,16 1.5 w;P -34,2/-28,20/-22,19/-24,2 2 w;E 26 4 0 8 3 5 v;E -2 -6 -17 11 3 3 m;E -2 -6 17 11 3 3 m;G -19 2 7 12 1 4 0 1.5 1 .7 v
helicopter|#D85D45|#E7D7B1|#C5D5D9|-.05,.42,.08|E 10 0 0 19 12 12 a;E 21 2 0 10 9 11 v;R -6 1 0 -38 9 0 3 a;P -39,8/-40,22/-31,21/-32,8 2 w;R 2 10 0 2 22 0 2 m;Q -39,-2/36,-2/36,2/-39,2 1 d;Q -1,-35/3,-35/3,35/-1,35 1 d;R -38 9 -3 -38 9 3 1 m;O -38 9 4 6 1 d xy;T -9,-11,-10/-10,-18,-10/23,-18,-10/29,-12,-10 1.5 m;T -9,-11,10/-10,-18,10/23,-18,10/29,-12,10 1.5 m
glider|#E9CF65|#4A879F|#CBD8DB|-.04,.55,.10|E 0 0 0 39 3.5 4 a;E 21 3 0 9 3 4 v;Q -8,-3/0,-3/-4,-45/-11,-45 1.1 w;Q -8,3/0,3/-4,45/-11,45 1.1 w;Q -30,-2/-24,-2/-26,-17/-32,-17 1 w;Q -30,2/-24,2/-26,17/-32,17 1 w;P -34,1/-29,15/-25,15/-26,1 1.5 a;E 5 -4 0 3 2 2 d
rocket|#E5DECA|#D66C40|#C3D5DA|-.13,.15,.04|L 0 0 0 0,-31/10,-31/10,19/7,30/0,43 a;C 0 -27 0 11 6 w;C 0 -34 0 7 6 d;P 9,-4/22,-29/22,-35/9,-29 3 w;P -9,-4/-22,-29/-22,-35/-9,-29 3 w;B 0 -20 13 3 18 9 w;B 0 8 10 5 12 1 d
space_shuttle|#DEDCCF|#314D62|#C7D4D8|.06,.56,-.1|E 0 0 0 36 6 7 a;Q -27,-5/15,-5/-17,-30/-32,-30 2 a;Q -27,5/15,5/-17,30/-32,30 2 a;P -33,0/-32,23/-22,18/-17,0 3 a;E 24 4 0 7 3 5 v;E -34 -1 -5 4 3 3 d;E -34 -1 5 4 3 3 d;E -35 3 0 4 3 3 d;B 0 6 0 26 1 11 w;B 8 -5 0 24 2 11 d
 satellite|#C6A357|#3D6CA6|#C7D5D9|.12,.30,.10|B 0 0 0 16 20 16 a;B 0 13 0 14 5 14 m;R -35 0 0 35 0 0 1.5 m;B -31 0 0 30 27 2 w;B 31 0 0 30 27 2 w;G -43 -10 2 5 4 6 6 .7 5 .7 d;G 19 -10 2 5 4 6 6 .7 5 .7 d;L 0 0 0 0,16/14,23/13,24/0,18 m;R 0 19 0 0 35 0 1 m;R 0 13 0 13 27 8 1 m
space_station|#D4D9CF|#467EA8|#C4A15D|.08,.48,.10|D 0 0 0 6 43 m;D -15 9 0 5 19 a;D 10 -9 0 5 15 a;R 0 0 -38 0 0 38 1.5 m;B 0 0 -30 38 24 2 w;B 0 0 30 38 24 2 w;B 0 0 -51 38 24 2 w;B 0 0 51 38 24 2 w;R -19 0 0 -19 18 0 1 m;O -19 18 0 5 1.2 a xz;R 20 0 0 29 16 0 1 m;E 30 17 0 4 3 3 a
 anchor|#3A7385|#D4AC62|#C1D2D5|-.17,.15,.1|R 0 -23 0 0 30 0 3 a;O 0 35 0 7 2 a xy;R -20 14 0 20 14 0 2.5 w;T -26,-8,0/-20,-23,0/0,-31,0/20,-23,0/26,-8,0 3 a;P -28,-15/-30,-2/-16,-9 4 a;P 28,-15/30,-2/16,-9 4 a
ship_wheel|#C0834C|#E7C37C|#C7D5D8|.1,.16,.12|O 0 0 0 23 3 a xy;O 0 0 0 17 1.2 w xy;E 0 0 0 6 6 3 m;N 0 0 0 8 31 2 a
propeller|#B99052|#3C6073|#C7D4D7|.15,.35,.12|E 0 0 0 7 7 6 m;F 0 0 0 3 27 10 a
tricycle|#D26996|#E9C364|#C8D5D8|-.04,.34,.1|W 23 -10 0 16 3;W -21 -18 14 8 3;R -21 -15 -14 -21 -15 14 1.8 m;R -21 -10 0 17 -7 0 2.5 a;R 17 -7 0 16 24 0 2 a;R 16 24 -12 16 24 12 2 w;E -12 5 0 11 3 9 a;R 18 -10 -7 27 -10 7 1.2 m;B -12 -8 0 21 4 18 w
 tandem_bicycle|#6570A9|#E6B665|#C7D5D9|.04,.24,.08|W -36,36 -13 0 14 2.5;R -36 -13 0 -25 13 0 2 a;R -25 13 0 -10 -13 0 2 a;R -10 -13 0 -36 -13 0 2 a;R -25 13 0 0 13 0 2 a;R 0 13 0 -10 -13 0 2 a;R 0 13 0 13 -13 0 2 a;R 13 -13 0 -10 -13 0 2 a;R 0 13 0 25 13 0 2 a;R 25 13 0 36 -13 0 2 m;R 25 13 0 13 -13 0 2 a;E -25 19 0 7 2 4 d;E 0 19 0 7 2 4 d;R 25 13 0 26 23 0 1.5 m;R 26 23 -8 26 23 8 1.8 d
recumbent_bicycle|#D7A348|#4A6B84|#C6D4D8|-.03,.40,.12|W -31 -18 0 12 3;W 30 -16 0 15 3;R -31 -18 0 35 -8 0 2.5 a;B -7 -6 0 23 5 13 w;P -20,-6/-16,24/-10,26/-9,-5 13 w;R 28 -15 0 21 11 0 2 m;O 38 0 0 5 1 m xy;R 21 11 -9 21 11 9 2 d;R 0 -8 0 38 0 0 1.5 a
 snowmobile|#4D9EAB|#E9BB62|#C3D3D7|.04,.42,.13|K -13 -20 8 22 7;P -30,-9/26,-9/27,-1/12,9/-22,9 23 a;B -11 12 0 24 6 14 d;P 10,8/11,26/19,23/23,8 2 v;R 17 -6 -12 25 -23 -12 1.7 m;R 17 -6 12 25 -23 12 1.7 m;T 10,-25,-12/35,-25,-12/39,-20,-12 2 w;T 10,-25,12/35,-25,12/39,-20,12 2 w;R 8 12 -10 8 12 10 1.5 d
 snowplow|#DE8936|#D1DACC|#B8CBD4|-.04,.38,.08|B 0 -13 0 61 5 26 d;B -13 3 0 25 31 25 a;B -12 9 14 20 15 1 v;B 15 -2 0 26 18 25 a;W -22,19 -18 16 10 4;P 34,0/40,-2/40,-24/34,-24 48 w;R 22 -12 -18 37 -17 -18 2 m;R 22 -12 18 37 -17 18 2 m;B -13 21 0 19 4 7 r
 garbage_truck|#6CA05B|#E5D5AB|#C3D1D6|.03,.36,.08|B 0 -14 0 75 5 29 d;B 27 2 0 23 32 28 w;B 28 10 15 19 14 1 v;P -37,-10/13,-10/13,20/-26,24/-37,10 31 a;P -40,-10/-32,-10/-32,9/-40,9 28 d;R -35 -9 -17 -20 20 -17 2 m;R -35 -9 17 -20 20 17 2 m;W -28,-9,28 -19 18 10 4
 tanker_truck|#A36C97|#D1D8D2|#BCCFD6|-.03,.34,.1|B 0 -14 0 79 5 29 d;B 29 0 0 23 30 27 a;B 29 9 15 19 13 1 v;E -12 3 0 28 14 14 m;O -26 3 0 13.5 1.5 a yz;O 1 3 0 13.5 1.5 a yz;B -12 19 0 18 3 10 a;R -33 14 0 7 14 0 1 m;W -30,-12,29 -19 18 10 4
 tow_truck|#4B8DAA|#E4BD66|#C0D0D6|.03,.38,.12|B 0 -14 0 73 6 28 d;B 24 0 0 26 30 26 a;B 25 9 14 21 13 1 v;B -16 -7 0 42 10 26 a;R -2 -3 0 -30 25 0 3 w;R -8 1 4 -28 23 4 1.5 m;R -30 25 0 -40 -1 0 .8 m;T -40,-1,0/-40,-7,0/-35,-8,0/-33,-4,0 1.5 m;W -25,23 -19 17 10 4
snowcat|#BA5364|#D8BC74|#C4D3D8|-.03,.42,.14|K -1 -22 18 38 9;P -31,-9/31,-9/31,13/17,24/-29,24 30 a;P 0,6/1,21/15,21/27,9 31 v;B 0 26 0 59 3 33 w;G -28 12 17 4 1 7 0 5 16 1 v;B 0 -9 20 54 4 3 w
rickshaw|#D09743|#A84F69|#C4D3D7|.06,.35,.12|W -10 -17 18 17 3;B -9 -5 0 28 5 29 w;E -20 8 0 5 16 15 a;T -24,5,-17/-22,30,-17/5,30,-17/8,12,-17 2 a;T -24,5,17/-22,30,17/5,30,17/8,12,17 2 a;B -9 30 0 34 4 36 a;R 4 -5 -13 42 5 -13 2 t;R 4 -5 13 42 5 13 2 t;B -6 0 0 19 4 25 a
 dog_sled|#4B8B89|#D1A262|#C7D5D8|-.04,.45,.14|B 0 -10 0 49 4 26 t;B -22 6 0 5 31 27 a;T -30,-25,-15/31,-25,-15/39,-19,-15/41,-10,-15 2.3 a;T -30,-25,15/31,-25,15/39,-19,15/41,-10,15 2.3 a;R -22 -10 -13 -20 -25 -13 2 t;R 23 -10 -13 22 -25 -13 2 t;R -22 -10 13 -20 -25 13 2 t;R 23 -10 13 22 -25 13 2 t;B 2 -4 0 25 8 20 w;T -23,20,-13/-23,24,-13/-23,24,13/-23,20,13 2 a
airship|#D6B16B|#487FA0|#C6D5D9|.03,.32,.09|E 0 8 0 44 16 16 a;B 8 -14 0 26 9 12 w;P -40,8/-31,32/-23,24/-28,8 2 w;Q -39,-3/-27,-21/-22,-18/-25,-3 2 w;Q -39,3/-27,21/-22,18/-25,3 2 w;E 17 -19 -10 6 3 3 d;E 17 -19 10 6 3 3 d;G -14 8 16 7 1 6 0 .7 25 .6 w
'''
_TRANSPORT_MAP={}
for row in _TRANSPORT_ROWS.strip().splitlines():
    key,main,second,metal,pose,recipe=row.strip().split('|');_TRANSPORT_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
assert set(_TRANSPORT_MAP)==set(_GROUPS['vehicles'])
for key,(main,*_) in _TRANSPORT_MAP.items():COLORS[key]=main
_PRE_TRANSPORT_GEOMETRY=geometry

def _transport_boat(b,length,beam,depth,c):
    # Hollow bow/stern loft: outer hull, gunwale, inner hull and floor.
    rings=[]
    for x,f in ((-.5,.025),(-.43,.42),(-.28,.85),(0,1),(.28,.85),(.43,.42),(.5,.025)):
        w=beam*f;th=min(1.2,w*.3)
        yz=[(1,-w),(-depth*.65,-w*.7),(-depth,-w*.2),(-depth,w*.2),(-depth*.65,w*.7),(1,w),(2,w-th),(-depth*.65+th,w*.7-th),(-depth+1.5,0),(-depth*.65+th,-w*.7+th),(2,-w+th)]
        rings.append([(x*length,y,z) for y,z in yz])
    vs=[];ix=[]
    for i in range(len(rings)-1):
        for j in range(len(rings[0])):
            quad=[rings[i][j],rings[i+1][j],rings[i+1][(j+1)%len(rings[0])],rings[i][(j+1)%len(rings[0])]]
            for ids in ((0,1,2),(0,2,3)):
                p=np.array([quad[q] for q in ids]);n=np.cross(p[1]-p[0],p[2]-p[0]);n/=np.linalg.norm(n);start=len(vs);vs.extend([(*q,*n) for q in p]);ix.extend((start,start+1,start+2))
    b.add((np.asarray(vs,dtype='f4'),np.asarray(ix,dtype='u4')),c=c)

def _transport_geometry(spec):
    main,second,metal,pose,recipe=_TRANSPORT_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),t=_linear('#B8834A'),w=_linear(second),b=_linear('#3F7FAA'),g=_linear('#C8A05B'),m=_linear(metal),d=_linear('#233641'),v=_linear('#6EA3B8'),r=_linear('#CD5146'))
    for command in recipe.split(';'):
        a=command.split();op=a[0]
        if op=='W':
            xs=list(map(float,a[1].split(',')));y,z,r,t=map(float,a[2:6]);zs=[-z,z] if z else [0]
            for x in xs:
                for zz in zs:
                    b.O((x,y,zz),r,t,'d','xy');b.O((x,y,zz),r*.65,.8,'m','xy');b.E((x,y,zz),(r*.20,r*.20,t*.8),'m')
                    for angle in np.linspace(0,math.tau,8,endpoint=False):b.R((x,y,zz),(x+r*.65*math.cos(angle),y+r*.65*math.sin(angle),zz),.6,'m')
        elif op=='K':
            x,y,z,length,h=map(float,a[1:6])
            for zz in (-z,z):
                b.B((x,y,zz),(length*1.5,h*1.6,7),'d')
                for xx in np.linspace(x-length*.55,x+length*.55,5):b.O((xx,y,zz+(.4 if zz>0 else -.4)),h*.65,1.3,'m','xy')
                for xx in np.linspace(x-length*.75,x+length*.75,14):b.B((xx,y+h*.8,zz),(2,1.5,9),'m');b.B((xx,y-h*.8,zz),(2,1.5,9),'m')
        elif op=='D':
            x,y,z,r,length=map(float,a[1:6]);b.C((0,0,0),r,length,a[6]);vv=b.parts[-1][0][0];rot=np.array(((0,1,0),(-1,0,0),(0,0,1)));vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='H':_transport_boat(b,*map(float,a[1:4]),a[4])
        elif op in ('P','Q'):
            _tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
            if op=='Q':
                vv=b.parts[-1][0][0];rot=np.array(((1,0,0),(0,0,-1),(0,1,0)));vv[:,:3]=vv[:,:3]@rot.T;vv[:,3:]=vv[:,3:]@rot.T
                if spec.key=='helicopter':vv[:,1]+=22
        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
        elif op in ('N','F'):
            x,y,z,n,r,t=map(float,a[1:7]);c=a[7]
            for angle in np.linspace(0,math.tau,int(n),endpoint=False):
                if op=='N':b.R((x,y,z),(x+r*math.cos(angle),y+r*math.sin(angle),z),t,c)
                else:
                    _tool_prism(b,[(3,-2),(r*.8,-t),(r,t*.6),(r*.65,t),(3,2)],2,c);vv=b.parts[-1][0][0];rot=np.array(((math.cos(angle),-math.sin(angle),0),(math.sin(angle),math.cos(angle),0),(0,0,1)));vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
        else:_parse(b,command)
    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw)
    matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (vv,ix),tint,mm,rr in b.parts:
        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        mm,rr=(.65,.30) if tint==b.colors['m'] else (.08,.14) if tint==b.colors['v'] else (.025,.48)
        out.append(((vv,ix),tint,mm,rr))
    return out

def geometry(spec,color,base_parts):return _transport_geometry(spec) if spec.key in _TRANSPORT_MAP else _PRE_TRANSPORT_GEOMETRY(spec,color,base_parts)
CANDIDATE_REVISION='46.visual.2.transport.complete'

# Laboratory pass: dedicated hollow vessels, articulated stands and optical paths.
_LAB_ROWS=r'''
telescope|#4D78A8|#E2BD73|#C4D5DB|.12,.20,.05|D 3 12 0 7 54 a;D 31 12 0 9 5 d;D -27 12 0 4 9 m;D -32 12 0 3 5 d;O 34 12 0 7 1.2 v yz;R 0 4 0 0 -9 0 4 m;R 0 -9 0 -23 -32 -14 2.5 w;R 0 -9 0 22 -32 -14 2.5 w;R 0 -9 0 2 -32 21 2.5 w;D -3 23 -8 2.5 20 d;R -8 16 0 -8 23 -8 1.5 m
microscope|#44A3A2|#E8CC85|#C3D3D7|-.10,.20,.06|E 0 -25 0 22 4 15 a;T 10,-22,-2/19,-7,-2/17,16,-2/5,27,-2 5 a;B -4 -4 3 31 4 24 d;R 6 23 0 -7 32 0 4 d;R -7 32 0 -14 37 0 3 m;E -15 38 0 4 3 4 d;R 5 19 0 0 6 0 2.5 m;R 9 18 -5 7 6 -5 2 m;E 20 1 5 6 6 3 w;E 20 1 -5 6 6 3 w;E -3 -17 0 8 4 6 w;B -7 -1 6 13 1 7 v
balance_scale|#B58646|#467A88|#C7D5D9|.04,.30,.08|E 0 -28 0 23 4 15 w;R 0 -24 0 0 26 0 3 a;R -26 20 0 26 20 0 2 m;E 0 20 0 4 4 4 a;R -24 20 0 -24 -1 0 1 m;R 24 20 0 24 -1 0 1 m;L -24 0 0 0,-6/12,-6/15,-1/14,0/10,-4/0,-4 m;L 24 0 0 0,-6/12,-6/15,-1/14,0/10,-4/0,-4 m;R 0 20 3 0 0 3 .8 d
 erlenmeyer_flask|#76B7BD|#347CB2|#C3D6DB|-.10,.20,.08|L 0 0 0 0,-26/19,-26/20,-21/6,13/6,30/4.5,30/4.5,13/17,-21/17,-23/0,-23 a;O 0 30 0 5.5 1.2 m xz;C 0 -20 0 15 4 w;G 12 -16 15 1 5 0 5 4 .8 .8 d;B 0 -7 18 12 8 .6 w
round_bottom_flask|#B29FC6|#80548E|#C3D6DB|.12,.22,-.08|L 0 0 0 0,-27/8,-25/14,-18/17,-10/16,0/12,8/5,12/5,31/3.5,31/3.5,12/10,8/14,0/15,-10/12,-18/6,-23/0,-24 a;O 0 31 0 4.5 1.2 m xz;L 0 0 0 0,-23/7,-22/12,-16/13,-10/0,-10 w;O 0 -25 0 9 1.5 d xz
 beaker|#67ADB7|#D89043|#C3D7DC|.08,.42,.06|L 0 0 0 0,-24/18,-24/18,23/16,23/16,-21/0,-21 a;O 0 23 0 17 1.2 m xz;T 12,23,12/19,25,10/23,22,8 1.5 a;C 0 -16 0 15 8 w;G 10 -16 15 1 7 0 5 6 1 .8 d
 graduated_cylinder|#81AFB6|#4D8C76|#C8D8DD|-.15,.12,.08|C 0 -31 0 15 4 w;L 0 0 0 0,-28/8,-28/8,30/6.5,30/6.5,-25/0,-25 a;O 0 30 0 7.5 1.1 m xz;C 0 -17 0 5.5 17 w;G 8 -21 0 1 10 0 5 5 1 1 d
 test_tube_rack|#D58D45|#5E9DA7|#C7D8DD|-.05,.30,.08|B 0 -22 0 55 4 22 a;B 0 1 0 55 4 22 a;R -25 -20 -8 -25 12 -8 2 a;R 25 -20 -8 25 12 -8 2 a;V -20 -2 0 4 40 v;V -10 -2 0 4 40 v;V 0 -2 0 4 40 v;V 10 -2 0 4 40 v;V 20 -2 0 4 40 v;C -20 -14 0 3 10 r;C -10 -14 0 3 10 w;C 0 -14 0 3 10 b;C 10 -14 0 3 10 r;C 20 -14 0 3 10 w
 retort_stand|#5084AA|#E0B765|#C5D5DA|-.06,.24,.08|B 0 -29 0 43 5 28 a;R -15 -26 -2 -15 36 -2 2 m;R -15 13 -2 14 13 -2 2 m;B -15 13 -2 7 8 8 w;O 14 13 0 11 1.7 m xz;R -15 -5 0 13 -5 0 1.7 m;T 10,-5,-6/18,-5,-6/20,-5,0/18,-5,6/10,-5,6 1.8 w;E -13 13 5 3 3 2 d
bunsen_burner|#6D7AA2|#D7AC5F|#C5D5DB|-.12,.18,.06|C 0 -28 0 15 5 a;L 0 0 0 0,-25/5,-25/5,17/3.5,17/3.5,-22/0,-22 m;O 0 -12 0 6 1.4 w xz;R 0 -20 0 15 -20 0 2.3 m;T 15,-20,0/25,-21,0/28,-29,0 2 d;E 0 25 0 4 9 4 b;E 0 21 0 2 4 2 w
funnel|#78AEB7|#CBAE6A|#C9D8DA|.35,.30,.06|L 0 0 0 1.5,-32/3,-32/3,-6/23,24/21,26/1.5,-5 a;O 0 25 0 22 1.2 m xz;O 0 -3 0 4 1.2 w xz
pipette|#679AA7|#B4548B|#C6D7DB|-.52,.18,.10|L 0 0 0 0,-37/1.5,-27/1.5,-8/4,-1/4,8/1.5,13/1.5,28/0,28 a;E 0 32 0 6 10 5 w;R 0 -27 0 0 8 0 .7 b;G 3 14 0 1 5 0 3 4 .8 .8 d
 centrifuge|#5E89AF|#E4BF73|#C5D5DA|-.08,.42,.08|L 0 0 0 0,-24/24,-24/26,-13/24,5/0,5 a;C 0 6 0 22 3 d;C 0 8 0 5 5 m;V -13 8 -6 3.5 15 v;V 13 8 6 3.5 15 v;V -6 8 13 3.5 15 v;V 6 8 -13 3.5 15 v;O 0 13 0 24 2 w xz;B 0 -10 25 18 8 2 w;E 15 -12 24 3 3 2 d
 petri_dish|#85B8BA|#D2A75C|#C4D7DD|.12,.65,.06|L 0 0 0 0,-9/27,-9/27,1/25,1/25,-7/0,-7 a;C 0 -5 0 23 2 w;L 9 0 -7 0,8/28,8/28,15/26,15/26,10/0,10 v;E 7 -3 2 4 1 5 w;E -8 -3 -8 5 1 3 b;E -9 -3 10 2 1 2 r
 desiccator|#8CB9BA|#DDD8B2|#C2D5DA|.06,.30,.08|L 0 0 0 0,-27/19,-27/19,3/17,3/17,-24/0,-24 a;L 8 0 -6 0,12/24,12/21,18/18,30/0,34/0,32/16,29/19,17/22,14/0,14 a;O 0 3 0 20 1.6 d xz;E 8 38 -6 5 4 5 w;C 0 -2 0 16 2 m;G -10 -1 12 6 1 4 0 1 1 1 d
 distillation_apparatus|#6FA9B8|#DB9A4E|#C2D5DC|.08,.32,.08|L -25 0 0 0,-11/11,-11/15,-1/11,10/4,13/4,30/2.5,30/2.5,14/9,9/12,0/9,-8/0,-9 a;R -25 15 0 21 -7 0 3.7 a;R -20 15 0 19 -3 0 1.3 b;R -8 12 0 -8 21 4 1.5 a;R 12 2 0 12 -9 -4 1.5 a;L 29 0 0 0,-31/10,-31/14,-25/5,-10/5,-4/3.5,-4/3.5,-11/11,-25/8,-28/0,-28 v;B -25 -23 0 25 6 24 w;R -42 -27 0 -42 29 0 1.8 m;R -42 5 0 -23 5 0 1.4 m
anemometer|#5F9CAA|#E0B965|#C3D5DB|.04,.18,.08|B 0 -29 0 30 4 21 a;R 0 -27 0 0 24 0 2 m;R 0 21 0 25 21 0 1.8 m;R 0 21 0 -13 21 22 1.8 m;R 0 21 0 -13 21 -22 1.8 m;A 25 21 0 0 w;A -13 21 22 2.094395 w;A -13 21 -22 4.18879 w;E 0 24 0 4 4 4 a
rain_gauge|#8EBAB8|#3E8096|#C5D7DC|-.10,.18,.08|C 0 -31 0 17 4 w;L 0 0 0 0,-28/11,-28/11,22/9,22/9,-25/0,-25 a;L 0 0 0 0,22/11,22/20,32/18,34/8,25/0,25 m;C 0 -18 0 8 15 b;G 11 -20 0 1 8 0 5 5 .8 1 d
barometer|#A55F78|#E5C78C|#C5D6DB|-.08,.10,.06|P -16,-30/16,-30/16,26/0,36/-16,26 9 a;E 0 -10 6 13 13 2 w;O 0 -10 7 13 1.2 m xy;R 0 -10 8 7 -3 8 .9 d;B 0 15 6 8 25 2 w;R 0 3 8 0 27 8 1.5 r;G 6 5 8 1 6 0 4 4 .7 .5 d
sextant|#C19A51|#447A89|#C6D5D9|-.16,.18,.10|T 0,31,0/-30,-20,0/0,-31,0/30,-20,0/0,31,0 2.5 a;R 0 31 0 18 -26 0 2 m;R -24 -13 0 20 -13 0 3 d;D 0 4 0 3 24 m;B 0 22 0 11 7 6 v;O 0 0 0 9 1.8 d xy;E 0 31 0 4 4 4 w
surveying_theodolite|#D0993D|#3A758F|#C6D5DA|-.06,.20,.08|R 0 -4 0 -23 -35 -14 2.5 w;R 0 -4 0 23 -35 -14 2.5 w;R 0 -4 0 0 -35 22 2.5 w;C 0 -5 0 13 5 a;B -12 10 0 6 24 11 a;B 12 10 0 6 24 11 a;D 0 18 0 6 38 w;D 23 18 0 7 6 d;E 0 2 8 7 7 2 m;O 0 2 11 7 1 d xy;R 0 2 12 4 6 12 .7 d
volumetric_flask|#79B5B7|#5E8FB0|#C2D6DB|.16,.20,.06|L 0 0 0 0,-28/9,-28/15,-22/17,-12/14,-3/4,5/4,31/3,31/3,5/11,-3/14,-12/12,-21/6,-25/0,-25 a;C 0 34 0 5 6 w;O 0 17 0 4.2 .8 d xz;L 0 0 0 0,-24/8,-24/13,-18/13,-10/0,-10 b
separatory_funnel|#93B6AD|#D59645|#C5D7DD|-.22,.20,.08|L 0 0 0 0,-12/6,-6/13,8/12,21/5,28/4,32/0,32 a;L 0 0 0 0,-10/5,-6/10,7/0,7 w;R 0 -11 0 0 -34 0 2 a;B 0 -16 0 17 4 5 b;E 8 -16 0 3 3 3 d;C 0 35 0 6 5 w
burette|#74AEB6|#567D9B|#C5D7DC|-.32,.15,.08|L 0 0 0 0,-17/4,-17/4,38/2.8,38/2.8,-15/0,-15 a;R 0 -18 0 0 -35 0 1.2 a;B 0 -21 0 17 4 5 w;R 8 -21 0 13 -17 0 1.5 d;G 5 -12 0 1 10 0 5 5 .9 .9 d;R -14 -32 0 -14 36 0 1.7 m;R -14 12 0 -1 12 0 1.5 w;B -14 -33 0 31 4 21 w
wash_bottle|#E0D7B4|#4D9CA7|#C5D7DC|.12,.10,.06|L 0 0 0 0,-28/13,-28/14,-22/14,4/8,12/0,12 a;C 0 15 0 9 5 w;T 0,18,0/0,34,0/19,40,0/27,32,0 2 a;B 0 -8 14 17 16 1 w;R -5 1 15 6 1 15 .8 d
buchner_funnel|#ECE1C4|#5C9EAA|#C6D5D9|-.08,.50,.08|L 0 0 0 1.5,-33/3,-33/3,-8/16,-1/16,25/14,25/14,2/0,2 a;O 0 25 0 15 1 w xz;C 0 3 0 13 1 a;G -9 4 -9 7 7 3 3 1 1 1 d
kipp_apparatus|#8AB8B4|#D2AB5F|#C3D6DC|.04,.18,.08|L 0 0 0 0,-31/11,-31/16,-24/15,-10/7,-4/0,-4 a;L 0 0 0 0,-7/10,-7/14,3/11,14/5,18/0,18 a;L 0 0 0 0,14/8,14/12,22/10,31/4,35/0,35 a;R 0 -23 0 0 31 0 2 w;R 12 4 0 29 4 0 2 a;B 24 8 0 7 3 4 b;C 0 -33 0 13 3 d;E -5 -19 8 3 3 3 w;E 5 -19 8 3 3 3 w
reagent_bottle|#AC793F|#E6D9AF|#C1D4DB|-.12,.16,.08|L 0 0 0 0,-28/14,-28/14,8/7,17/6,29/4.5,29/4.5,17/11,8/11,-25/0,-25 a;C 0 32 0 8 7 d;B 0 -6 15 19 20 1 w;B 0 -4 16 12 2 1 d;B 0 -10 16 14 2 1 d;O 0 18 0 6.5 1 m xz
laboratory_spatula|#648EA9|#E0C076|#C7D6DA|-.62,.18,.06|R 0 -10 0 0 16 0 2.3 a;P -5,14/5,14/7,35/-7,35 2 m;E 0 -24 0 7 11 2.2 m;E 0 -23 2 5 8 .8 d;O 0 4 0 3 .7 w xz
crucible_tongs|#9D648E|#E3B66A|#C4D3D7|-.45,.18,.08|O -11 -24 0 8 2.2 a xy;O 11 -24 0 8 2.2 a xy;R -11 -16 0 9 17 0 2 m;R 11 -16 0 -9 17 0 2 m;T -9,17,0/-14,27,0/-11,34,0 2.2 m;T 9,17,0/14,27,0/11,34,0 2.2 m;E 0 1 2 3 3 1 w
crucible|#E5D5AE|#985F6F|#C4D4D8|.08,.48,.06|L 0 0 0 0,-21/10,-21/18,13/16,15/9,-18/0,-18 a;L 9 0 -8 0,18/19,18/15,24/0,24 a;E 9 28 -8 4 3 4 w;O 0 14 0 17 .8 w xz
muffle_furnace|#6482A6|#E0D1A4|#C1D2D7|-.08,.20,.08|B 0 0 0 45 43 35 a;B -2 5 19 33 29 4 w;B -2 5 22 23 20 2 d;B -2 5 24 17 14 1 r;B 0 -14 19 31 7 2 d;B -8 -14 21 13 4 1 v;E 13 -14 21 3 3 1 w;R 14 -3 24 14 13 24 2 m;B 0 -24 0 38 4 28 d
spectrophotometer|#539A9B|#D9CBA0|#C2D3DA|-.06,.42,.08|P -30,-18/30,-18/30,3/7,13/-30,13 32 a;B -14 15 0 23 3 27 d;B -14 17 0 18 2 23 w;B 18 9 0 18 3 18 d;B 18 11 0 14 1 11 v;G 11 9 12 4 1 4 0 2 1 2 w;B 0 -16 17 49 4 1 d
refractometer|#3C627C|#D6B66C|#C3D4DB|-.52,.22,.08|L 0 0 0 0,-36/7,-36/8,-29/6,-12/6,10/0,10 a;O 0 -30 0 8 1 m xz;B 0 20 0 17 22 13 m;B 0 22 8 13 16 2 v;B 0 33 0 17 3 14 d;C 0 5 0 7 6 d;G -5 -22 7 4 1 3.2 0 1 13 1 w
thermometer|#E3D5B0|#CD5759|#C5D7DA|-.32,.14,.06|B 0 0 0 15 70 5 a;R 0 -29 3 0 30 3 2 v;R 0 -28 5 0 15 5 .9 w;E 0 -30 4 4 5 2 w;G 5 -24 4 1 11 0 5 4 .9 .6 d;O 0 32 0 3 1 m xy
'''
_LAB_MAP={}
for row in _LAB_ROWS.strip().splitlines():
    key,main,second,metal,pose,recipe=row.strip().split('|');_LAB_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
assert set(_LAB_MAP)==set(_GROUPS['laboratory'])
for key,(main,*_) in _LAB_MAP.items():COLORS[key]=main
_PRE_LAB_GEOMETRY=geometry

def _lab_geometry(spec):
    main,second,metal,pose,recipe=_LAB_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),t=_linear('#B98B57'),w=_linear(second),b=_linear('#3B82AD'),g=_linear('#C8A05B'),m=_linear(metal),d=_linear('#294452'),v=_linear('#85B7C2'),r=_linear('#D36560'))
    for command in recipe.split(';'):
        a=command.split();op=a[0]
        if op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
        elif op=='A':
            x,y,z,angle=map(float,a[1:5]);b.L((0,0,0),[(0,-4),(4,-3),(7,0),(6.2,.5),(3.5,-2.1),(0,-3)],a[5]);vv=b.parts[-1][0][0];rot=np.array(((math.cos(angle),0,math.sin(angle)),(0,1,0),(-math.sin(angle),0,math.cos(angle))))@np.array(((1,0,0),(0,0,-1),(0,1,0)));vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='V':
            x,y,z,r,h=map(float,a[1:6]);b.L((x,y,z),[(0,-h/2),(r*.65,-h/2),(r,-h/2+r),(r,h/2),(r-.8,h/2),(r-.8,-h/2+r),(0,-h/2+.8)],a[6])
        elif op=='D':
            x,y,z,r,length=map(float,a[1:6]);b.C((0,0,0),r,length,a[6]);vv=b.parts[-1][0][0];rot=np.array(((0,1,0),(-1,0,0),(0,0,1)));vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='P':_tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
        else:_parse(b,command)
    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (vv,ix),tint,mm,rr in b.parts:
        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        mm,rr=(.63,.28) if tint==b.colors['m'] else (.08,.16) if tint==b.colors['v'] else (.025,.46)
        out.append(((vv,ix),tint,mm,rr))
    return out

def geometry(spec,color,base_parts):return _lab_geometry(spec) if spec.key in _LAB_MAP else _PRE_LAB_GEOMETRY(spec,color,base_parts)
CANDIDATE_REVISION='46.visual.2.laboratory.complete'

# Personal/carrying objects: full physical constructions at small widget scale.
_ACCESSORY_ROWS=r'''
suitcase|#4C81AA|#E3B263|#C9D5D8|-.12,.24,.1|B 0 -1 0 38 52 22 a;B 0 -1 12 32 45 2 a;T -9,26,0/-9,35,0/9,35,0/9,26,0 2.5 d;G -13 0 13 6 1 5 0 2 39 1 w;B -20 -1 0 2 47 20 d;E -14 -30 0 4 4 3 d;E 14 -30 0 4 4 3 d;B 19 1 0 3 10 7 d;B 0 26 0 26 2 18 w
backpack|#D18540|#3D8294|#C8D6D9|.08,.26,-.12|E 0 -2 0 20 28 13 a;E 0 23 0 18 7 12 a;B 0 -10 14 28 21 6 w;T -11,20,-9/-15,14,-20/-15,-16,-20/-10,-23,-8 3 d;T 11,20,-9/15,14,-20/15,-16,-20/10,-23,-8 3 d;T -6,26,0/-6,34,0/6,34,0/6,26,0 2 a;B -17 -6 6 7 19 8 d;B 17 -6 6 7 19 8 d;R -12 14 13 12 14 13 1.1 d
umbrella|#B74D78|#E9C86D|#C4D4D9|.12,.18,.05|U 0 9 0 34 27 a;R 0 -30 0 0 40 0 1.7 m;T 0,-30,0/0,-40,0/6,-44,0/13,-40,0/14,-34,0 2.6 w
 spectacles|#735CA0|#DDB875|#C7D6D9|-.08,.18,.1|X -16 2 0 13 10 2 a;X 16 2 0 13 10 2 a;T -3,3,0/0,6,0/3,3,0 1.5 m;T -29,4,0/-30,4,-22/-26,1,-30 1.7 a;T 29,4,0/30,4,-22/26,1,-30 1.7 a;E -4 0 -2 1.5 3 2 w;E 4 0 -2 1.5 3 2 w
padlock|#3D9CA5|#E2B469|#C5D4D9|-.08,.16,.08|B 0 -13 0 34 30 15 a;T -12,2,0/-12,23,0/-7,30,0/7,30,0/12,23,0/12,2,0 3.4 m;E 0 -11 8 3 3 1 d;P -2,-12/2,-12/4,-22/-4,-22 1 d;G -12 -11 9 7 1 4 0 1 18 .7 w
key|#D1A658|#426E85|#C4D5D9|-.42,.14,.08|X 0 24 0 13 11 3 a;R 0 12 0 0 -32 0 3 a;P 0,-33/14,-33/14,-28/7,-28/7,-20/12,-20/12,-15/0,-15 5 a;B 0 1 3 2 23 1 d
zipper|#4E8998|#D9B66A|#C6D5D9|-.22,.15,.08|B -7 0 0 8 66 2 a;B 7 0 0 8 66 2 a;G -2 -28 2 1 15 0 4 6 2 3 m;G 3 -26 2 1 15 0 4 6 2 3 m;B 0 12 4 15 10 6 m;T -5,15,7/-5,29,7/5,29,7/5,15,7 2 w;B 0 -34 1 15 3 4 m
safety_pin|#C0954B|#4C7D8C|#C7D6DA|.28,.16,.08|T -8,28,0/-12,-22,0/-7,-32,0/2,-34,0/9,-27,0/9,25,0 2 m;O 0 -25 0 8 1.5 m xy;P -11,25/10,25/7,37/-5,37 7 a;B 0 26 4 14 3 2 d
shoehorn|#2D929D|#DDBA78|#C3D4DA|-.42,.36,.08|P -7,-29/7,-29/5,9/12,20/10,35/-10,35/-12,20/-5,9 3 a;E 0 24 2 9 12 2 m;O 0 -24 2 3 1 d xy
boot_jack|#B98246|#486C86|#C5D5D8|.10,.50,.08|P -15,-31/15,-31/22,21/11,25/6,12/-6,12/-11,25/-22,21 9 a;B 0 -6 -9 29 8 12 w;P -19,20/-11,24/-6,12/0,7/6,12/11,24/19,20/12,5/-12,5 2 d
shoe_last|#C88D55|#4E778A|#C5D4D9|.06,.38,.12|E 7 -12 0 31 10 13 a;E -17 4 0 12 24 12 a;E 27 -10 0 12 7 13 a;B 0 -21 0 50 2 22 w;O -17 27 0 4 1.2 m xz;B -7 -4 12 1 24 1 d
shopping_cart|#6B95A7|#D6AE66|#C5D5D8|-.04,.32,.10|W -21,21 -28 15 5 2;B 0 -21 0 47 3 29 m;T -21,-21,-15/-26,30,-15/-34,33,-15 2 m;T -21,-21,15/-26,30,15/-34,33,15 2 m;R -34 33 -15 -34 33 15 3 a;T -22,-3,-15/-26,25,-18/29,25,-18/20,-3,-15/-22,-3,-15 1.7 m;T -22,-3,15/-26,25,18/29,25,18/20,-3,15/-22,-3,15 1.7 m;G -20 10 16 11 1 4 0 1 26 1 m;G -20 10 -16 11 1 4 0 1 26 1 m;R -23 7 -16 23 7 -16 1 m;R -23 7 16 23 7 16 1 m;R -25 18 -18 27 18 -18 1 m;R -25 18 18 27 18 18 1 m;G -19 -3 0 10 1 4 0 1 1 30 m
baby_stroller|#7E639E|#DDB975|#C6D6D9|.06,.35,.12|W -22,22 -27 17 7 3;B 0 -11 0 36 4 28 a;B -16 5 0 5 29 28 a;T -28,30,-17/-23,27,-17/20,-24,-17 2 m;T -28,30,17/-23,27,17/20,-24,17 2 m;R -21 -23 -17 16 3 -17 2 m;R -21 -23 17 16 3 17 2 m;E -7 18 0 20 15 20 a;B 9 15 0 15 20 35 d;B 9 -2 0 17 5 27 w;R -28 30 -17 -28 30 17 2.5 w
buttonhook|#DB9A49|#4C7B8E|#C6D5D9|.48,.16,.08|E 0 -23 0 6 15 5 a;R 0 -9 0 0 17 0 2 m;T 0,17,0/4,27,0/12,31,0/16,26,0/13,20,0 2 m;O 0 -28 4 2 1 d xy
 tatting_shuttle|#467FAD|#E2B56C|#C5D5D9|.08,.44,.12|P -31,0/-18,9/18,9/31,0/18,-9/-18,-9 2 a;P -31,0/-18,9/18,9/31,0/18,-9/-18,-9 2 a;C 0 0 0 5 12 w;T -30,0,0/-39,3,0/-42,1,0 1.4 m;S 0 4 0 5 8 1.1 .5 w
 belt_buckle|#A87947|#395C76|#C6D5D8|.10,.22,.06|T -19,-14,0/19,-14,0/19,14,0/-19,14,0/-19,-14,0 3 m;R 0 -13 0 0 13 0 2 m;R 0 0 0 19 0 2 1.8 m;B -32 0 0 24 23 4 a;B -32 0 3 18 17 1 w;G -40 -9 4 6 1 3 0 1 1 .6 d
suspender_clip|#A45879|#D7B56B|#C5D5D9|-.12,.24,.08|B 0 -13 0 25 31 5 m;B 0 -8 5 23 20 3 m;B 0 -10 7 17 14 1 a;O 0 16 0 10 2 m xy;B 0 35 0 18 24 3 a;G -8 -27 4 5 1 4 0 2 2 1 d
cufflink|#315D86|#D0A75B|#C6D5D9|.08,.32,.1|E 0 13 0 18 5 12 w;E 0 17 0 14 3 8 a;R 0 8 0 0 -17 0 2 m;E 0 -20 0 16 3 5 w;R -10 17 2 10 17 2 .7 g
brooch|#4F8F86|#D1A255|#C4D5D9|-.12,.18,.08|X 0 0 0 22 28 3 w;E 0 0 0 17 23 5 a;T -16,-14,4/-6,-21,5/6,-21,5/16,-14,4 1.5 g;E -8 9 5 4 4 2 w;E 8 9 5 4 4 2 w;E 0 -1 6 4 4 2 w;R -16 -17 -5 16 17 -5 1 m;E 0 28 0 5 4 3 w
 tie_clip|#C2A05E|#395A70|#C5D5D8|.10,.40,.1|B 0 0 0 60 6 9 a;B 0 0 -6 53 4 3 m;T -28,0,0/-31,0,-3/-28,0,-7 2 m;B 17 0 5 15 5 1 w;G -20 0 5 7 1 4 0 1 4 1 d
pocket_watch|#B58D49|#E7D8B3|#C6D5D8|-.12,.15,.08|E 0 -3 0 25 25 6 a;E 0 -3 6 21 21 1 w;O 0 -3 7 21 1.5 m xy;O 0 33 0 7 2 a xy;C 0 24 0 4 7 a;R 0 -3 8 -3 13 8 1.1 d;R 0 -3 8 12 -10 8 1.2 d;N 0 -3 8 12 18 .7 d
 wristwatch|#467C9A|#DBB46B|#C5D5D9|.12,.15,.06|B 0 0 0 27 30 9 m;B 0 0 5 23 26 1 d;B 0 30 0 20 31 4 a;B 0 -30 0 20 31 4 a;R 0 0 7 0 9 7 1 w;R 0 0 7 8 -4 7 1 w;E 16 0 0 3 4 3 m;G 0 -37 3 1 5 0 4 2 2 1 d;B 0 44 0 24 4 6 m
pocket_compass|#455E82|#D5B268|#C4D6DB|.08,.70,.06|C 0 0 0 25 9 a;C 0 5 0 22 1 w;O 0 7 0 22 1.5 m xz;Q -3,-17/0,0/3,-17 1 r;Q -3,17/0,0/3,17 1 d;N 0 0 0 12 18 .8 d;O 0 0 -33 5 1.5 a xy;B 0 -1 -23 14 3 5 m
wallet|#9E4F63|#D7AA68|#C6D5D9|.10,.32,.08|B -15 0 -4 31 30 5 a;B 15 0 4 31 30 5 a;B -15 2 0 27 23 1 w;B 15 2 8 27 23 1 w;B 15 -3 10 27 13 2 a;B 28 -3 12 11 7 3 a;E 28 -3 14 2 2 1 m;B -15 6 2 21 1 1 d;B 15 6 10 21 1 1 d;R -1 -14 0 1 14 0 2 a
coin_purse|#D09B3F|#547A91|#C6D5D9|-.10,.18,.06|E 0 -9 0 25 23 10 a;T -23,9,0/-17,18,0/17,18,0/23,9,0 2.5 m;T -23,9,2/-17,18,4/17,18,4/23,9,2 2 w;E -4 23 0 4 4 3 m;E 4 23 3 4 4 3 m;X 0 -10 9 18 15 .7 w
 eyeglass_case|#4B9690|#D7B469|#C5D5D9|.10,.45,.10|E 0 -6 0 34 8 15 a;E 0 12 -12 34 6 14 a;B 0 1 0 56 1 21 d;B 0 7 -12 55 1 22 w;B 0 -5 15 8 5 2 m;R -25 0 -13 25 0 -13 1.5 m
thimble|#B2B9AD|#527E98|#C8D5D9|.12,.34,.08|L 0 0 0 0,23/8,23/13,15/14,-24/12,-24/10,15/6,20/0,20 m;O 0 -23 0 14 2 w xz;G -9 -14 13 7 6 3 5 1.1 1.1 1 d
seam_ripper|#4E9B9D|#DAA85A|#C5D5D8|-.42,.16,.10|E 0 -20 0 7 18 6 a;R 0 -3 0 0 18 0 2.3 m;R 0 18 0 -7 34 0 1.5 m;R 0 18 0 7 27 0 1.5 m;E 7 28 0 2.5 2.5 2.5 r;B 0 -17 6 7 16 1 w
needle_threader|#A87048|#4F8E9B|#C6D5D9|.18,.18,.08|P -14,-27/14,-27/18,-10/10,0/-10,0/-18,-10 2 a;T -7,0,0/-13,20,0/0,36,0/13,20,0/7,0,0 1.5 m;B 0 -17 2 17 3 1 w;E 0 -7 2 5 3 1 m
spool|#9B548B|#E0B26D|#C4D5D9|-.20,.22,.10|C 0 0 0 11 38 a;C 0 -22 0 18 5 w;C 0 22 0 18 5 w;S 0 18 0 12 22 1.6 .7 a;O 0 25 0 5 1.2 d xz;T 12,-13,0/23,-21,0/33,-14,0 1 a
pincushion|#B64A68|#E4BD6C|#C4D5D9|.06,.24,.08|E 0 -11 0 25 15 22 a;O 0 -17 0 22 1 w xz;R -14 -1 0 -23 27 0 1 m;R 0 2 0 2 36 0 1 m;R 14 -1 0 23 26 0 1 m;E -23 27 0 3 3 3 b;E 2 36 0 3 3 3 w;E 23 26 0 3 3 3 r;T -18,-6,16/0,-8,23/18,-6,16 1 w
embroidery_hoop|#BF884D|#D4D7B5|#C4D4D8|-.08,.20,.06|O 0 0 0 30 2.5 a xy;O 0 0 1 27 1.5 a xy;E 0 0 0 26 26 1 w;B 0 33 0 18 5 7 m;R -11 34 0 11 34 0 1.3 m;T -18,-8,2/-9,9,2/0,-8,2/9,9,2/18,-8,2 1.2 b;R -18 -13 2 18 -13 2 1 a;T -5,4,2/2,15,2/11,19,2 1.2 r
'''
_ACCESSORY_MAP={}
for row in _ACCESSORY_ROWS.strip().splitlines():
    key,main,second,metal,pose,recipe=row.strip().split('|');_ACCESSORY_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
assert set(_ACCESSORY_MAP)==set(_GROUPS['accessories'])
for key,(main,*_) in _ACCESSORY_MAP.items():COLORS[key]=main
_PRE_ACCESSORY_GEOMETRY=geometry

def _accessory_umbrella(b,p,r,h):
    vs=[];ix=[];segments=32;rings=8
    for j in range(segments):
        first=len(vs)
        for k in range(1,rings+1):
            for a in (j*math.tau/segments,(j+1)*math.tau/segments):
                u=k/rings;rad=r*u;y=h*(1-u**1.5);point=np.array(p)+(rad*math.cos(a),y,rad*math.sin(a));n=np.array((1.5*h*math.sqrt(u)/r*math.cos(a),1,1.5*h*math.sqrt(u)/r*math.sin(a)));n/=np.linalg.norm(n);vs.append((*point,*n))
        for k in range(rings-1):a=first+k*2;ix.extend((a,a+2,a+3,a,a+3,a+1))
        if j%4==0:
            a=j*math.tau/segments;pts=[np.array(p)+(r*u*math.cos(a),h*(1-u**1.5)-.7,r*u*math.sin(a)) for u in np.linspace(0,1,12)];b.add(b.tube(pts,.7,False,8),c='m')
    vv=np.array(vs,dtype='f4');ii=np.array(ix,dtype='u4')
    # Eight physical panels alternate two intentional cloth colours.
    per=(rings-1)*6
    for j in range(segments):b.add((vv,ii[j*per:(j+1)*per]),c='a' if (j//4)%2==0 else 'w')
    b.E(np.array(p)+(0,h,0),(3,1.5,3),'a')

def _accessory_geometry(spec):
    main,second,metal,pose,recipe=_ACCESSORY_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),t=_linear('#B98854'),w=_linear(second),b=_linear('#3E81A6'),g=_linear('#C9A35B'),m=_linear(metal),d=_linear('#2B4350'),v=_linear('#79AEBD'),r=_linear('#CA5D68'))
    for command in recipe.split(';'):
        a=command.split();op=a[0]
        if op=='X':
            x,y,z,rx,ry,t=map(float,a[1:7]);pts=[(x+rx*math.cos(t),y+ry*math.sin(t),z) for t in np.linspace(0,math.tau,48,endpoint=False)];b.add(b.tube(pts,t,True,10),c=a[7])
        elif op=='U':_accessory_umbrella(b,list(map(float,a[1:4])),float(a[4]),float(a[5]))
        elif op=='W':
            xs=list(map(float,a[1].split(',')));y,z,r,t=map(float,a[2:6])
            for x in xs:
                for zz in (-z,z):b.O((x,y,zz),r,t,'d','xy');b.E((x,y,zz),(r*.45,r*.45,t*.8),'m')
        elif op in ('P','Q'):
            _tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
            if op=='Q':
                vv=b.parts[-1][0][0];rot=np.array(((1,0,0),(0,0,-1),(0,1,0)));vv[:,:3]=vv[:,:3]@rot.T+(0,7,0);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
        elif op=='S':
            x,y,z,r,turns,step,thick=map(float,a[1:8]);pts=[(x+r*math.cos(t),y-step*t/math.tau,z+r*math.sin(t)) for t in np.linspace(0,turns*math.tau,int(turns*20))];b.add(b.tube(pts,thick,False,10),c=a[8])
        elif op=='N':
            x,y,z,n,r,t=map(float,a[1:7]);c=a[7]
            for angle in np.linspace(0,math.tau,int(n),endpoint=False):
                if spec.key=='pocket_compass':b.R((x+r*.85*math.cos(angle),7,z+r*.85*math.sin(angle)),(x+r*math.cos(angle),7,z+r*math.sin(angle)),t,c)
                else:b.R((x+r*.85*math.cos(angle),y+r*.85*math.sin(angle),z),(x+r*math.cos(angle),y+r*math.sin(angle),z),t,c)
        else:_parse(b,command)
    if spec.key=='tatting_shuttle':
        # The two tapered shells are separate plates around a real thread bobbin.
        for i in (0,1):b.parts[i][0][0][:,2]+=(-4 if i==0 else 4)
    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (vv,ix),tint,mm,rr in b.parts:
        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        mm,rr=(.65,.28) if tint==b.colors['m'] else (.025,.56)
        out.append(((vv,ix),tint,mm,rr))
    return out

def geometry(spec,color,base_parts):return _accessory_geometry(spec) if spec.key in _ACCESSORY_MAP else _PRE_ACCESSORY_GEOMETRY(spec,color,base_parts)
CANDIDATE_REVISION='46.visual.2.accessories.complete'

# Parent GPU review approved laboratory silhouettes but requested less cyan.
# This is a palette refinement of the already-rebuilt lab meshes, not new geometry.
_LAB_GPU_PALETTES={
'telescope':('#4F6498','#DEC08A','#C4D5DB'),
'microscope':('#C66E61','#EDD6AB','#C3D3D7'),
'balance_scale':('#AF874E','#647B61','#C7D5D9'),
'erlenmeyer_flask':('#7FA9D0','#3C71AF','#D1DFE4'),
'round_bottom_flask':('#AD8DBA','#705391','#D0DCE1'),
'beaker':('#C5A16B','#D17B41','#D2DDE0'),
'graduated_cylinder':('#B6ABC8','#856E9F','#D0DCE4'),
'test_tube_rack':('#C4874C','#E2D2A4','#C7D8DD'),
'retort_stand':('#627F9D','#D8B06B','#C5D5DA'),
'bunsen_burner':('#945F7D','#C5A06B','#C5D5DB'),
'funnel':('#D6C6AE','#A27A55','#D0DCE0'),
'pipette':('#718CA5','#B06A86','#C6D7DB'),
'centrifuge':('#C57868','#DDC6A0','#C5D5DA'),
'petri_dish':('#B7C7D0','#C99A59','#D4E0E5'),
'desiccator':('#D6B49D','#E2D4B2','#D2DDE0'),
'distillation_apparatus':('#C2CBD2','#C98B4F','#D1DFE5'),
'anemometer':('#667F8D','#D6B171','#C3D5DB'),
'rain_gauge':('#82AA93','#3C796B','#C9DCD7'),
'barometer':('#985F77','#DEC38C','#C5D6DB'),
'sextant':('#B5975D','#496B85','#C6D5D9'),
'surveying_theodolite':('#C79445','#527A86','#C6D5DA'),
'volumetric_flask':('#B998BA','#765B91','#D3DCE4'),
'separatory_funnel':('#9FBA9C','#B18D42','#CADCD6'),
'burette':('#94AFC7','#697E9E','#CADAE3'),
'wash_bottle':('#DFCCB5','#B57559','#C5D7DC'),
'buchner_funnel':('#D5D1C4','#7B8DA7','#D0DADD'),
'kipp_apparatus':('#9AAC91','#B8A270','#CAD8D1'),
'reagent_bottle':('#AB7D45','#E1D0AA','#C1D4DB'),
'laboratory_spatula':('#5C7F9A','#CCAF72','#C7D6DA'),
'crucible_tongs':('#93658B','#D1AC6D','#C4D3D7'),
'crucible':('#D8C4A0','#936879','#C4D4D8'),
'muffle_furnace':('#6B7EA4','#D5C59F','#C1D2D7'),
'spectrophotometer':('#648D77','#D6C79F','#C2D3DA'),
'refractometer':('#47647C','#CAA86C','#C3D4DB'),
'thermometer':('#D7CCB4','#BC6870','#C5D7DA')}
assert set(_LAB_GPU_PALETTES)==set(_LAB_MAP)
for key,palette in _LAB_GPU_PALETTES.items():
    old=_LAB_MAP[key];_LAB_MAP[key]=(*palette,old[3],old[4]);COLORS[key]=palette[0]
CANDIDATE_REVISION='46.visual.2.accessories.labpalettes.complete'

# Care/plumbing pass: real cavities and brush/string working surfaces.
_CARE_ROWS=r'''
watering_can|#D59A43|#4B8796|#C4D4D8|.06,.32,.12|L 0 0 0 0,-25/17,-25/18,9/15,11/15,-22/0,-22 a;T -14,7,0/-30,14,0/-33,-9,0/-18,-19,0 3 a;R 14 -16 0 36 17 0 3 a;E 39 20 0 8 3 7 m;G 34 22 0 4 1 3 0 1 1 1 d;O 0 11 0 16 1.5 w xz
spray_bottle|#6FA6B3|#B76A83|#C5D5D9|-.08,.16,.08|L 0 0 0 0,-31/14,-31/15,-13/8,5/6,18/0,18 a;B 6 21 0 27 8 10 w;P 0,18/10,18/8,3/3,3 6 w;B 20 22 0 6 5 9 d;B 0 -12 15 18 18 1 w
bucket|#4B97A0|#E2B769|#C4D4D9|.12,.44,.10|L 0 0 0 0,-26/14,-26/21,17/19,18/12,-23/0,-23 a;O 0 18 0 21 1.5 w xz;T -21,15,0/-18,37,0/0,44,0/18,37,0/21,15,0 2 m;E 0 43 0 8 3 4 d;B 0 -7 20 15 12 1 w
 toilet|#E0D5BC|#4F8E94|#C5D4D8|-.06,.38,.08|V 0 -2 9 18 23 17 a;Y 0 0 9 18 23 2.2 w;B 0 16 -12 31 30 12 a;B 0 32 -12 34 4 15 w;E 0 -26 6 14 6 17 a;B 0 -18 3 15 17 16 a;B 13 25 -4 5 3 4 m;Y 0 2 9 15 20 1 w
urinal|#96B5AE|#E6DBC3|#C4D4D9|.06,.20,.08|U 0 0 0 19 31 14 a;E 0 -24 2 15 6 8 w;E 0 -24 8 4 1.5 4 m;T 0,30,-8/0,40,-8/7,40,-8 2 m;R 0 -28 -6 0 -36 -6 3 m;B 0 15 -15 17 24 6 w
bathtub|#657FA2|#E8DDC5|#C6D5D9|-.06,.53,.10|V 0 2 0 39 21 18 a;Y 0 3 0 39 21 2 w;R -26 -13 -13 -28 -24 -13 3 m;R 26 -13 -13 28 -24 -13 3 m;R -26 -13 13 -28 -24 13 3 m;R 26 -13 13 28 -24 13 3 m;T -29,3,0/-29,20,0/-19,20,0/-17,13,0 2.2 m;E -32 8 8 3 2 3 w
washbasin|#E1D1B0|#BA6E77|#C5D6DA|.06,.42,.08|V 0 11 0 28 21 12 a;Y 0 12 0 28 21 2 w;L 0 0 -2 0,-31/13,-31/10,-25/7,-8/8,2/11,3/0,3 w;T 0,12,-15/0,30,-15/0,33,-4/0,24,2 2.5 m;E -11 16 -14 4 2.5 4 w;E 11 16 -14 4 2.5 4 w;E 0 2 0 4 1 4 m
shower_head|#C2CFD4|#497B98|#CAD9DD|-.20,.28,.08|T 0,-35,0/0,21,0/12,33,0/25,27,0 3 a;E 25 20 0 16 4 14 a;Y 25 17 0 14 12 1 w;B 0 -25 0 6 16 5 w
faucet|#C0CBCF|#B58C51|#CFDCDD|.12,.30,.08|C 0 -24 0 11 5 a;T 0,-22,0/0,17,0/11,28,0/27,26,0/32,17,0/32,7,0 4 a;O 32 7 0 4 1.2 d xz;R -16 -7 0 16 -7 0 2 w;R 0 -7 -14 0 -7 14 2 w;E 0 -7 0 5 4 5 w
trash_can|#A65D80|#DDB56B|#C7D5D9|-.06,.30,.08|L 0 0 0 0,-30/17,-30/20,21/18,21/15,-27/0,-27 a;C 0 23 0 21 4 w;T -7,25,0/-7,32,0/7,32,0/7,25,0 2 d;G -14 -3 16 8 1 4 0 1.2 41 1 a;B 0 -26 21 15 4 6 d;O 0 -28 0 18 1.3 m xz
 dustpan|#D8993C|#447A8C|#C5D5D9|.12,.52,.10|Q -26,-20/26,-20/23,19/-23,19 4 a;B -25 2 -2 3 13 39 a;B 25 2 -2 3 13 39 a;B 0 6 -20 48 15 3 a;B 0 -2 20 53 2 4 d;R 0 11 -19 0 38 -19 4 w;O 0 37 -19 4 1.2 d xy
broom|#B78045|#398A96|#C7D5D8|-.36,.20,.10|R 0 -5 0 0 39 0 3 a;B 0 -5 0 23 8 9 w;P -10,-7/10,-7/23,-33/-23,-33 9 t;G -19 -21 6 14 1 3 0 1 20 1 w;B 0 -32 0 47 3 10 t
mop|#5F6AA5|#DFD1A6|#C5D5D9|.36,.30,.12|R 0 -4 0 0 39 0 3 a;C 0 -8 0 8 7 w;M 0 -11 0 25 22 w;O 0 -5 0 7 1.5 m xz
carpet_beater|#AC7646|#486F89|#C4D5D9|-.18,.16,.08|R 0 -38 0 0 -2 0 3 a;T 0,-1,0/-22,13,0/-18,34,0/0,41,0/18,34,0/22,13,0/0,-1,0 2.5 a;T -17,13,0/13,31,0/0,38,0/-13,31,0/17,13,0 1.6 w;T -10,4,0/-10,24,0/10,24,0/10,4,0 1.6 w
washboard|#BB8853|#648B96|#C2D3DA|.10,.20,.08|B -22 0 0 5 61 8 a;B 22 0 0 5 61 8 a;B 0 -28 0 43 5 8 a;B 0 28 0 43 5 8 a;B 0 0 0 39 49 3 m;G 0 -21 4 1 13 0 3.5 38 1.8 2 m;B 0 22 3 36 5 3 w
plunger|#B85262|#C39A62|#C5D5D9|-.22,.25,.08|R 0 -8 0 0 41 0 3 t;L 0 0 0 0,-31/19,-31/19,-27/13,-13/7,-9/0,-9 a;O 0 -30 0 19 2 d xz;E 0 40 0 4 4 4 a
 toilet_brush|#497F9F|#E4D7B7|#C5D5D9|.28,.20,.08|R 0 -9 0 0 33 0 3 a;E 0 -22 0 11 15 11 w;H 0 -22 0 9 13 w;L 21 0 -5 0,-34/13,-34/14,-15/12,-15/11,-31/0,-31 a;O 0 30 0 3.5 1.1 w xz
 toilet_paper_holder|#C09455|#50758B|#C5D5D9|-.08,.35,.10|B 0 3 -16 18 31 4 a;T -19,8,-13/-19,8,7/19,8,7/19,8,-13 2.5 m;D 0 8 6 12 34 w;B 0 -10 16 31 31 1 w;G -12 -20 17 7 1 4 0 1 2 .5 d
 towel_rack|#607F9E|#D3A356|#C7D7DA|.08,.25,.08|R -30 14 0 30 14 0 2.5 a;B -30 10 -7 7 17 4 m;B 30 10 -7 7 17 4 m;B 0 -5 4 38 36 2 w;B 0 -4 -4 38 34 2 w;B 0 -21 5 38 4 1 a;G -17 -22 5 10 1 3.8 0 .8 4 .6 w
soap_dispenser|#9C648F|#E0C387|#C5D6D9|-.10,.18,.08|E 0 -13 0 17 23 12 a;C 0 11 0 9 7 w;R 0 15 0 0 26 0 3 m;R -3 26 0 20 26 0 3 w;R 20 26 0 20 20 0 2.2 w;B 0 -12 12 19 20 1 w
toothbrush|#43A69D|#DCD3B8|#C4D5D9|-.40,.18,.06|E 0 -21 0 5 19 4 a;R 0 -2 0 0 14 0 2.5 a;E 0 25 0 6 13 3 a;G -4 17 4 4 8 2.7 2.7 1.4 1.4 5 w
razor|#425F86|#D6B66F|#C4D5D8|.30,.26,.08|E 0 -18 0 5 20 5 a;R 0 3 0 0 17 0 2 m;B 0 22 0 30 10 11 m;G 0 19 6 1 3 0 3 29 1 1 d;B -14 22 0 3 12 12 w;B 14 22 0 3 12 12 w
comb|#C37F49|#547D92|#C6D5D9|.12,.25,.08|B 0 16 0 64 10 5 a;G -28 -6 0 20 1 3 0 1.7 36 3 a;B -32 0 0 4 39 5 w;B 32 0 0 4 39 5 w
 hairbrush|#A45A7E|#E2B56D|#C7D5D9|-.30,.24,.08|E 0 15 0 17 24 5 a;E 0 -25 0 5 19 4 a;E 0 15 5 15 21 1 d;G -10 1 7 6 8 4 4 1.2 1.2 6 w;O 0 -36 3 2 1 d xy
hand_mirror|#BF8E4B|#4C8295|#C8D7DA|.18,.20,.08|X 0 13 0 23 28 3 a;E 0 13 1 20 25 1.5 m;E 0 -30 0 6 19 5 a;B 0 -9 0 8 12 5 w;E 0 16 3 15 19 .2 v
 ironing_board|#CF7E73|#DCCA9E|#C5D5D9|.08,.55,.10|E 0 9 0 42 3 18 a;R -29 6 -12 23 -29 -12 2.5 m;R 29 6 -12 -23 -29 -12 2.5 m;R -29 6 12 23 -29 12 2.5 m;R 29 6 12 -23 -29 12 2.5 m;R -23 -29 -15 -23 -29 15 2 w;R 23 -29 -15 23 -29 15 2 w;B 0 13 0 30 1 24 w
 clothespin|#C99A57|#638C9D|#C5D5D8|-.22,.28,.08|P -6,-36/6,-36/7,-10/3,-1/7,6/6,34/-6,34/-7,6/-3,-1/-7,-10 4 a;P -6,-36/6,-36/7,-10/3,-1/7,6/6,34/-6,34/-7,6/-3,-1/-7,-10 4 w;O 0 -1 0 7 1.5 m yz;R -6 -8 5 6 -8 5 1.5 m
 door_knob|#608A9C|#D7AE63|#C5D5D9|.12,.25,.10|O 0 0 0 22 3 m xy;E 0 0 0 19 19 2 a;R 0 0 0 0 0 16 4 m;E 0 0 25 13 13 11 w;E 0 0 36 3 3 1 d;B 0 -4 36 2 6 1 d
 door_hinge|#AB935F|#527B90|#C6D6D9|-.10,.22,.08|B -16 0 0 28 52 4 a;B 16 0 0 28 52 4 a;C 0 -20 0 5 10 m;C 0 -8 0 5 10 m;C 0 4 0 5 10 m;C 0 16 0 5 10 m;C 0 28 0 6 3 w;E -22 -15 3 3 3 1 m;E -22 15 3 3 3 1 m;E 22 -15 3 3 3 1 m;E 22 15 3 3 3 1 m;R -24 -15 4 -20 -15 4 .7 d;R 20 15 4 24 15 4 .7 d
squeegee|#499A9F|#D1AE68|#C5D5D9|-.36,.18,.08|R 0 -35 0 0 14 0 3 a;B 0 21 0 59 9 7 m;B 0 15 3 62 5 3 d;B 0 23 4 45 4 2 w
 feather_duster|#8F729F|#DBB96F|#C5D5D9|.30,.20,.08|E 0 -26 0 5 17 4 a;R 0 -9 0 0 10 0 2 m;E -11 18 0 9 25 6 w;E 0 24 0 10 28 7 w;E 11 18 0 9 25 6 w;R -4 0 5 -14 32 5 1 a;R 0 0 7 0 43 7 1 a;R 4 0 5 14 32 5 1 a
lint_roller|#6688AD|#E5D7B9|#C4D5DA|-.25,.30,.08|E 0 -23 0 5 16 4 a;T 0,-7,0/0,7,0/16,7,0/16,20,0 2.5 m;D 0 20 0 13 34 w;O -16 20 0 10 1.2 a yz;O 16 20 0 10 1.2 a yz;G -11 31 0 6 1 4.5 0 .8 1 3 d
laundry_basket|#BA8B4B|#3C8392|#C5D6D9|.08,.38,.10|B 0 -26 0 46 4 31 a;T -27,20,-20/27,20,-20/27,20,20/-27,20,20/-27,20,-20 2.5 a;G -21 -3 18 15 1 3 0 1.5 43 2 a;G -21 -3 -18 15 1 3 0 1.5 43 2 a;G -23 -19 18 1 7 0 6 49 1.5 2 w;G -23 -19 -18 1 7 0 6 49 1.5 2 w;T -27,18,0/-34,28,0/-31,35,0/-23,32,0 2 w;T 27,18,0/34,28,0/31,35,0/23,32,0 2 w;B -25 -3 0 2 43 36 a;B 25 -3 0 2 43 36 a
clothes_drying_rack|#4E8B97|#DEC088|#C5D6DA|-.04,.44,.10|R -30 16 -18 -30 -32 18 2 a;R -30 16 18 -30 -32 -18 2 a;R 30 16 -18 30 -32 18 2 a;R 30 16 18 30 -32 -18 2 a;G 0 16 -16 1 7 0 5 59 2 2 m;B -12 5 5 14 23 1 w;B 11 3 -5 17 27 1 w;R -30 -32 -18 30 -32 -18 2 m;R -30 -32 18 30 -32 18 2 m
bathtub_stop|#344F65|#D5AB64|#C4D5D9|.08,.60,.10|L 0 0 0 0,-8/18,-8/21,-3/18,3/0,3 a;O 0 7 0 7 2 m xy;R 0 5 0 0 3 0 2 m;T 4,10,0/14,20,0/30,23,0/39,16,0 1 m;O 40 15 0 5 1.4 m xy
sink_trap|#D2D2C3|#557F99|#C5D6DC|-.12,.22,.08|T -18,34,0/-18,-9,0/-12,-24,0/2,-29,0/16,-24,0/21,-10,0/21,9,0/40,9,0 5 a;C -18 21 0 8 9 w;C -18 34 0 9 5 m;C 21 3 0 8 9 w;D 36 9 0 7 9 w;O 40 9 0 5 1 d yz
shower_caddy|#9C7A9C|#D9BB73|#C6D6DA|.08,.24,.10|O 0 34 0 9 2 a xy;R -17 27 0 -17 -28 0 2 a;R 17 27 0 17 -28 0 2 a;B 0 -25 8 43 3 22 m;B 0 1 8 43 3 22 m;T -21,-17,18/21,-17,18/21,-17,-2/-21,-17,-2 1.5 m;T -21,9,18/21,9,18/21,9,-2/-21,9,-2 1.5 m;G -17 -21 18 8 1 5 0 1 8 1 a;G -17 5 18 8 1 5 0 1 8 1 a;B -8 10 7 10 16 7 w;C 10 -15 7 5 18 a
soap_dish|#598B9E|#E5C4A3|#C6D6DA|.10,.58,.08|V 0 0 0 25 17 8 a;Y 0 1 0 25 17 1.5 w;B 0 -2 0 28 5 18 w;E 0 1 0 15 3 10 w;G -12 -5 12 7 1 4 0 1 1 2 d
 nail_clippers|#C0CCD2|#527F98|#CAD8DA|-.25,.46,.10|B 0 -5 0 15 4 51 a;B 0 3 0 15 3 51 a;R 0 5 -17 0 16 15 3 m;B 0 16 17 14 4 21 w;B 0 -1 25 16 10 3 m;O 0 -3 -24 4 1 m xy;B 0 3 25 12 2 2 d
'''
_CARE_MAP={}
for row in _CARE_ROWS.strip().splitlines():
    key,main,second,metal,pose,recipe=row.strip().split('|');_CARE_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
assert set(_CARE_MAP)==set(_GROUPS['housecare'])
for key,(main,*_) in _CARE_MAP.items():COLORS[key]=main
_PRE_CARE_GEOMETRY=geometry

def _care_bowl(b,p,rx,rz,depth,c,vertical=False):
    b.L((0,0,0),[(0,-depth),(rx*.65,-depth),(rx,0),(rx-2,0),(rx*.60,-depth+2),(0,-depth+2)],c);vv=b.parts[-1][0][0];vv[:,2]*=rz/rx;vv[:,5]/=rz/rx;vv[:,3:]/=np.linalg.norm(vv[:,3:],axis=1)[:,None]
    if vertical:
        rot=np.array(((1,0,0),(0,0,-1),(0,1,0)));vv[:,:3]=vv[:,:3]@rot.T;vv[:,3:]=vv[:,3:]@rot.T
    vv[:,:3]+=p

def _care_geometry(spec):
    main,second,metal,pose,recipe=_CARE_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),t=_linear('#BF9B60'),w=_linear(second),b=_linear('#5B8FA9'),g=_linear('#C9A35B'),m=_linear(metal),d=_linear('#2C4551'),v=_linear('#88AFBA'),r=_linear('#CB625E'))
    for command in recipe.split(';'):
        a=command.split();op=a[0]
        if op in ('V','U'):_care_bowl(b,np.array(list(map(float,a[1:4]))),*map(float,a[4:7]),a[7],op=='U')
        elif op=='Y':
            x,y,z,rx,rz,t=map(float,a[1:7]);pts=[(x+rx*math.cos(t),y,z+rz*math.sin(t)) for t in np.linspace(0,math.tau,48,endpoint=False)];b.add(b.tube(pts,t,True,10),c=a[7])
        elif op=='X':
            x,y,z,rx,ry,t=map(float,a[1:7]);pts=[(x+rx*math.cos(t),y+ry*math.sin(t),z) for t in np.linspace(0,math.tau,48,endpoint=False)];b.add(b.tube(pts,t,True,10),c=a[7])
        elif op=='M':
            x,y,z,width,length=map(float,a[1:6])
            for i in range(15):
                angle=i*2.399963;off=(i/14-.5)*width;b.add(b.tube([(x+off*.3,y,z),(x+off*.7,y-length*.5,z+3*math.sin(angle)),(x+off,y-length,z+7*math.sin(angle)),(x+off+2,y-length+4,z+8*math.sin(angle))],1.2,False,10),c=a[6])
        elif op=='H':
            x,y,z,rx,ry=map(float,a[1:6])
            for i in range(6):
                h=y-ry+i*ry*.4;r=rx*math.sqrt(max(.1,1-((h-y)/ry)**2))
                for ang in np.linspace(0,math.tau,12,endpoint=False):b.R((x+r*.65*math.cos(ang),h,z+r*.65*math.sin(ang)),(x+r*1.15*math.cos(ang),h,z+r*1.15*math.sin(ang)),.8,a[6])
        elif op=='D':
            x,y,z,r,length=map(float,a[1:6]);b.C((0,0,0),r,length,a[6]);vv=b.parts[-1][0][0];rot=np.array(((0,1,0),(-1,0,0),(0,0,1)));vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
        elif op in ('P','Q'):
            _tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
            if op=='Q':
                vv=b.parts[-1][0][0];rot=np.array(((1,0,0),(0,0,-1),(0,1,0)));vv[:,:3]=vv[:,:3]@rot.T;vv[:,3:]=vv[:,3:]@rot.T
        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
        else:_parse(b,command)
    if spec.key=='shower_head':
        for x in (-10,-5,0,5,10):
            for z in (-8,-4,0,4,8):
                if (x/14)**2+(z/12)**2<=1:b.E((25+x,15.8,z),(.8,.5,.8),'d')
    if spec.key=='clothespin':
        for i,sign in ((0,-1),(1,1)):
            vv=b.parts[i][0][0];angle=sign*.08;rot=np.array(((1,0,0),(0,math.cos(angle),-math.sin(angle)),(0,math.sin(angle),math.cos(angle))));vv[:,:3]=vv[:,:3]@rot.T+(0,0,sign*3);vv[:,3:]=vv[:,3:]@rot.T
    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (vv,ix),tint,mm,rr in b.parts:
        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        mm,rr=(.63,.28) if tint==b.colors['m'] else (.025,.38) if spec.key in ('toilet','urinal','bathtub','washbasin','soap_dish') else (.025,.56)
        out.append(((vv,ix),tint,mm,rr))
    return out

def geometry(spec,color,base_parts):return _care_geometry(spec) if spec.key in _CARE_MAP else _PRE_CARE_GEOMETRY(spec,color,base_parts)
CANDIDATE_REVISION='46.visual.2.care.complete'

# Sports pass: independent working profiles, foot support, nets and real cloth.
_SPORT_ROWS=r'''
skateboard|#C46C8C|#D8B16A|#C4D4D8|.08,.54,.10|Q -36,-7/-30,-12/28,-12/37,-6/37,6/29,12/-29,12/-36,7 4 a;R -22 -5 -13 -22 -5 13 2 m;R 22 -5 -13 22 -5 13 2 m;W -22,22 -9 14 5 2;B 0 3 0 38 1 19 d;B -14 4 0 13 1 13 w
roller_skate|#4B9EA8|#E1BD78|#C5D5D9|.04,.32,.10|P -26,-5/25,-5/25,4/3,9/-5,35/-25,35 22 a;B 0 -8 0 55 5 24 w;W -20,20 -18 14 8 3;B 29 -12 0 8 7 14 d;G -12 12 12 1 6 0 4 20 1.3 1 w;B -18 28 12 13 8 2 w
ice_skate|#E1D3B8|#775C90|#C7D5DB|-.06,.35,.08|P -28,-7/26,-7/25,1/0,8/-4,37/-24,37 18 a;B -20 -12 0 12 7 15 w;B 16 -11 0 10 6 15 w;T -32,-18,0/-25,-25,0/28,-25,0/35,-18,0 2 m;B 1 -25 0 52 2 5 m;G -11 11 10 1 6 0 4 18 1.4 1 w
snowshoe|#B88B4F|#487F9B|#C4D5DA|.12,.50,.10|N 0 0 0 20 39 2.8 a;R -14 -18 0 14 -18 0 1 w;R -14 16 0 14 16 0 1 w;E 0 0 3 9 18 3 w;B 0 0 7 20 5 3 d;B 0 10 7 17 5 3 d;E 0 -18 4 7 4 2 m
ski|#4677AB|#D9B46E|#C6D5DB|-.08,.55,.12|T -39,7,-8/-34,1,-8/34,1,-8/43,9,-8 3 a;T -39,7,8/-34,1,8/34,1,8/43,9,8 3 w;B -3 6 -8 20 6 7 d;B -3 6 8 20 6 7 d;R 3 10 -8 8 14 -8 1.7 m;R 3 10 8 8 14 8 1.7 m
sled|#B67D4B|#4B8D9C|#C4D5D9|.06,.40,.10|T -37,-18,-14/28,-18,-14/37,-10,-14/36,3,-14 2.5 m;T -37,-18,14/28,-18,14/37,-10,14/36,3,14 2.5 m;R -24 -17 -14 -24 -2 -14 2 m;R 22 -17 -14 22 -2 -14 2 m;R -24 -17 14 -24 -2 14 2 m;R 22 -17 14 22 -2 14 2 m;G 0 0 -10 1 6 0 4 61 4 3 a;T 30,4,-11/39,12,0/30,4,11 1.2 w
 tennis_racket|#3D90A8|#E1CB90|#C4D5D9|-.34,.16,.06|N 0 16 0 19 25 2.5 a;R -12 -4 0 0 -23 0 2.5 a;R 12 -4 0 0 -23 0 2.5 a;E 0 -34 0 4.5 13 4 d;G -2 -42 4 1 7 0 3 5 1 1 w
 badminton_racket|#BD5E83|#E1C178|#C5D5DA|.30,.18,.08|N 0 22 0 15 19 1.8 a;R 0 3 0 0 -23 0 1.9 m;E 0 -36 0 4 13 3.5 a;B 0 -28 4 4 3 1 w
baseball_glove|#B47E4F|#3D758D|#C3D4D9|-.16,.25,.10|E 0 -13 0 21 18 8 a;E -19 2 0 8 20 7 a;E -7 18 0 6 24 6 a;E 5 21 0 6 25 6 a;E 17 17 0 6 21 6 a;E 25 6 0 6 16 6 a;E 0 -3 7 15 14 3 d;T -14,-10,10/-13,13,9/-4,15,8/6,13,8/14,7,9/15,-10,10 1.4 w;G -11 -18 10 8 1 3.3 0 1 5 1 w
baseball_bat|#D3AA67|#4C7993|#C3D4D8|-.66,.14,.08|L 0 0 0 0,-43/5,-43/5,-39/2.5,-36/3,-12/6,10/7,33/5,42/0,43 a;C 0 -26 0 3.5 22 w;O 0 -14 0 3.5 .8 d xz
 golf_club|#456D8D|#D6AE6C|#C3D4DB|-.55,.22,.08|R 0 -24 0 0 40 0 2 m;E 0 29 0 4 14 3.5 a;E 10 -31 0 18 6 10 m;B 23 -30 0 4 9 16 d;G 25 -33 -6 1 5 0 1.5 1 .5 11 w
bowling_pin|#E1D9C2|#B45068|#C4D5D9|.18,.16,.06|L 0 0 0 0,-34/10,-34/13,-22/11,-5/5,12/5,22/8,29/6,36/0,39 a;C 0 12 0 5.5 5 w;C 0 19 0 5.5 4 w
bowling_ball|#4D66A1|#D9B366|#C5D5D9|.08,.25,.08|E 0 0 0 27 27 27 a;E -7 13 23 4 4 2 d;E 7 13 23 4 4 2 d;E 1 0 26 4 4 2 d;T -18,-8,19/-5,-13,24/7,-9,23/17,1,20 1 w
basketball_hoop|#5D8799|#DE9458|#C5D5D9|-.06,.28,.08|B 0 -35 -13 33 5 27 d;R 0 -32 -13 0 29 -13 3 a;B 0 27 0 52 36 3 w;B 0 20 3 20 15 1 a;O 0 15 18 13 1.8 r xz;B 0 15 5 17 3 12 m;H 0 14 18 12 23 w
football_helmet|#B5674C|#DCC48A|#C3D5DB|-.08,.30,.12|U 0 6 -5 24 27 18 a;T -20,6,8/-18,-7,23/18,-7,23/20,6,8 2.1 m;T -21,14,6/-17,5,25/17,5,25/21,14,6 2.1 m;R -11 -6 24 -11 7 24 1.5 m;R 11 -6 24 11 7 24 1.5 m;E -23 0 0 4 7 3 w;E 23 0 0 4 7 3 w;B 0 31 -5 5 2 20 w
fencing_mask|#394C62|#D9B46C|#C5D5D9|.06,.25,.10|U 0 5 -7 23 30 17 a;N 0 5 0 21 28 1 m;B 0 -30 -5 36 12 13 w;R -19 -18 -15 19 -18 -15 2 d
archery_bow|#578D83|#D5B16B|#C6D5DA|-.25,.16,.06|T 8,-42,0/-7,-32,0/-14,-14,0/-10,0,0/-14,14,0/-7,32,0/8,42,0 3 a;R 8 -42 0 8 42 0 1 w;E -10 0 0 5 11 5 d;R -12 0 4 33 0 4 1.3 t;P 31,-4/40,0/31,4 2 m;B -8 0 6 3 8 7 w
fishing_rod|#566CA0|#D8AD6B|#C4D5DB|-.55,.20,.08|T 0,-43,0/0,-12,0/4,17,0/13,43,0 1.7 a;E 0 -28 0 4 14 4 w;O 10 -16 0 10 2 m xy;E 10 -16 0 5 5 4 a;R 17 -16 0 23 -19 0 1.3 m;E 24 -19 0 3 3 2 d;T 13,43,0/25,10,0/24,-20,0/29,-27,0/34,-22,0 1 w;O 7 22 0 3 .8 m xy
binoculars|#46766E|#D8B774|#C4D5DA|.12,.42,.08|E -13 -3 0 10 26 10 a;E 13 -3 0 10 26 10 a;C -13 25 0 7 7 d;C 13 25 0 7 7 d;C -13 -29 0 11 5 m;C 13 -29 0 11 5 m;C -13 -32 0 8 1 v;C 13 -32 0 8 1 v;B 0 2 0 24 11 8 d;C 0 10 0 5 10 m
lifebuoy|#D96B40|#E7D9B6|#C4D5D9|.10,.58,.08|O 0 0 0 25 8 w xz;B 0 0 25 10 14 13 a;B 0 0 -25 10 14 13 a;B 25 0 0 13 14 10 a;B -25 0 0 13 14 10 a;O 0 0 0 37 1.4 t xz
 diving_fins|#5C69AB|#D5B56E|#C4D5D9|.08,.58,.10|Q -27,-35/-3,-35/-7,5/-11,30/-20,30/-24,5 3 a;Q 3,-35/27,-35/24,5/20,30/11,30/7,5 3 w;E -15 3 17 8 10 15 d;E 15 3 17 8 10 15 d;R -20 3 -28 -20 3 5 1.5 w;R -9 3 -28 -9 3 5 1.5 w;R 9 3 -28 9 3 5 1.5 a;R 20 3 -28 20 3 5 1.5 a
scuba_tank|#D5AE43|#466F8D|#C3D4D9|-.15,.22,.08|L 0 0 0 0,-37/11,-37/14,-29/14,23/10,32/0,32 a;C 0 -36 0 14 4 d;C 0 36 0 4 9 m;R -7 39 0 7 39 0 2 m;O 8 39 0 4 1 d yz;B 0 -2 14 16 29 4 d;O 0 -14 0 14 2 w xz;O 0 16 0 14 2 w xz;T 0,35,0/17,35,0/23,14,0 1.5 d
parachute|#B46093|#D9B96C|#C5D5D9|.05,.36,.08|C 0 -31 0 6 9 d;B 0 -25 0 18 9 12 w;A 0 27 0 38 21 a;R -32 24 -15 -6 -20 -3 1 w;R 32 24 -15 6 -20 -3 1 w;R -32 24 15 -6 -20 3 1 w;R 32 24 15 6 -20 3 1 w;R -16 28 -15 -4 -20 -3 1 w;R 16 28 15 4 -20 3 1 w
 tent|#D19544|#457B91|#C4D5D9|-.04,.40,.08|Z 32 31 54 a;T -32,-19,27/0,31,27/32,-19,27 2 m;T -32,-19,-27/0,31,-27/32,-19,-27 2 m;R -32 -19 27 -43 -23 36 1 w;R 32 -19 27 43 -23 36 1 w;R -32 -19 -27 -43 -23 -36 1 w;R 32 -19 -27 43 -23 -36 1 w
 table_tennis_paddle|#AD4E68|#D5A465|#C4D5D9|-.32,.22,.08|E 0 17 0 22 27 3 a;E 0 17 -3 21 26 1 d;E 0 -24 0 6 18 5 w;B 0 -8 0 9 10 5 w;B 0 -25 5 4 22 1 a
squash_racket|#D0963B|#547B99|#C5D5DA|.30,.18,.08|T 0,-17,0/-15,5,0/-19,26,0/-13,40,0/0,46,0/13,40,0/19,26,0/15,5,0/0,-17,0 2 a;R 0 -17 0 0 -32 0 2 m;E 0 -40 0 4.5 11 4 d;N 0 22 0 16 22 .8 w;R -10 6 0 0 -15 0 .8 w;R 10 6 0 0 -15 0 .8 w
cricket_bat|#C4995B|#4B8A96|#C4D5D9|-.55,.18,.08|P -10,-38/10,-38/11,4/5,14/-5,14/-11,4 8 a;R 0 14 0 0 42 0 3.5 w;B 0 -16 5 14 25 1 w;O 0 18 0 3.8 1 d xz
hockey_stick|#4C7BA4|#D7B271|#C4D5D9|-.50,.25,.08|P -3,43/4,43/4,-22/23,-33/22,-39/12,-39/-4,-28 7 a;B 0 29 4 8 22 1 d;B 16 -35 4 15 6 1 w
lacrosse_stick|#805B9F|#D8BB7E|#C4D5D9|-.28,.22,.08|R 0 -45 0 0 -5 0 3 a;T -3,-6,0/-17,24,0/-23,40,0/23,40,0/17,24,0/3,-6,0 2.5 w;R -13 14 0 13 14 0 1 d;R -18 26 0 18 26 0 1 d;R -21 36 0 21 36 0 1 d;T -15,25,0/-8,9,6/0,0,8/8,9,6/15,25,0 1 d;T -10,37,0/-5,15,7/0,1,8/5,15,7/10,37,0 1 d
 rugby_ball|#A96A48|#D7BD8D|#C5D5D9|.16,.36,.08|E 0 0 0 35 20 20 a;T -29,10,0/-17,17,10/0,20,0/17,17,-10/29,10,0 1.4 w;R -12 19 6 12 19 6 1 w;G -10 20 6 7 1 3.3 0 1 1 7 w;T -29,-10,0/-17,-17,10/0,-20,0/17,-17,-10/29,-10,0 1.4 d
sports_discus|#95607E|#D7AF6B|#C5D5D9|.12,.64,.08|E 0 0 0 31 5 31 a;O 0 0 0 30 2 m xz;C 0 5 0 11 1 w;O 0 6 0 17 .8 w xz
shot_put|#7F8B93|#D7B46E|#C7D6DC|.08,.22,.08|E 0 0 0 25 25 25 m;O 0 0 0 25 .5 d xz;B 0 -6 25 13 5 .6 a
javelin|#CFAD58|#527E96|#C5D5D9|-.90,.16,.06|R 0 -48 0 0 38 0 1.9 a;L 0 0 0 0,54/2,38/0,38 m;C 0 -3 0 3.3 23 w;S 0 7 0 3.5 14 1.5 .6 d
vaulting_pole|#D9D4BC|#B36B87|#C5D5D9|.90,.24,.08|T 0,-50,0/-9,-24,0/-13,0,0/-9,24,0/0,50,0 2.4 a;C -12 0 0 3.5 22 w;C 0 -49 0 4 5 d;O -12 9 0 3.5 1 d xz
'''
_SPORT_MAP={}
for row in _SPORT_ROWS.strip().splitlines():
    key,main,second,metal,pose,recipe=row.strip().split('|');_SPORT_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
assert set(_SPORT_MAP)==set(_GROUPS['sports'])
for key,(main,*_) in _SPORT_MAP.items():COLORS[key]=main
_PRE_SPORT_GEOMETRY=geometry

def _sport_face(b,points,c):
    p=np.array(points,dtype=float);vs=[];ix=[]
    for i in range(1,len(p)-1):
        q=p[[0,i,i+1]];n=np.cross(q[1]-q[0],q[2]-q[0]);n/=np.linalg.norm(n);start=len(vs);vs.extend([(*x,*n) for x in q]);ix.extend((start,start+1,start+2))
    b.add((np.array(vs,dtype='f4'),np.array(ix,dtype='u4')),c=c)

def _sport_geometry(spec):
    main,second,metal,pose,recipe=_SPORT_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),t=_linear('#B58A58'),w=_linear(second),b=_linear('#5089AB'),g=_linear('#C8A05B'),m=_linear(metal),d=_linear('#293E4C'),v=_linear('#82AEBB'),r=_linear('#C76C50'))
    for command in recipe.split(';'):
        a=command.split();op=a[0]
        if op=='N':
            x,y,z,rx,ry,t=map(float,a[1:7]);c=a[7];pts=[(x+rx*math.cos(t),y+ry*math.sin(t),z) for t in np.linspace(0,math.tau,60,endpoint=False)];
            if spec.key!='squash_racket':b.add(b.tube(pts,t,True,10),c=c)
            gap=4 if spec.key in ('snowshoe','fencing_mask') else 4.5
            for xx in np.arange(-rx+gap,rx,gap):
                length=ry*math.sqrt(max(0,1-(xx/rx)**2));b.R((x+xx,y-length,z),(x+xx,y+length,z),.65 if spec.key!='fencing_mask' else .45,'w' if spec.key!='fencing_mask' else 'm')
            for yy in np.arange(-ry+gap,ry,gap):
                length=rx*math.sqrt(max(0,1-(yy/ry)**2));b.R((x-length,y+yy,z),(x+length,y+yy,z),.65 if spec.key!='fencing_mask' else .45,'w' if spec.key!='fencing_mask' else 'm')
        elif op=='H':
            x,y,z,r,length=map(float,a[1:6]);c=a[6]
            for angle in np.linspace(0,math.tau,12,endpoint=False):
                p=(x+r*math.cos(angle),y,z+r*math.sin(angle));q=(x+r*.7*math.cos(angle+.25),y-length,z+r*.7*math.sin(angle+.25));b.R(p,q,.7,c)
            b.O((x,y-length,z),r*.7,.8,c,'xz')
        elif op=='U':_care_bowl(b,np.array(list(map(float,a[1:4]))),*map(float,a[4:7]),a[7],True)
        elif op=='W':
            xs=list(map(float,a[1].split(',')));y,z,r,t=map(float,a[2:6])
            for x in xs:
                for zz in (-z,z):b.O((x,y,zz),r,t,'d','xy');b.E((x,y,zz),(r*.45,r*.45,t*.8),'m')
        elif op=='A':
            x,y,z,width,depth=map(float,a[1:6]);c=a[6]
            for i in range(9):b.E((x+(i-4)*width/4.5,y+4*(1-abs(i-4)/4),z),(width/8,6,depth),'a' if i%3 else 'w')
        elif op=='Z':
            width,height,length=map(float,a[1:4]);c=a[4];front=length/2;back=-front
            _sport_face(b,[(-width,-19,front),(0,height,front),(0,height,back),(-width,-19,back)],c);_sport_face(b,[(0,height,front),(width,-19,front),(width,-19,back),(0,height,back)],c);_sport_face(b,[(-width,-19,back),(0,height,back),(width,-19,back)],'w');_sport_face(b,[(-width,-19,front),(width,-19,front),(width,-19,back),(-width,-19,back)],'d')
        elif op in ('P','Q'):
            _tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
            if op=='Q':
                vv=b.parts[-1][0][0];rot=np.array(((1,0,0),(0,0,-1),(0,1,0)));vv[:,:3]=vv[:,:3]@rot.T;vv[:,3:]=vv[:,3:]@rot.T
        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
        elif op=='S':
            x,y,z,r,turns,step,thick=map(float,a[1:8]);pts=[(x+r*math.cos(t),y-step*t/math.tau,z+r*math.sin(t)) for t in np.linspace(0,turns*math.tau,int(turns*20))];b.add(b.tube(pts,thick,False,10),c=a[8])
        else:_parse(b,command)
    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (vv,ix),tint,mm,rr in b.parts:
        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        mm,rr=(.62,.29) if tint==b.colors['m'] else (.025,.53)
        out.append(((vv,ix),tint,mm,rr))
    return out

def geometry(spec,color,base_parts):return _sport_geometry(spec) if spec.key in _SPORT_MAP else _PRE_SPORT_GEOMETRY(spec,color,base_parts)
CANDIDATE_REVISION='46.visual.2.sports.complete'

# Mechanics/electricity pass: teeth, windings, offset journals and open yokes.
_PHYSICS_ROWS=r'''
tesla_coil|#526C9C|#BF894B|#C4D6DD|-.10,.22,.08|B 0 -34 0 39 7 31 a;C 0 -5 0 8 49 w;S 0 18 0 9 25 1.8 1 g;O 0 25 0 20 6 m xz;R 0 18 0 0 25 0 3 m;B 0 -31 18 17 5 1 d
van_de_graaff|#8A6FA7|#D5B16E|#C8D8DE|.08,.20,.08|B 0 -34 0 40 7 31 a;B 0 -9 0 10 47 15 w;E 0 28 0 23 23 23 m;R 0 -24 2 0 9 2 2 d;R 28 -30 0 28 -4 0 2 m;E 28 -1 0 7 7 7 m;T 28,-30,0/17,-34,0/4,-33,0 1.5 d
orrery|#B58648|#4F7A8F|#C4D6DC|.08,.40,.10|C 0 -32 0 22 5 a;R 0 -29 0 0 13 0 3 m;E 0 14 0 10 10 10 g;O 0 3 0 21 1 m xz;O 0 0 0 32 1 m xz;O 0 -3 0 43 1 m xz;R 0 3 0 19 3 0 1.4 m;R 0 0 0 -23 0 20 1.4 m;R 0 -3 0 -20 -3 -36 1.4 m;E 19 4 0 4 4 4 r;E -23 1 20 6 6 6 b;E -20 -2 -36 8 8 8 w;O -20 -2 -36 12 .8 g xz
 gyroscope|#4D9494|#CDA458|#C4D6DB|-.16,.35,.10|O 0 0 0 31 3 a xy;O 0 0 0 25 2.5 w yz;O 0 0 0 20 2.5 m xz;C 0 0 0 15 7 m;R 0 -33 0 0 33 0 2.3 m;C 0 -37 0 13 5 a;E 0 0 0 4 6 4 w
newtons_cradle|#955C7E|#D8B76F|#C4D6DB|-.04,.28,.08|B 0 -32 0 65 7 32 a;T -29,-29,-12/-29,31,-12/29,31,-12/29,-29,-12 2.5 m;T -29,-29,12/-29,31,12/29,31,12/29,-29,12 2.5 m;N -20,-10,0,10,20 30 -14 10 w
prism|#A6AEC9|#D0B478|#CBD9E0|.08,.38,.38|P -29,-24/29,-24/0,33 40 a;R -29 -24 21 29 -24 21 1 m;R 29 -24 21 0 33 21 1 m;R 0 33 21 -29 -24 21 1 m
horseshoe_magnet|#AD4F63|#4E7D98|#CCD9DC|-.16,.22,.08|T -18,30,0/-18,-10,0/-11,-27,0/11,-27,0/18,-10,0/18,30,0 7 a;B -18 32 0 14 11 15 m;B 18 32 0 14 11 15 w;B -18 15 7 10 6 1 w;B 18 15 7 10 6 1 d
 electromagnet|#68779F|#BC8947|#C5D6DC|.08,.24,.10|B 0 -30 0 49 7 28 a;B -18 0 0 12 55 15 m;B 18 0 0 12 55 15 m;B 0 -24 0 43 9 15 m;C -18 1 0 12 34 w;C 18 1 0 12 34 w;S -18 15 0 13 13 2.2 1.2 g;S 18 15 0 13 13 2.2 1.2 g;B -18 30 0 15 6 18 m;B 18 30 0 15 6 18 m;T -18,-16,8/-28,-23,13/-33,-29,11 1.5 r
 electric_motor|#3F8E91|#D9B565|#C5D6DC|-.04,.34,.12|B 0 -25 0 57 6 34 a;D 0 0 0 18 43 a;D 0 0 0 6 77 m;O -22 0 0 16 2 m yz;O 22 0 0 16 2 m yz;B 0 21 0 20 10 20 a;G -17 0 18 9 1 4 0 1.3 27 2 a;B -12 -17 0 5 14 30 m;B 12 -17 0 5 14 30 m
 transformer|#B17155|#576F89|#C4D5DB|.06,.30,.08|B 0 -29 0 54 6 35 m;B -21 0 0 10 50 23 m;B 21 0 0 10 50 23 m;B 0 23 0 48 8 23 m;B 0 -23 0 48 8 23 m;B -10 0 0 17 36 27 w;B 11 0 0 17 36 27 a;G -16 -15 15 1 13 0 2.5 15 1 1 g;G 5 -15 15 1 13 0 2.5 15 1 1 g;C -10 33 0 4 10 w;C 11 33 0 4 10 w
oscilloscope|#4D88A0|#DCCAA0|#C5D6DB|-.06,.25,.08|B 0 0 0 64 43 35 a;B -12 2 19 33 31 3 d;B -12 2 21 28 25 1 v;T -24,2,23/-19,9,23/-14,-5,23/-8,11,23/-3,1,23 1 w;E 20 11 20 4 4 2 w;E 20 -2 20 4 4 2 w;E 20 -15 20 3 3 2 w;B 0 -24 0 57 4 31 d;G -24 16 -19 8 1 6 0 2 1 1 d
multimeter|#D5A53E|#4D758D|#C5D6DA|-.12,.16,.08|P -19,-35/19,-35/21,28/16,36/-16,36/-21,28 13 a;B 0 21 8 31 16 2 v;O 0 -4 9 13 2 d xy;E 0 -4 9 9 9 2 w;R 0 -4 12 6 3 12 1 d;T -10,-32,0/-22,-45,0/-34,-34,0/-32,-13,0 1.6 r;R -32 -13 0 -32 4 0 2 d;T 10,-32,0/23,-40,0/34,-26,0/29,-11,0 1.6 d;R 29 -11 0 29 6 0 2 d
geiger_counter|#81934E|#D4B675|#C4D5DA|.10,.25,.08|B -10 -7 0 42 33 23 a;O -10 1 13 12 1.5 m xy;E -10 1 13 10 10 1 w;R -10 1 15 -4 8 15 1 d;T 11,7,0/22,24,0/35,20,0/35,-5,0 1.7 d;C 35 -18 0 6 29 m;O 35 -4 0 6 1 d xz;O 35 -31 0 6 1 d xz;T -22,10,0/-22,21,0/-2,21,0/-2,10,0 2 w
gears|#4B859B|#BA8547|#C5D6DA|.10,.25,.10|G -18 0 0 22 16 8 a;G 19 0 0 15 12 8 w;R -18 0 -12 -18 0 12 4 m;R 19 0 -12 19 0 12 3 m;O -18 0 5 7 1.3 m xy;O 19 0 5 5 1.2 m xy
pulley|#A56D8A|#D6B878|#C4D5DA|-.08,.24,.08|E 0 1 0 27 27 4 a;O 0 1 -4 27 2.5 m xy;O 0 1 4 27 2.5 m xy;O 0 1 0 23 2 d xy;T -25,-37,0/-25,0,0/-18,19,0/0,27,0/18,19,0/25,0,0/25,-37,0 1.8 w;T -19,1,-10/-19,32,-10/19,32,-10/19,1,-10 2.7 m;R 0 1 -12 0 1 12 4 m;R -19 33 -10 19 33 -10 2 m
piston|#C4D0D6|#5F839A|#C9D9DE|-.15,.25,.10|C 0 21 0 16 28 m;O 0 29 0 16 1.2 d xz;O 0 21 0 16 1.2 d xz;O 0 13 0 16 1.2 d xz;R 0 9 0 0 -17 0 4 w;O 0 -27 0 12 4 m xy;R -7 7 0 -4 -14 0 2 m;R 7 7 0 4 -14 0 2 m
crankshaft|#4C7F98|#B38C58|#C5D6DB|.18,.25,.10|R 0 -39 0 0 -24 0 5 m;R 0 24 0 0 39 0 5 m;B 9 -25 0 25 7 15 a;B 9 -10 0 25 7 15 a;R 18 -24 0 18 -10 0 5 m;B -9 -7 0 25 7 15 a;B -9 8 0 25 7 15 a;R -18 -7 0 -18 8 0 5 m;B 9 11 0 25 7 15 a;B 9 26 0 25 7 15 a;R 18 11 0 18 26 0 5 m;R 0 -10 0 0 -7 0 5 m;R 0 8 0 0 11 0 5 m
 ball_bearing|#BCC8CE|#6C8296|#CBD9DE|.08,.30,.08|O 0 0 -3 31 4 m xy;O 0 0 3 31 4 m xy;O 0 0 0 17 3.5 m xy;B 0 -39 0 39 3 15 w;Q 0 0 0 24 12 4 m
 coil_spring|#A8754F|#507B91|#C4D5DB|-.18,.22,.08|S 0 32 0 17 8 8 2.8 a;O 0 32 0 17 2.8 m xz;O 0 -32 0 17 2.8 m xz
 chain|#B69355|#5A7C91|#C5D5DB|-.18,.28,.10|K -30,-20,-10,0,10,20,30 11 7 2.2 m
bolt|#B8C6CE|#597E95|#CCDADF|-.32,.22,.08|L 0 0 0 0,-37/6,-37/6,23/0,23 m;H 0 29 0 14 14 a;S 0 18 0 6.5 19 2.8 1 m;B 0 32 9 9 2 1 d
 wing_nut|#A58A55|#517E94|#C5D5DB|.12,.38,.10|L 0 0 0 5,-7/11,-7/11,7/5,7 a;E -21 2 0 17 5 10 a;E 21 2 0 17 5 10 a;O 0 8 0 5 1.5 m xz;B -24 4 0 6 1 6 m;B 24 4 0 6 1 6 m
lever|#C39050|#497C91|#C5D5DB|-.08,.40,.08|B 0 -25 0 43 5 27 w;P -13,-23/13,-23/0,0 17 a;R -43 3 0 43 3 0 3 a;B -31 10 0 13 14 15 m;E 0 0 0 4 4 10 m;G 10 6 3 6 1 5 0 1 1 1 d
inclined_plane|#66948B|#D3AD6D|#C4D5DB|.08,.40,.10|B 0 -25 0 64 5 35 a;P -30,-22/30,-22/30,25 31 w;R -30 -20 -18 30 26 -18 2 m;R -30 -20 18 30 26 18 2 m;E 6 10 0 8 8 8 m;B 0 -20 18 42 3 2 d
screw_jack|#765F97|#D3AC6B|#C5D5DB|-.08,.24,.10|B 0 -32 0 39 7 35 a;L 0 0 0 0,-28/14,-28/10,4/0,4 a;R 0 3 0 0 28 0 5 m;S 0 26 0 5.5 13 2 1 m;B 0 33 0 23 6 23 m;R -28 1 0 28 1 0 2 m;E -29 1 0 4 4 4 w;E 29 1 0 4 4 4 w
hydraulic_jack|#BD6D4C|#D7B773|#C5D5DA|.08,.22,.08|B 0 -32 0 43 7 35 a;C -7 -10 0 12 37 a;C -7 19 0 5 21 m;B -7 32 0 20 5 20 m;C 13 -18 0 5 17 a;R 13 -11 0 32 33 0 2.5 m;E 33 35 0 4 8 4 d;E 10 -28 17 3 3 2 w
flywheel|#4E8B83|#D6AB67|#C5D5DB|.12,.25,.10|O 0 0 0 32 6 a xy;O 0 0 5 31 1.2 m xy;R 0 0 -13 0 0 13 6 m;R -27 0 0 27 0 0 3.5 a;R 0 -27 0 0 27 0 3.5 a;R -19 -19 0 19 19 0 3.5 a;R -19 19 0 19 -19 0 3.5 a;O 0 0 0 8 2 w xy
universal_joint|#5C7EA6|#C49B60|#C5D6DC|.12,.32,.12|R 0 -43 0 0 -22 0 6 m;R 0 22 0 0 43 0 6 m;B 0 -20 0 26 7 16 a;B -10 -8 0 7 23 16 a;B 10 -8 0 7 23 16 a;B 0 20 0 16 7 26 w;B 0 8 -10 16 23 7 w;B 0 8 10 16 23 7 w;R -17 0 0 17 0 0 4 m;R 0 0 -17 0 0 17 4 m;E 0 0 0 7 7 7 m
rack_and_pinion|#6A9194|#CBA15C|#C5D5DB|.06,.28,.08|B 0 -24 0 75 9 14 a;J -33 -17 0 17 4 5 m;G 0 3 0 18 14 9 w;R 0 3 -14 0 3 14 4 m;B 0 -34 0 78 4 23 d
worm_gear|#B68D4E|#577F98|#C5D5DB|-.08,.32,.10|G 0 14 0 25 24 9 a;D 0 -15 0 5 76 m;X -29 -15 0 8 12 5 m;B -27 -31 0 11 27 23 w;B 27 -31 0 11 27 23 w;R 0 14 -14 0 14 14 5 m;B 0 -44 0 76 4 31 w
cam_follower|#A45E7A|#D0B16D|#C4D5DB|.12,.24,.08|E 0 -12 0 22 27 5 a;E 7 2 0 12 15 5 a;R 0 -12 -13 0 -12 13 5 m;R 6 17 0 6 40 0 3 m;B 6 42 0 22 5 17 w;O 6 24 0 7 1.2 m xz;O 6 33 0 7 1.2 m xz;B -27 27 0 8 33 11 w;R -23 30 0 5 30 0 2 m
leaf_spring|#4C6A85|#D0AC6A|#C5D5DB|.06,.30,.12|T -43,9,0/-21,-6,0/0,-11,0/21,-6,0/43,9,0 3 a;T -34,1,0/-17,-10,0/0,-15,0/17,-10,0/34,1,0 3 a;T -25,-7,0/-13,-15,0/0,-19,0/13,-15,0/25,-7,0 3 a;T -16,-14,0/0,-23,0/16,-14,0 3 a;B 0 -17 0 11 25 14 m;O -43 9 0 5 2 m xy;O 43 9 0 5 2 m xy;B -22 -8 0 6 15 11 w;B 22 -8 0 6 15 11 w
flange_coupling|#567C9D|#BA995C|#C5D5DB|.08,.40,.10|D 0 0 0 6 85 m;D -5 0 0 22 8 a;D 5 0 0 22 8 a;F 0 0 0 16 8 1.7 m;D -22 0 0 11 13 w;D 22 0 0 11 13 w
capacitor|#4E6799|#D4B876|#C6D7DC|-.15,.20,.08|C 0 9 0 16 41 a;C 0 31 0 16 2 m;B 10 9 13 5 36 1 w;R -6 -12 0 -6 -40 0 1.4 m;R 6 -12 0 6 -34 0 1.4 m;R -9 32 0 9 32 0 1 d;R 0 32 -9 0 32 9 1 d
vacuum_tube|#AF9A87|#4B7992|#C5D5DB|.12,.24,.08|L 0 0 0 0,-15/16,-15/16,11/12,31/0,36/0,33/10,30/14,11/14,-13/0,-13 a;C 0 -20 0 17 9 d;B 0 7 0 13 36 7 m;R -10 -24 0 -10 -37 0 1.2 m;R 0 -24 -10 0 -37 -10 1.2 m;R 10 -24 0 10 -37 0 1.2 m;R 0 -24 10 0 -37 10 1.2 m;S 0 19 0 7 13 2 .8 g
knife_switch|#B18049|#3D718B|#C7D6DA|.10,.48,.08|B 0 -15 0 57 7 35 a;B -22 -6 0 8 15 12 g;B 22 -6 0 8 15 12 g;R -22 1 0 12 31 0 3 m;E 17 35 0 9 6 6 w;B -22 -5 15 11 9 4 w;B 22 -5 15 11 9 4 w;E -20 -13 18 3 2 1 m;E 20 -13 18 3 2 1 m
electroscope|#B0C1BD|#A18151|#C5D6DB|-.08,.22,.08|B 0 -31 0 44 5 34 w;B -20 0 -13 3 57 4 w;B 20 0 -13 3 57 4 w;B -20 0 13 3 57 4 w;B 20 0 13 3 57 4 w;B 0 29 0 43 4 30 w;B 0 0 -13 38 55 1 a;R 0 42 0 0 -4 0 1.7 m;E 0 43 0 15 3 15 m;P -2,-3/0,-1/14,-21/9,-24 1 g;P 2,-3/0,-1/-14,-21/-9,-24 1 g;B 0 -27 0 37 1 27 m
'''
_PHYSICS_MAP={}
for row in _PHYSICS_ROWS.strip().splitlines():
    key,main,second,metal,pose,recipe=row.strip().split('|');_PHYSICS_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
assert set(_PHYSICS_MAP)==set(_GROUPS['physics'])
for key,(main,*_) in _PHYSICS_MAP.items():COLORS[key]=main
_PRE_PHYSICS_GEOMETRY=geometry

def _physics_gear(b,p,r,teeth,depth,c):
    points=[]
    for i in range(teeth*4):
        angle=i*math.tau/(teeth*4);radius=r*(1 if i%4 in (1,2) else .87);points.append((radius*math.cos(angle),radius*math.sin(angle)))
    vs=[];ix=[];n=len(points);hole=r*.22
    for i in range(n):
        j=(i+1)%n;ai=i*math.tau/n;aj=j*math.tau/n;outer0=np.array(points[i]);outer1=np.array(points[j]);inner0=np.array([hole*math.cos(ai),hole*math.sin(ai)]);inner1=np.array([hole*math.cos(aj),hole*math.sin(aj)])
        quads=[[(outer0[0],outer0[1],-depth/2),(outer1[0],outer1[1],-depth/2),(outer1[0],outer1[1],depth/2),(outer0[0],outer0[1],depth/2)],[(inner1[0],inner1[1],-depth/2),(inner0[0],inner0[1],-depth/2),(inner0[0],inner0[1],depth/2),(inner1[0],inner1[1],depth/2)],[(inner0[0],inner0[1],depth/2),(outer0[0],outer0[1],depth/2),(outer1[0],outer1[1],depth/2),(inner1[0],inner1[1],depth/2)],[(inner1[0],inner1[1],-depth/2),(outer1[0],outer1[1],-depth/2),(outer0[0],outer0[1],-depth/2),(inner0[0],inner0[1],-depth/2)]]
        for quad in quads:
            q=np.array(quad);normal=np.cross(q[1]-q[0],q[2]-q[0]);normal/=np.linalg.norm(normal);start=len(vs);vs.extend([(*(x+np.array(p)),*normal) for x in q]);ix.extend((start,start+1,start+2,start,start+2,start+3))
    b.add((np.array(vs,dtype='f4'),np.array(ix,dtype='u4')),c=c)

def _physics_geometry(spec):
    main,second,metal,pose,recipe=_PHYSICS_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),t=_linear('#AF8351'),w=_linear(second),b=_linear('#457DA8'),g=_linear('#BF8B4B'),m=_linear(metal),d=_linear('#2A414E'),v=_linear('#8BB0C4'),r=_linear('#BC605E'))
    for command in recipe.split(';'):
        a=command.split();op=a[0]
        if op=='G' and len(a)==8:
            x,y,z,r,teeth,depth=map(float,a[1:7]);_physics_gear(b,(x,y,z),r,int(teeth),depth,a[7])
        elif op=='H':
            x,y,z,r,h=map(float,a[1:6]);b.add(b.lathe([(0,-h/2),(r,-h/2),(r,h/2),(0,h/2)],6),(x,y,z),c=a[6])
        elif op=='J':
            x,y,z,n,step,h=map(float,a[1:7])
            for i in range(int(n)):b.P([(-1,0),(1,0),(1,h),(-1,h)],10,a[7]);b.parts[-1][0][0][:,:3]+=(x+i*step,y,z)
        elif op=='N':
            xs=list(map(float,a[1].split(',')));top,bottom,r=map(float,a[2:5]);c=a[5]
            for x in xs:b.R((x,top,-12),(x,bottom,0),.7,c);b.R((x,top,12),(x,bottom,0),.7,c);b.E((x,bottom,0),(r*.48,r*.48,r*.48),'m')
        elif op=='Q':
            x,y,z,r,n,ballr=map(float,a[1:7])
            for angle in np.linspace(0,math.tau,int(n),endpoint=False):b.E((x+r*math.cos(angle),y+r*math.sin(angle),z),(ballr,ballr,ballr),a[7])
        elif op=='K':
            ys=list(map(float,a[1].split(',')));rx,ry,t=map(float,a[2:5]);c=a[5]
            for i,y in enumerate(ys):
                pts=[(rx*math.cos(t),y+ry*math.sin(t),0) if i%2==0 else (0,y+ry*math.sin(t),rx*math.cos(t)) for t in np.linspace(0,math.tau,40,endpoint=False)];b.add(b.tube(pts,t,True,10),c=c)
        elif op=='F':
            x,y,z,r,n,t=map(float,a[1:7]);c=a[7]
            for angle in np.linspace(0,math.tau,int(n),endpoint=False):b.R((x-12,y+r*math.cos(angle),z+r*math.sin(angle)),(x+12,y+r*math.cos(angle),z+r*math.sin(angle)),t,c)
        elif op=='D':
            x,y,z,r,length=map(float,a[1:6]);b.C((0,0,0),r,length,a[6]);vv=b.parts[-1][0][0];rot=np.array(((0,1,0),(-1,0,0),(0,0,1)));vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='X':
            x,y,z,r,turns,step=map(float,a[1:7]);pts=[(x+step*t/math.tau,y+r*math.cos(t),z+r*math.sin(t)) for t in np.linspace(0,turns*math.tau,int(turns*20))];b.add(b.tube(pts,1.6,False,10),c=a[7])
        elif op=='S':
            x,y,z,r,turns,step,thick=map(float,a[1:8]);pts=[(x+r*math.cos(t),y-step*t/math.tau,z+r*math.sin(t)) for t in np.linspace(0,turns*math.tau,int(turns*20))];b.add(b.tube(pts,thick,False,10),c=a[8])
        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
        elif op=='P':_tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
        else:_parse(b,command)
    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (vv,ix),tint,mm,rr in b.parts:
        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        mm,rr=(.65,.28) if tint==b.colors['m'] else (.4,.35) if tint==b.colors['g'] else (.025,.48)
        out.append(((vv,ix),tint,mm,rr))
    return out

def geometry(spec,color,base_parts):return _physics_geometry(spec) if spec.key in _PHYSICS_MAP else _PRE_PHYSICS_GEOMETRY(spec,color,base_parts)
CANDIDATE_REVISION='46.visual.2.physics.complete'

# Tabletop play: readable top faces, real cavities, true puzzle outlines.
_GAME_ROWS=r'''
chess_knight|#A9784A|#D9BF86|#C5D6DC|.06,.24,.12|L 0 0 0 0,-37/20,-37/21,-31/15,-26/12,-17/0,-17 a;P -13,-17/-14,10/-9,26/-12,39/-4,35/2,27/17,17/16,7/8,5/3,9/7,-17 15 a;E 2 22 8 2 2 1 d;E 14 12 8 1.5 1.5 1 d;R -11 1 8 -9 22 8 1 w
chess_rook|#D6D0B8|#4D7F91|#C5D6DA|-.06,.28,.08|L 0 0 0 0,-37/22,-37/22,-31/15,-27/13,-10/12,13/18,17/18,25/14,25/14,20/0,20 a;B -14 29 -10 9 13 9 a;B 14 29 -10 9 13 9 a;B -14 29 10 9 13 9 a;B 14 29 10 9 13 9 a;O 0 -27 0 16 1 w xz
chess_bishop|#668A8B|#D3B36E|#C5D6DA|.08,.22,.08|L 0 0 0 0,-37/19,-37/21,-30/14,-24/10,-5/7,14/14,17/14,21/0,21 a;P -10,21/-12,30/-2,45/2,40/-5,27/2,23 12 a;P 5,26/8,22/12,30/4,43/1,45/8,30 12 a;E 0 48 0 3 3 3 w;O 0 -26 0 14 1 w xz
chess_queen|#8E687B|#D7BA7E|#C5D6DA|-.06,.24,.08|L 0 0 0 0,-38/22,-38/22,-32/16,-27/10,-7/9,13/16,17/14,21/18,33/0,33 a;C 0 34 0 16 3 w;Q 0 35 0 15 7 4 a;E 0 43 0 5 6 5 w
chess_king|#B49459|#E3D5AE|#C5D6DA|.06,.22,.08|L 0 0 0 0,-39/23,-39/23,-32/16,-27/12,-4/10,14/17,18/14,25/0,25 a;C 0 27 0 14 5 w;B 0 39 0 7 26 6 a;B 0 43 0 23 7 6 a;O 0 -27 0 17 1 w xz
chess_pawn|#CDC3AE|#9C6D4C|#C5D6DA|-.06,.25,.08|L 0 0 0 0,-33/22,-33/23,-27/17,-22/13,-7/8,10/17,13/16,17/0,17 a;E 0 29 0 14 14 14 a;O 0 -23 0 17 1.2 w xz
 domino|#E5D9B9|#527E96|#C5D6DA|-.12,.26,.08|B 0 0 0 32 66 11 a;B 0 0 6 29 2 1 d;E -8 18 6 3 3 1 d;E 8 18 6 3 3 1 d;E 0 9 6 3 3 1 d;E -8 -12 6 3 3 1 d;E 8 -12 6 3 3 1 d;E -8 -25 6 3 3 1 d;E 8 -25 6 3 3 1 d
 die|#D1A950|#4E7993|#C5D6DA|-.08,.32,.32|B 0 0 0 42 42 42 a;PIP 0 0 22 5 xy d;PIP 22 0 0 2 yz d;PIP 0 22 0 3 xz d
 spinning_top|#B86B72|#D3AC5D|#C4D5DA|-.16,.22,.08|L 0 0 0 0,-37/3,-30/23,-6/28,5/24,14/8,23/4,23/4,38/0,38 a;O 0 5 0 27 1.8 w xz;O 0 14 0 23 1.6 b xz;O 0 22 0 8 1 m xz
 yo_yo|#548D9F|#D8B66D|#C4D5DA|.08,.28,.12|E 0 0 -7 28 28 6 a;E 0 0 7 28 28 6 a;R 0 0 -8 0 0 8 3 m;O 0 0 13 22 1.3 w xy;O 0 0 -13 22 1.3 w xy;T 0,3,0/4,34,0/1,49,0 1 w
rubiks_cube|#497F9C|#E0BF6D|#C4D5DA|.12,.35,.25|RUBIK 36
 go_board|#BD9457|#3C6B83|#C5D6DA|.04,.82,.08|B 0 -7 0 61 12 61 a;BOARDGO 19 54;B -22 -16 -22 8 9 8 t;B 22 -16 -22 8 9 8 t;B -22 -16 22 8 9 8 t;B 22 -16 22 8 9 8 t;E -9 1 6 3 1.5 3 d;E 3 1 -3 3 1.5 3 w;E -15 1 -12 3 1.5 3 d;E 12 1 9 3 1.5 3 w
backgammon_board|#9F6578|#D8B374|#C4D5DA|.08,.84,.10|B 0 -4 0 73 8 51 a;B -36 1 0 3 7 53 a;B 36 1 0 3 7 53 a;B 0 1 -26 73 7 3 a;B 0 1 26 73 7 3 a;B 0 1 0 3 5 51 a;BACKGAMMON 61 44;E -27 3 -18 3.6 1.5 3.6 w;E -27 6 -18 3.6 1.5 3.6 w;E 27 3 18 3.6 1.5 3.6 d;E 27 6 18 3.6 1.5 3.6 d
mancala_board|#AD8148|#587F91|#C4D5DA|-.04,.88,.10|MANCALA 6;B 0 -8 -13 71 4 5 a;B 0 -8 13 71 4 5 a;B 0 -13 0 90 3 33 a
mahjong_tile|#DED6BD|#558E83|#C5D6DA|-.10,.28,.08|B 0 0 0 35 51 17 a;B 0 0 -10 35 51 4 w;R -12 12 9 12 12 9 2 r;R 0 23 9 0 -12 9 2 r;R -11 -2 9 11 -2 9 2 r;R -12 -18 9 12 -18 9 2 r
playing_card|#E3D8BC|#9C5A77|#C4D5DA|.12,.16,.08|B 0 0 0 43 69 1.5 a;P -13,8/13,8/0,-17 1 r;E -7 13 1 9 9 1 r;E 7 13 1 9 9 1 r;E -13 25 1 3 4 1 r;E 13 -25 1 3 4 1 r;B 0 0 -1 40 65 .5 w
 dice_cup|#8A5A79|#D4AE6D|#C4D5DA|.08,.54,.12|L 0 0 0 0,-28/16,-28/21,28/18,28/13,-24/0,-24 a;O 0 28 0 20 1.5 w xz;B 0 -6 20 21 18 1 w;PIP 0 -5 21 5 xy d
 dice_tower|#547F9A|#D7B56D|#C4D5DA|-.06,.42,.10|B -18 2 -4 4 67 35 a;B 18 2 -4 4 67 35 a;B 0 2 -23 38 67 4 a;B 0 36 -4 40 4 37 w;B 0 -30 17 58 4 55 w;B 0 -17 1 31 3 29 a;B 0 8 -8 31 3 20 w;B 0 25 -4 31 3 26 a;B -27 -24 17 4 11 55 a;B 27 -24 17 4 11 55 a;B 0 -24 43 55 11 4 a;B 0 -22 25 10 10 10 w
jigsaw_piece|#4B9994|#D7B56B|#C4D5DA|.12,.24,.08|JIGSAW 7
 tangram|#BC8B4D|#D6BC7D|#C4D5DA|-.06,.90,.08|B -1 -4 5 73 4 77 a;Q -31,-27/-7,-27/-31,-3 3 b;Q 0,-27/24,-27/24,-3 3 r;Q -25,5/-8,5/-25,22 3 w;Q -2,4/10,4/-2,16 3 g;Q 15,6/27,6/27,18 3 d;Q -1,24/11,24/11,36/-1,36 3 r;Q -31,29/-19,29/-7,41/-19,41 3 b
soma_cube|#697D9C|#D7B56C|#C4D5DA|.10,.55,.12|SOMA 11
 pentomino|#AA6481|#D7B16A|#C4D5DA|-.16,.26,.08|P -18,-27/18,-27/18,9/0,9/0,27/-18,27 7 a;B -8 -18 4 13 13 1 w;B 8 0 4 13 13 1 w
chinese_checkers_board|#BF9556|#5D8E9C|#C4D5DA|.04,.84,.08|STARBOARD 33;C 0 -6 0 38 4 a
connect_four|#4F78A9|#DCA347|#C4D5DA|-.06,.24,.08|CONNECT 7 6 9;B -35 -32 0 8 7 35 a;B 35 -32 0 8 7 35 a;R -35 -31 0 -35 26 0 3 a;R 35 -31 0 35 26 0 3 a;E -27 -23 4 3.4 3.4 .6 r;E -18 -23 4 3.4 3.4 .6 w;E -9 -23 4 3.4 3.4 .6 r;E -18 -14 4 3.4 3.4 .6 w
 tower_blocks|#BD8F57|#6A8B9D|#C4D5DA|.08,.30,.10|TOWER 12
 cup_and_ball|#6B8C98|#C79955|#C4D5DA|-.15,.24,.08|R 0 -38 0 0 19 0 4 w;R -21 9 0 21 9 0 3 w;V -21 9 0 9 9 5 w;V 21 9 0 11 11 6 w;E 0 32 0 16 16 16 a;T 12,23,3/28,5,5/14,-9,0/0,-4,0 1.2 d;L 0 0 0 0,15/4,15/0,28 w
 diabolo|#B66B8E|#D7B56E|#C4D5DA|.08,.35,.10|L 0 0 0 0,-12/4,-12/10,-6/23,6/25,10/22,11/8,-3/3,-7/0,-7 a;L 0 0 0 0,12/4,12/10,6/23,-6/25,-10/22,-11/8,3/3,7/0,7 a;R 0 -9 0 0 9 0 2 m;T -27,-6,-18/0,0,0/27,-6,18 1.2 w;R -27 -6 -18 -37 31 -18 2 t;R 27 -6 18 37 31 18 2 t
jacobs_ladder|#B37C4E|#487F9A|#C4D5DA|-.12,.30,.08|JACOBS 7
marble_run|#5C8C96|#D6AE6B|#C4D5DA|.04,.38,.10|B 0 -32 0 63 5 45 a;R -26 -29 -16 -26 35 -16 3 w;R 26 -29 16 26 31 16 3 w;R -26 28 -16 26 17 -16 2 m;R -26 28 -10 26 17 -10 2 m;R 26 14 -16 -26 -1 16 2 m;R 26 14 -10 -26 -1 22 2 m;R -26 -4 16 26 -22 16 2 m;R -26 -4 22 26 -22 22 2 m;E -10 26 -13 4 4 4 b;E 13 -17 19 4 4 4 r
pinball_machine|#875D95|#D7AB5F|#C4D5DA|.06,.55,.10|B 0 -7 0 43 18 66 a;B 0 4 0 38 2 59 w;B 0 26 -31 43 43 5 a;B 0 27 -27 36 34 1 v;B -20 8 0 3 9 64 a;B 20 8 0 3 9 64 a;E -8 8 -12 5 3 5 r;E 8 8 -5 5 3 5 g;R -13 8 20 -2 8 15 2 r;R 13 8 20 2 8 15 2 r;E 5 8 14 2.5 2.5 2.5 m;R -15 -16 -24 -15 -39 -24 2 m;R 15 -16 -24 15 -39 -24 2 m;R -15 -16 24 -15 -39 24 2 m;R 15 -16 24 15 -39 24 2 m
foosball_table|#9E6B50|#4D897C|#C4D5DA|.04,.64,.10|B 0 -6 0 69 17 45 a;B 0 4 0 61 2 37 w;R -44 10 -13 44 10 -13 1.6 m;R -44 10 0 44 10 0 1.6 m;R -44 10 13 44 10 13 1.6 m;PLAYERS -13 3 r;PLAYERS 0 4 b;PLAYERS 13 3 r;R -26 -14 -17 -26 -36 -17 3 t;R 26 -14 -17 26 -36 -17 3 t;R -26 -14 17 -26 -36 17 3 t;R 26 -14 17 26 -36 17 3 t;B -35 4 0 3 10 17 d;B 35 4 0 3 10 17 d
 air_hockey_table|#537DA7|#E1D5B4|#C4D5DA|-.04,.70,.10|B 0 -5 0 76 15 47 a;B 0 4 0 67 2 39 w;B -37 8 0 3 9 47 a;B 37 8 0 3 9 47 a;B 0 8 -22 74 9 3 a;B 0 8 22 74 9 3 a;O 0 6 0 11 1 r xz;R 0 6 -19 0 6 19 1 r;C -22 7 0 7 3 r;C -22 11 0 3 5 r;C 22 7 0 7 3 b;C 22 11 0 3 5 b;C 4 7 5 4 1 d;R -29 -13 -16 -29 -37 -16 3 m;R 29 -13 -16 29 -37 -16 3 m;R -29 -13 16 -29 -37 16 3 m;R 29 -13 16 29 -37 16 3 m
billiard_table|#A1794C|#487D70|#C4D5DA|.06,.70,.10|B 0 -7 0 79 17 49 a;B 0 3 0 69 2 39 w;B -39 7 0 6 8 49 a;B 39 7 0 6 8 49 a;B 0 7 -24 78 8 5 a;B 0 7 24 78 8 5 a;E -35 7 -20 4 2 4 d;E 35 7 -20 4 2 4 d;E -35 7 20 4 2 4 d;E 35 7 20 4 2 4 d;E 0 7 22 4 2 4 d;E 0 7 -22 4 2 4 d;E -8 7 0 3 3 3 r;E 8 7 0 3 3 3 w;R -33 9 15 31 9 -10 1 t;B -26 -27 0 11 27 32 a;B 26 -27 0 11 27 32 a
'''
_GAME_MAP={}
for row in _GAME_ROWS.strip().splitlines():
    key,main,second,metal,pose,recipe=row.strip().split('|');_GAME_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
assert set(_GAME_MAP)==set(_GROUPS['games'])
for key,(main,*_) in _GAME_MAP.items():COLORS[key]=main
_PRE_GAME_GEOMETRY=geometry

def _game_open_cell(b,x,y,half,r,depth):
    vs=[];ix=[];n=32
    for i in range(n):
        p=[]
        for angle in (i*math.tau/n,(i+1)*math.tau/n):
            ca,sa=math.cos(angle),math.sin(angle);p.append((np.array([x+half*ca/max(abs(ca),abs(sa)),y+half*sa/max(abs(ca),abs(sa))]),np.array([x+r*ca,y+r*sa])))
        (o0,i0),(o1,i1)=p
        quads=[[(o0[0],o0[1],-depth/2),(o1[0],o1[1],-depth/2),(o1[0],o1[1],depth/2),(o0[0],o0[1],depth/2)],[(i1[0],i1[1],-depth/2),(i0[0],i0[1],-depth/2),(i0[0],i0[1],depth/2),(i1[0],i1[1],depth/2)],[(i0[0],i0[1],depth/2),(o0[0],o0[1],depth/2),(o1[0],o1[1],depth/2),(i1[0],i1[1],depth/2)],[(i1[0],i1[1],-depth/2),(o1[0],o1[1],-depth/2),(o0[0],o0[1],-depth/2),(i0[0],i0[1],-depth/2)]]
        for quad in quads:
            q=np.array(quad);norm=np.cross(q[1]-q[0],q[2]-q[0]);norm/=np.linalg.norm(norm);start=len(vs);vs.extend([(*p,*norm) for p in q]);ix.extend((start,start+1,start+2,start,start+2,start+3))
    b.add((np.array(vs,dtype='f4'),np.array(ix,dtype='u4')),c='a')

def _game_geometry(spec):
    main,second,metal,pose,recipe=_GAME_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),t=_linear('#AF8351'),w=_linear(second),b=_linear('#4D82AA'),g=_linear('#C79B4D'),m=_linear(metal),d=_linear('#2C414D'),v=_linear('#85ACBD'),r=_linear('#BB5F69'))
    for command in recipe.split(';'):
        a=command.split();op=a[0]
        if op=='BOARDGO':
            n,width=int(a[1]),float(a[2]);step=width/(n-1)
            for i in range(n):u=-width/2+i*step;b.R((-width/2,0,u),(width/2,0,u),.35,'d');b.R((u,0,-width/2),(u,0,width/2),.35,'d')
        elif op=='BACKGAMMON':
            width,depth=map(float,a[1:3]);step=width/12
            for i in range(12):
                for sign in (-1,1):
                    x=-width/2+i*step;_tool_prism(b,[(x,sign*depth/2),(x+step*.9,sign*depth/2),(x+step*.45,sign*3)],.7,'w' if i%2 else 'd');vv=b.parts[-1][0][0];rot=np.array(((1,0,0),(0,0,-1),(0,1,0)));vv[:,:3]=vv[:,:3]@rot.T+(0,1,0);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='MANCALA':
            for x in (-25,-15,-5,5,15,25):
                for z in (-7,7):_care_bowl(b,np.array((x,0,z)),5,5,9,'a');b.E((x,-6,z),(1.3,1,1.3),'w')
            for x in (-39,39):_care_bowl(b,np.array((x,0,0)),7,14,9,'a');b.E((x,-6,0),(2,1,2),'b')
        elif op=='PIP':
            x,y,z,n=map(float,a[1:5]);plane,c=a[5:7];patterns={2:[(-9,-9),(9,9)],3:[(-9,-9),(0,0),(9,9)],5:[(-10,-10),(10,-10),(0,0),(-10,10),(10,10)]}
            for u,v in patterns[int(n)]:p=(x+u,y+v,z) if plane=='xy' else (x,y+u,z+v) if plane=='yz' else (x+u,y,z+v);s=(3,3,.8) if plane=='xy' else (.8,3,3) if plane=='yz' else (3,.8,3);b.E(p,s,c)
        elif op=='RUBIK':
            size=float(a[1]);unit=size/3;b.B((0,0,0),(size+2,)*3,'d');faces=[(0,1,'#BD544B'),(0,-1,'#D88F3C'),(1,1,'#E6D9B5'),(1,-1,'#D6B23F'),(2,1,'#4D8E79'),(2,-1,'#426FAA')]
            for axis,sign,h in faces:
                b.colors['f']=_linear(h)
                for i in (-1,0,1):
                    for j in (-1,0,1):p=np.zeros(3);s=np.ones(3)*(unit-1.5);p[axis]=sign*(size/2+1.3);s[axis]=1.5;other=[k for k in range(3) if k!=axis];p[other]=[i*unit,j*unit];b.B(p,s,'f')
        elif op=='JIGSAW':
            pts=[(-20,-20),(-6,-20)];pts += [(6*math.cos(t),-20+6*math.sin(t)) for t in np.linspace(math.pi,2*math.pi,12)[1:]];pts += [(20,-20),(20,-6)];pts += [(20+6*math.cos(t),6*math.sin(t)) for t in np.linspace(-math.pi/2,-3*math.pi/2,12)[1:]];pts += [(20,20),(6,20)];pts += [(6*math.cos(t),20+6*math.sin(t)) for t in np.linspace(0,math.pi,12)[1:]];pts += [(-20,20),(-20,6)];pts += [(-20+6*math.cos(t),6*math.sin(t)) for t in np.linspace(math.pi/2,-math.pi/2,12)[1:]];_tool_prism(b,pts,float(a[1]),'a')
        elif op=='SOMA':
            size=float(a[1]);pieces=[[(0,0,0),(1,0,0),(0,1,0)],[(0,0,0),(1,0,0),(2,0,0),(0,1,0)],[(0,0,0),(1,0,0),(2,0,0),(1,1,0)],[(0,0,0),(1,0,0),(1,1,0),(2,1,0)],[(0,0,0),(1,0,0),(0,1,0),(0,0,1)],[(0,0,0),(1,0,0),(1,1,0),(1,1,1)],[(0,0,0),(1,0,0),(1,1,0),(1,1,-1)]];origins=[(-43,-13,-24),(-10,-13,-24),(25,-13,-24),(-43,-13,9),(-10,-13,9),(22,-13,9),(0,16,0)];roles=['a','w','b','r','g','d','w']
            for piece,origin,role in zip(pieces,origins,roles):
                for q in piece:b.B(np.array(origin)+np.array(q)*size,(size-.6,)*3,role)
        elif op=='STARBOARD':
            r=float(a[1]);pts=[]
            for i in range(12):t=math.pi/2+i*math.tau/12;radius=r if i%2==0 else r*.55;pts.append((radius*math.cos(t),radius*math.sin(t)))
            _tool_prism(b,pts,4,'w');vv=b.parts[-1][0][0];rot=np.array(((1,0,0),(0,0,-1),(0,1,0)));vv[:,:3]=vv[:,:3]@rot.T;vv[:,3:]=vv[:,3:]@rot.T
            for j in range(6):
                angle=j*math.tau/6+math.pi/2
                for i in range(3):
                    r0=r*.67-i*5;b.E((r0*math.cos(angle),3,r0*math.sin(angle)),(2,1,2),['r','b','a','g','d','b'][j])
            for x in (-10,-5,0,5,10):
                for z in (-8,-3,2,7):b.E((x,2,z),(1,.5,1),'d')
        elif op=='CONNECT':
            nx,ny,cell=map(float,a[1:4])
            for i in range(int(nx)):
                for j in range(int(ny)):_game_open_cell(b,(i-(nx-1)/2)*cell,(j-(ny-1)/2)*cell,cell/2,cell*.38,5)
        elif op=='TOWER':
            n=int(a[1])
            for j in range(n):
                for i in range(3):p=(0,-34+j*6,(i-1)*10) if j%2 else ((i-1)*10,-34+j*6,0);s=(31,5.5,9) if j%2 else (9,5.5,31);b.B(p,s,'a' if j%3 else 'w')
        elif op=='JACOBS':
            n=int(a[1])
            for i in range(n):y=-37+i*12;b.B((0,y,(-1 if i%2 else 1)*3),(25,10,6),'a');b.B((0,y,(-1 if i%2 else 1)*6),(5,10,1),'w');b.B((-9,y,(-1 if i%2 else 1)*6),(3,10,1),'b');b.B((9,y,(-1 if i%2 else 1)*6),(3,10,1),'b')
        elif op=='PLAYERS':
            z,n=map(float,a[1:3]);c=a[3]
            for x in np.linspace(-20,20,int(n)):b.E((x,17,z),(3,3,3),c);b.B((x,11,z),(5,8,5),c);b.B((x,5,z),(6,5,4),c)
        elif op=='Q' and len(a)==8:
            x,y,z,r,n,ballr=map(float,a[1:7]);c=a[7]
            for t in np.linspace(0,math.tau,int(n),endpoint=False):b.R((x+r*.7*math.cos(t),y-8,z+r*.7*math.sin(t)),(x+r*math.cos(t),y,z+r*math.sin(t)),1.6,c);b.E((x+r*math.cos(t),y+ballr,z+r*math.sin(t)),(ballr,ballr,ballr),c)
        elif op in ('P','Q'):
            _tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
            if op=='Q':
                vv=b.parts[-1][0][0];rot=np.array(((1,0,0),(0,0,-1),(0,1,0)));vv[:,:3]=vv[:,:3]@rot.T+(0,1,0);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='V':_care_bowl(b,np.array(list(map(float,a[1:4]))),*map(float,a[4:7]),a[7])
        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
        else:_parse(b,command)
    if spec.key=='diabolo':
        rot=np.array(((0,1,0),(-1,0,0),(0,0,1)))
        for i in (0,1,2):vv=b.parts[i][0][0];vv[:,:3]=vv[:,:3]@rot.T;vv[:,3:]=vv[:,3:]@rot.T
    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (vv,ix),tint,mm,rr in b.parts:
        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        mm,rr=(.62,.29) if tint==b.colors['m'] else (.025,.50)
        out.append(((vv,ix),tint,mm,rr))
    return out

def geometry(spec,color,base_parts):return _game_geometry(spec) if spec.key in _GAME_MAP else _PRE_GAME_GEOMETRY(spec,color,base_parts)
CANDIDATE_REVISION='46.visual.2.games.complete'

# Office: distinct mechanisms and writing heads instead of edge-on blocks/rods.
_OFFICE_ROWS=r'''
abacus|#98634F|#D1AA64|#C4D5DB|-.04,.22,.08|ABACUS 11;B -34 0 0 5 64 8 a;B 34 0 0 5 64 8 a;B 0 -30 0 72 5 8 a;B 0 30 0 72 5 8 a;B 0 9 0 68 4 8 a
 typewriter|#5F849C|#D9BE85|#C4D5DA|.06,.48,.08|P -31,-23/31,-23/31,-2/20,10/-20,10/-31,-2 43 a;B 0 6 8 55 4 29 d;KEYS -23 12 18 10 4 5 5 w;D 0 17 -18 6 65 d;B 0 31 -22 45 28 1 w;R -35 19 -18 -44 19 -18 1.5 m;E -45 19 -18 3 3 4 w;B 0 -17 23 30 3 2 m;G -21 33 -20 8 1 6 0 3 1 .5 d
paperclip|#B6854B|#4E7D95|#C4D5DA|-.30,.22,.08|T 6,-20,0/6,24,0/0,32,0/-8,24,0/-8,-28,0/0,-38,0/11,-29,0/11,27,0/3,40,0/-13,31,0/-13,-20,0 2.4 a
stapler|#AB5D83|#D5B16C|#C4D5DA|.10,.60,.10|B 0 -14 0 20 7 63 d;B 0 -4 0 16 4 55 m;P -10,-4/10,-4/10,9/-10,15 51 a;B 0 -2 -27 18 15 8 a;B 0 -10 28 17 2 8 m;B 0 11 0 17 4 36 w
hole_punch|#4D9A94|#D8B96E|#C4D5DA|-.08,.48,.10|B 0 -21 0 54 7 39 a;B 0 5 -3 49 7 29 a;R -15 -17 3 -15 4 3 3 m;R 15 -17 3 15 4 3 3 m;B 0 -13 7 45 3 18 m;B 0 11 0 43 5 17 w;R -21 -12 -13 -21 5 -13 2 m;R 21 -12 -13 21 5 -13 2 m
adhesive_tape_dispenser|#BD8950|#4E849A|#C4D5DA|.08,.38,.10|P -33,-22/32,-22/32,1/20,1/17,-12/-5,-12/-13,22/-33,22 24 a;O -21 9 0 14 5 w xy;O -21 9 6 7 1.6 d xy;R -14 20 9 26 2 9 1.2 w;B 26 4 0 13 3 26 m;G 22 6 0 4 1 3 0 1 2 23 m
pencil_sharpener|#5B7EAB|#D2B36D|#C4D5DB|-.08,.24,.10|B 0 -4 0 39 46 31 a;O 0 9 17 8 2 m xy;E 0 9 17 5 5 1 d;B 0 -15 17 31 13 2 v;R 21 -2 0 32 -2 0 2 m;R 32 -2 0 32 -21 0 2 m;E 32 -23 0 4 5 4 w;B 0 -29 0 43 5 35 d
fountain_pen|#426787|#D1AE64|#C4D5DB|-.35,.18,.08|L 0 0 0 0,-39/4,-38/5,-22/5,11/3,20/0,20 a;P -4,18/-5,27/0,39/1,23 1.5 g;P 1,23/2,37/5,27/4,18 1.5 g;R 0 20 1 0 29 1 .5 d;L 17 0 0 0,-31/6,-31/6,9/3,13/0,13 a;R 17 -22 6 17 7 6 1 g;O 17 10 0 5 1 g xz;O 0 11 0 5 1 g xz
compass_drawing|#A17C48|#4F8298|#C4D5DA|.16,.20,.08|E 0 27 0 7 7 5 m;R 0 27 0 -24 -34 0 3 a;R 0 27 0 24 -34 0 3 m;R -14 -4 0 14 -4 0 1.5 m;O 0 -4 0 7 1 w xy;R -24 -34 0 -25 -43 0 1.2 m;B 23 -29 0 6 22 6 w;P 20,-40/26,-40/25,-48 3 m;B 0 40 0 7 14 7 d
rubber_stamp|#C18B4D|#4E7D93|#C5D5DA|-.10,.32,.08|B 0 -27 0 42 8 30 d;B 0 -21 0 37 5 25 w;L 0 0 0 0,-18/12,-18/8,-10/7,7/12,17/10,29/0,33 a;O 0 -17 0 11 1 m xz
ink_bottle|#667F9E|#DFCCA1|#C5D5DB|.08,.24,.10|P -22,-28/22,-28/22,7/12,16/-12,16/-22,7 30 a;C 0 19 0 11 10 a;C 0 28 0 14 7 d;B 0 -7 16 27 25 1 w;B 0 -4 17 16 3 1 d;B 0 -12 17 20 3 1 d
book|#A35C78|#E5D5AB|#C4D5DA|.06,.88,.10|BOOK 61 69;B 0 -5 0 65 3 71 a;B -31 0 0 4 11 71 a
 globe|#497FA2|#8C9F58|#C4D5DA|.04,.20,.08|GLOBE 28;O 0 10 0 33 2 g xy;R 0 -23 0 0 -35 0 3 m;C 0 -38 0 21 5 a
hourglass|#865E83|#D7BA78|#C5D6DC|-.10,.25,.08|C 0 -36 0 23 5 a;C 0 36 0 23 5 a;R -18 -34 -11 -18 34 -11 2 a;R 18 -34 -11 18 34 -11 2 a;R -18 -34 11 -18 34 11 2 a;R 18 -34 11 18 34 11 2 a;L 0 0 0 0,-32/15,-32/14,-23/2,0/14,23/15,32/0,32 v;L 0 0 0 0,-30/13,-30/0,-9 w;R 0 -8 0 0 4 0 1 w
cash_register|#A8884A|#D5C494|#C5D5DA|-.06,.50,.10|B 0 -25 0 60 12 47 a;B 0 -25 25 49 7 3 d;B 0 -25 28 21 2 3 m;B 0 -5 0 56 22 40 a;B 0 13 -13 44 22 12 a;KEYS -20 9 14 8 3 5.7 5 w;B 0 27 -15 43 17 8 a;B 0 27 -10 35 10 1 d;R 15 1 15 25 11 15 2 m;E 26 12 15 4 4 3 d
banknote_counter|#4C809D|#E0CC9F|#C5D5DB|.08,.48,.10|B 0 -10 0 60 27 42 a;B 0 6 3 49 8 24 d;B -17 20 -10 12 22 10 a;B 17 20 -10 12 22 10 a;B 0 11 -12 33 3 17 w;B 0 -10 23 44 7 4 d;B 0 -15 34 44 2 23 w;B 19 2 22 13 7 2 v;G -12 12 -12 6 1 5 0 1 1 13 w
 safe|#587D8D|#C9A56C|#C4D5DA|.06,.25,.10|SAFE 50 57 39
quill_pen|#D2B47A|#745D88|#C5D6DB|.42,.18,.08|P -2,-7/-19,3/-24,15/-20,28/-10,41/-1,48/5,42/10,26/7,12/2,0 2 w;T 0,-40,0/0,-8,0/-2,16,0/-1,46,0 1.7 a;R -2 2 2 -15 12 2 .7 a;R -2 14 2 -17 23 2 .7 a;R -2 26 2 -10 36 2 .7 a;R -1 4 2 7 13 2 .7 a;R -1 18 2 8 26 2 .7 a
 dip_pen|#A67849|#4D7A96|#C5D5DA|-.48,.18,.08|L 0 0 0 0,-43/5,-42/6,-32/4,14/2,18/0,18 a;P -3,17/-5,26/0,41/1,23 1.5 m;P 1,23/2,39/5,26/3,17 1.5 m;O 0 13 0 4 1 w xz
chalk|#BCD0D0|#B18756|#C5D5DB|.42,.20,.08|L 0 0 0 0,-33/6,-33/7,-27/7,25/6,32/0,32 a;E -3 31 0 3 1 5 a;E 3 30 0 3 1 4 a;B 0 -9 7 6 18 .3 w
 chalkboard_eraser|#A17950|#405F77|#C5D5DA|-.10,.70,.08|B 0 4 0 56 10 32 a;B 0 -6 0 53 12 29 d;G -22 -10 0 8 1 6 0 4 4 27 w;B 0 11 0 32 3 20 w
inkstone|#405661|#BA9B68|#C5D5DA|.06,.85,.10|B 0 -10 0 43 9 67 a;B -20 -3 0 4 9 65 a;B 20 -3 0 4 9 65 a;B 0 -3 -32 43 9 4 a;B 0 -3 32 43 9 4 a;V 0 0 -19 16 11 8 a;E 0 -5 -19 12 1 8 d;B 0 -4 9 32 1 31 a;B 0 -2 9 22 2 20 a
calligraphy_brush|#BE995C|#4F7D96|#C5D6DB|-.38,.18,.08|L 0 0 0 0,-43/3,-35/9,-18/9,-6/0,-6 d;R 0 -6 0 0 36 0 3.4 a;O 0 -7 0 9 1 w xz;O 0 39 0 4 1.2 w xy;R 0 35 0 0 39 0 2 m;G -5 -23 7 5 1 2.5 0 .6 18 .6 w
slide_rule|#D8CBA7|#5B829D|#C5D5DA|.08,.28,.12|B 0 0 0 88 15 7 a;B 8 0 4 79 6 2 w;B 13 0 7 16 21 3 v;R 13 -10 9 13 10 9 .9 r;G -39 5 5 40 1 2 0 .5 3 .8 d;G -39 -5 5 40 1 2 0 .5 3 .8 d;B -42 0 4 6 15 2 m
calculator|#516C92|#DBC69A|#C5D5DA|-.12,.28,.08|P -21,-37/21,-37/21,31/16,37/-16,37/-21,31 10 a;B 0 23 6 34 14 2 v;G -13 -23 7 4 5 8.5 8.5 6 6 2 w;B 16 -17 7 6 23 2 r;B 0 36 0 34 3 8 d
clipboard|#BB9657|#6C8FA0|#C5D5DA|.12,.20,.08|B 0 0 0 47 70 5 a;B 0 -1 3 40 60 1 w;B 0 30 6 27 9 5 m;O 0 37 0 5 1.4 m xy;G -13 -22 4 1 8 0 6 25 .7 .3 d
ring_binder|#9E647F|#DCCB9F|#C5D5DA|.08,.82,.10|B -21 0 0 39 5 65 a;B 21 7 0 39 5 65 a;B 0 4 0 5 13 65 a;B -19 4 0 32 1 59 w;B 21 11 0 31 1 59 w;O 0 9 -21 6 1.5 m xy;O 0 9 0 6 1.5 m xy;O 0 9 21 6 1.5 m xy;G 11 12 -24 1 9 0 6 22 .7 .4 d
letter_opener|#497E8B|#D3AC62|#C5D6DC|.55,.20,.08|E 0 -27 0 6 18 5 a;B 0 -9 0 19 4 8 w;P -5,-7/6,-7/7,23/0,47/-4,25 3 m;R 1 -5 2 1 28 2 .7 w
sealing_wax_stamp|#935B75|#D1AA60|#C5D5DA|.10,.42,.10|C 0 -29 0 16 7 g;C 0 -23 0 12 5 g;L 0 0 0 0,-21/7,-21/4,-13/5,8/10,18/8,33/0,37 a;O 0 -21 0 10 1 m xz;R -6 -33 -4 6 -33 4 1 d;R -6 -33 4 6 -33 -4 1 d
paper_guillotine|#578F8D|#D5B36D|#C4D5DA|.06,.64,.08|B 0 -16 0 64 6 59 a;GRID 0 -12 0 54 49 8 w;YZ 31 -27,-10/27,33/27,26/-27,-17 4 m;R 31 33 -27 31 36 -39 4 d;R -27 -10 -25 -27 -10 25 2 w;G -24 -11 30 13 1 4 0 1 2 1 d
 book_press|#AA7A4B|#517D94|#C4D5DA|-.06,.34,.08|B 0 -29 0 58 7 41 a;B 0 -3 0 53 7 37 a;B 0 26 0 60 8 39 a;R -24 -25 0 -24 23 0 3 m;R 24 -25 0 24 23 0 3 m;R 0 -3 0 0 42 0 4 m;S 0 38 0 4.8 17 2.4 .8 m;R -24 42 0 24 42 0 2 w;B 0 -17 0 41 15 29 w
 desk_organizer|#657E9A|#D2AD69|#C5D5DA|.06,.55,.10|B 0 -26 0 65 5 38 a;B -21 -10 -1 4 31 30 a;B 0 -10 -1 4 31 30 a;B -10 -10 -16 22 31 4 a;B -10 -10 14 22 31 4 a;B 20 -19 -1 32 10 30 w;R -14 1 0 -21 36 0 2.3 r;R -7 1 -6 -2 31 -6 2.3 b;R -9 1 6 -6 40 6 2.3 w;B 20 -12 5 25 2 15 w
business_card_holder|#AC8756|#5B8798|#C5D5DA|-.06,.54,.10|B 0 -18 0 54 5 31 a;B 0 3 -12 54 38 4 a;B 0 -6 13 54 16 4 a;B 0 2 1 45 29 12 w;B 0 5 8 24 3 1 d;B 0 -1 8 32 2 1 d;B -26 -8 0 3 22 27 m;B 26 -8 0 3 22 27 m
 document_scanner|#517E9D|#D6C49A|#C5D5DA|.06,.66,.10|B 0 -10 0 56 9 68 a;B 0 -4 0 49 2 59 v;B 0 2 -31 56 9 7 a;B 0 24 -28 56 39 4 w;B 0 24 -25 49 32 1 d;B 0 -2 1 38 1 48 w;B 18 -2 27 10 3 4 d;E 20 0 27 2 1 1 r
'''
_OFFICE_MAP={}
for row in _OFFICE_ROWS.strip().splitlines():
    key,main,second,metal,pose,recipe=row.strip().split('|');_OFFICE_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
assert set(_OFFICE_MAP)==set(_GROUPS['office'])
for key,(main,*_) in _OFFICE_MAP.items():COLORS[key]=main
_PRE_OFFICE_GEOMETRY=geometry

_GLOBE_CONTINENTS=[ [(-164,63),(-129,69),(-100,72),(-56,52),(-74,41),(-82,24),(-98,16),(-116,31),(-130,51)], [(-81,11),(-54,8),(-36,-8),(-49,-26),(-68,-55),(-77,-17)], [(-17,34),(10,37),(37,28),(49,10),(36,-22),(18,-35),(4,-22),(-10,3)], [(-10,36),(-3,58),(20,70),(49,58),(38,39),(12,40)], [(35,45),(46,65),(100,73),(150,59),(162,43),(129,26),(113,0),(99,13),(79,8),(67,27),(43,33)], [(113,-12),(137,-10),(154,-25),(146,-38),(116,-32)] ]
def _office_globe(b,r):
    b.E((0,10,0),(r,r,r),'a');vs=[];ix=[]
    def xyz(q):lon,lat=np.radians(q);p=np.array((math.cos(lat)*math.sin(lon),math.sin(lat),math.cos(lat)*math.cos(lon)));return np.r_[p*(r+.35)+(0,10,0),p]
    for land in _GLOBE_CONTINENTS:
        mid=np.mean(land,axis=0)
        for i in range(len(land)):
            a=np.array(land[i]);c=np.array(land[(i+1)%len(land)])
            for row in range(8):
                for col in range(8-row):
                    def point(u,v):return xyz(mid+(a-mid)*u/8+(c-mid)*v/8)
                    start=len(vs);vs.extend([point(row,col),point(row+1,col),point(row,col+1)]);ix.extend((start,start+1,start+2))
                    if row+col<7:start=len(vs);vs.extend([point(row+1,col),point(row+1,col+1),point(row,col+1)]);ix.extend((start,start+1,start+2))
    b.add((np.array(vs,dtype='f4'),np.array(ix,dtype='u4')),c='w')

def _office_geometry(spec):
    main,second,metal,pose,recipe=_OFFICE_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),t=_linear('#AF8351'),w=_linear(second),b=_linear('#4D82AA'),g=_linear('#C79B4D'),m=_linear(metal),d=_linear('#293E4B'),v=_linear('#82A9BC'),r=_linear('#BE6471'))
    for command in recipe.split(';'):
        a=command.split();op=a[0]
        if op=='KEYS':
            x,y,z,nx,ny,sx,sz=map(float,a[1:8]);c=a[8]
            for i in range(int(nx)):
                for j in range(int(ny)):b.B((x+i*sx,y+j*.8,z-j*sz),(sx*.7,3,sz*.7),c)
        elif op=='ABACUS':
            n=int(a[1])
            for i in range(n):
                x=(i-(n-1)/2)*5.8;b.R((x,-27,0),(x,27,0),.6,'m')
                for y in (-22,-16,-10,-4,2,17,23):b.E((x,y,0),(2.7,2,3.3),'w')
        elif op=='BOOK':
            width,depth=map(float,a[1:3]);b.B((0,0,0),(width,7,depth),'w');b.B((0,4,0),(width+4,2,depth+2),'a');b.B((0,-4,0),(width+4,2,depth+2),'a')
            for i in range(8):b.B((width/2+.2,-3+i*.8,0),(.4,.3,depth-2),'d')
            b.B((0,6,0),(width*.42,.5,depth*.5),'w');b.B((0,6.5,0),(width*.3,.4,2),'a')
        elif op=='GLOBE':_office_globe(b,float(a[1]))
        elif op=='SAFE':
            width,height,depth=map(float,a[1:4]);b.B((-width/2,0,0),(6,height,depth),'a');b.B((width/2,0,0),(6,height,depth),'a');b.B((0,height/2,0),(width+6,6,depth),'a');b.B((0,-height/2,0),(width+6,6,depth),'a');b.B((0,0,-depth/2),(width,height,4),'d');start=len(b.parts);b.B((0,0,depth/2),(width,height,7),'a');b.O((0,8,depth/2+5),10,2,'w','xy');b.R((-12,-9,depth/2+6),(12,-9,depth/2+6),2,'m');b.R((0,-19,depth/2+6),(0,1,depth/2+6),2,'m');rot=np.array(((math.cos(1.1),0,math.sin(1.1)),(0,1,0),(-math.sin(1.1),0,math.cos(1.1))));pivot=np.array((width/2,0,depth/2))
            for part in b.parts[start:]:vv=part[0][0];vv[:,:3]=(vv[:,:3]-pivot)@rot.T+pivot;vv[:,3:]=vv[:,3:]@rot.T
        elif op=='GRID':
            x,y,z,width,depth,n=map(float,a[1:7]);c=a[7]
            for xx in np.linspace(-width/2,width/2,int(n)):b.R((x+xx,y,z-depth/2),(x+xx,y,z+depth/2),.5,c)
            for zz in np.linspace(-depth/2,depth/2,int(n)):b.R((x-width/2,y,z+zz),(x+width/2,y,z+zz),.5,c)
        elif op=='YZ':
            x=float(a[1]);_tool_prism(b,[tuple(map(float,p.split(','))) for p in a[2].split('/')],float(a[3]),a[4]);vv=b.parts[-1][0][0];rot=np.array(((0,0,1),(0,1,0),(-1,0,0)));vv[:,:3]=vv[:,:3]@rot.T+(x,0,0);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='D':
            x,y,z,r,length=map(float,a[1:6]);b.C((0,0,0),r,length,a[6]);vv=b.parts[-1][0][0];rot=np.array(((0,1,0),(-1,0,0),(0,0,1)));vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='V':_care_bowl(b,np.array(list(map(float,a[1:4]))),*map(float,a[4:7]),a[7])
        elif op=='S':
            x,y,z,r,turns,step,thick=map(float,a[1:8]);pts=[(x+r*math.cos(t),y-step*t/math.tau,z+r*math.sin(t)) for t in np.linspace(0,turns*math.tau,int(turns*20))];b.add(b.tube(pts,thick,False,10),c=a[8])
        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
        elif op=='P':_tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
        else:_parse(b,command)
    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (vv,ix),tint,mm,rr in b.parts:
        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        mm,rr=(.62,.29) if tint==b.colors['m'] else (.025,.49)
        out.append(((vv,ix),tint,mm,rr))
    return out

def geometry(spec,color,base_parts):return _office_geometry(spec) if spec.key in _OFFICE_MAP else _PRE_OFFICE_GEOMETRY(spec,color,base_parts)
CANDIDATE_REVISION='46.visual.2.office.complete'

# Medical/assistive pass: clear working heads, open shells and support mechanics.
_MEDICAL_ROWS=r'''
syringe|#8EB4BF|#D3A66B|#C5D6DD|-.30,.20,.08|L 0 0 0 0,-16/7,-16/7,25/5.5,25/5.5,-14/0,-14 a;R 0 -17 0 0 -39 0 1 m;C 0 -18 0 3 7 w;R 0 25 0 0 41 0 2 m;B 0 43 0 24 4 8 w;B 0 26 0 30 3 9 w;G 7 -10 3 1 7 0 5 5 1 1 d;C 0 8 0 5 3 w
stethoscope|#5F6E9D|#D4B06A|#C5D6DD|-.10,.22,.08|O 0 -25 4 13 3 m xy;E 0 -25 6 10 10 1 w;T 0,-12,0/0,5,0/-15,20,0/-17,35,0 2.3 a;T 0,5,0/15,20,0/17,35,0 2.3 a;R -17 35 0 -11 42 0 1.5 m;R 17 35 0 11 42 0 1.5 m;E -10 42 0 3 3 3 w;E 10 42 0 3 3 3 w
 crutches|#B58D57|#5C819A|#C5D6DB|.08,.28,.10|CRUTCH -10;CRUTCH 10
walker|#6B9C97|#D2B06D|#C5D6DB|-.04,.32,.08|T -27,-33,15/-27,20,15/-27,31,4/-27,31,-16/-27,-33,-16 3 m;T 27,-33,15/27,20,15/27,31,4/27,31,-16/27,-33,-16 3 m;R -27 21 -16 27 21 -16 3 a;R -27 -4 -16 27 -4 -16 2.5 m;B -27 29 -3 7 6 23 a;B 27 29 -3 7 6 23 a;E -27 -34 15 4 4 4 d;E 27 -34 15 4 4 4 d;E -27 -34 -16 4 4 4 d;E 27 -34 -16 4 4 4 d
prosthetic_leg|#D2BEA3|#4F7995|#C5D6DB|-.10,.28,.08|L 0 0 0 0,8/9,8/15,39/12,43/10,42/6,11/0,11 a;E 0 3 0 8 8 8 m;R 0 -5 0 0 -28 0 4 w;P -6,-28/5,-28/17,-35/24,-36/24,-42/-10,-42 14 d;O 0 -13 0 5 1 m xz
first_aid_box|#527F98|#DCD2AF|#C5D6DB|-.08,.24,.08|B 0 -8 0 59 42 27 a;B 0 -8 15 53 36 2 w;B 0 -8 17 8 25 2 r;B 0 -8 17 25 8 2 r;T -11,14,0/-11,26,0/11,26,0/11,14,0 3 d;B -18 13 14 8 5 3 m;B 18 13 14 8 5 3 m
wheelchair|#8069A2|#D5B171|#C5D6DB|.04,.35,.10|W -6 -13 20 22 3;W 29 -28 15 7 2.5;B 0 0 0 33 6 33 a;B -17 21 0 6 38 33 a;B 0 14 -21 31 5 7 d;B 0 14 21 31 5 7 d;T -21,38,-18/-17,34,-18/-17,-3,-18/24,-9,-18/30,-27,-18 2.5 m;T -21,38,18/-17,34,18/-17,-3,18/24,-9,18/30,-27,18 2.5 m;B 32 -26 -8 15 3 13 m;B 32 -26 8 15 3 13 m;R -13 -3 -17 17 -24 17 2 m;R -13 -3 17 17 -24 -17 2 m
 otoscope|#D18A69|#547D93|#C5D6DB|-.28,.22,.08|E 0 -23 0 7 20 6 a;O 0 -7 0 7 1.2 w xz;E 0 17 0 11 12 8 m;CONE 18 21 0 7 1 23 d;E 0 18 8 7 7 1 v;G -5 -32 6 4 1 3 0 1 20 .6 w
 ophthalmoscope|#526B91|#D7B371|#C5D6DB|.18,.18,.08|E 0 -24 0 7 20 6 a;B 0 16 0 24 35 8 a;O 0 22 5 7 1.5 m xy;E 0 22 5 4.5 4.5 1 d;E 0 6 5 4 3 1 v;B 0 -2 0 16 5 9 m;O 0 -9 0 7 1 w xz
reflex_hammer|#8B699D|#D4B16E|#C5D6DB|-.35,.18,.08|R 0 -39 0 0 18 0 3 m;E 0 -25 0 4.5 16 4 a;P -20,19/20,19/7,36/-7,36 12 a;B 0 17 0 11 5 13 m
 tongue_depressor|#CBB384|#557F93|#C5D6DB|.42,.18,.08|B 0 0 0 15 65 4 a;E 0 -32 0 7.5 5 2 a;E 0 32 0 7.5 5 2 a;B 0 -4 3 7 24 .3 w
 laryngoscope|#C2D0D5|#4E7D94|#CCDADF|-.12,.28,.08|C -7 -21 0 7 38 a;O -7 -31 0 7.5 1 w xz;O -7 -12 0 7.5 1 w xz;P -8,-1/27,2/42,13/36,18/21,10/-8,7 13 m;B -1 7 8 12 3 2 w;E -7 1 0 5 5 8 m
surgical_forceps|#618596|#D1AF6C|#C5D6DB|-.30,.24,.08|P -5,-27/-2,35/1,39/3,34/1,-7/-2,-28 5 m;P 5,-27/2,35/-1,39/-3,34/-1,-7/2,-28 5 m;B -4 -7 3 5 25 1 a;B 4 -7 3 5 25 1 a;G -5 -17 4 1 9 0 3 4 1 1 w;G 5 -17 4 1 9 0 3 4 1 1 w
hemostat|#C1CED3|#9A6D8B|#CAD8DE|.25,.20,.08|O -12 -29 0 9 2.5 w xy;O 12 -29 0 9 2.5 w xy;R -12 -19 0 5 10 0 2.3 m;R 12 -19 0 -5 10 0 2.3 m;R -5 10 0 -3 39 0 2.2 m;R 5 10 0 3 39 0 2.2 m;E 0 7 2 3 3 1 m;R -7 -9 0 7 -9 0 1.3 m
scalpel|#5B7D9D|#D5B271|#C5D6DD|-.45,.20,.08|P -4,-39/4,-39/5,8/-5,8 5 a;P -3,8/7,8/10,27/3,43/-3,38 2 m;G -3 -27 3 1 9 0 3 6 1 .7 w;B 0 14 2 3 8 .6 d
surgical_retractor|#C1CFD4|#54849C|#CAD8DE|.30,.24,.08|O 0 -33 0 11 3 w xy;R 0 -22 0 0 23 0 3 m;R 0 23 0 17 23 0 3 m;B 19 23 9 7 5 24 m;B 19 23 21 9 9 3 m;B 0 -8 3 7 17 1 a
 dental_mirror|#5A9993|#D5B16B|#C5D6DD|-.42,.25,.10|E 0 -22 0 5.5 21 5 a;R 0 -1 0 0 17 0 2.3 m;R 0 17 0 5 23 0 2 m;O 8 31 0 13 2 m xy;E 8 31 0 11 11 1 m;E 8 33 2 8 7 .3 v;O 0 -7 0 5.5 1 w xz
dental_probe|#A27497|#D6B271|#C5D6DD|.40,.20,.08|E 0 -20 0 5.5 22 5 a;R 0 2 0 0 22 0 2 m;T 0,22,0/6,34,0/16,34,0/21,28,0/18,22,0 1.6 m;O 0 -4 0 5.5 1 w xz;G -3 -29 5 1 8 0 3 6 .8 1 w
 dental_chair|#659993|#D7BE87|#C5D6DB|.06,.38,.10|B 0 -34 0 47 5 35 m;C 0 -22 0 10 23 m;E 0 -5 0 25 7 19 a;P -29,-5/-35,20/-29,36/-18,27/-15,-3 31 a;E -29 39 0 10 5 15 w;P 17,-5/35,-12/39,-22/27,-24/15,-12 29 a;R -13 0 -23 11 0 -23 2 m;R -13 0 23 11 0 23 2 m;B 0 4 -23 23 4 6 d;B 0 4 23 23 4 6 d
sphygmomanometer|#4D6E8B|#D5BA7B|#C5D6DB|.08,.40,.10|E -13 -17 0 20 9 18 a;B -13 -15 19 27 9 2 w;O -13 6 10 16 2.5 m xy;E -13 6 10 13 13 1 w;R -13 6 12 -5 13 12 1 d;E 23 -6 3 8 15 7 d;T 4,-15,0/17,-24,0/29,-20,0/25,-4,0 1.8 d;T -14,-17,0/-29,-29,0/-34,-8,0/-24,5,0 1.6 a;C 23 11 3 3 6 m
 pulse_oximeter|#AE728D|#D9CEAA|#C5D6DB|-.10,.62,.08|E 0 6 0 17 10 29 a;E 0 -8 2 17 6 27 w;B 0 -2 24 27 6 5 d;B 0 16 -3 21 2 21 d;B 0 17 -3 17 1 15 v;B -4 18 -3 7 .6 1 w;E 9 16 14 2 1 2 r
 ecg_machine|#6A8EA2|#DED1AB|#C5D6DB|.08,.58,.10|B 0 -13 0 64 22 44 a;B -13 1 -3 27 3 26 d;B -13 3 -3 22 1 20 v;B 19 1 1 20 3 25 w;KEYS 13 4 9 3 4 5 5 d;B 0 -12 33 39 2 25 w;T -18,-10,24/-25,-17,35/-35,-12,31 1.5 r;T -8,-10,24/-14,-23,37/-26,-25,31 1.5 b;T 5,-10,24/8,-26,36/23,-22,31 1.5 d;T -12,-10,32/-7,-10,32/-4,-10,27/-1,-10,36/3,-10,32 .8 r
 defibrillator|#D4AF43|#557E98|#C5D6DB|-.08,.34,.10|B 0 -7 0 62 37 37 a;B -8 0 20 31 22 2 d;B -8 0 22 25 16 1 v;E 21 4 20 5 5 2 w;T -12,13,0/-12,26,0/12,26,0/12,13,0 3 d;B -24 18 -5 13 9 19 d;B 24 18 -5 13 9 19 d;T -26,12,6/-39,-10,10/-34,-28,13 1.8 d;T 26,12,6/39,-10,10/34,-28,13 1.8 d;B -34 -30 13 17 6 23 m;B 34 -30 13 17 6 23 m
nebulizer|#8F7CA6|#D8C49B|#C5D6DB|.08,.32,.08|B -21 -23 0 37 18 33 a;G -34 -19 18 8 1 4 0 1 11 1 d;E -16 -21 18 4 4 1 w;T -1,-23,0/18,-36,0/27,-14,0/19,-5,0 1.6 v;C 19 3 0 6 18 v;MASK 19 25 0 12 16 v;C 19 14 0 4 5 w
 oxygen_mask|#86B4C1|#5E8A9E|#C5D6DB|-.12,.25,.10|MASK 0 5 0 21 30 a;C 0 -31 0 5 10 w;T 0,-35,0/0,-45,0/17,-48,0 2.2 v;T -19,7,-3/-29,7,-23/29,7,-23/19,7,-3 1.5 w;E -10 5 0 3 3 1 d;E 10 5 0 3 3 1 d
iv_stand|#6E919F|#D2B173|#C5D6DB|-.06,.24,.10|R 0 -30 0 0 44 0 3 m;R -22 37 0 22 37 0 2 m;T -22,37,0/-25,33,0/-22,29,0/-18,31,0 1.5 m;T 22,37,0/25,33,0/22,29,0/18,31,0 1.5 m;J 0 -27 0 5 24 2 a;B -18 13 0 19 29 5 v;C -18 -5 0 3 6 w;T -18,-8,0/-24,-19,0/-18,-35,0 1.2 v
infusion_pump|#62978F|#DBC797|#C5D6DB|.08,.22,.08|B 0 0 0 35 47 25 a;B 0 13 14 27 15 2 d;B 0 13 16 22 10 1 v;B -7 -10 14 13 22 3 w;E 11 -11 15 5 5 2 d;T -7,26,0/-13,37,0/-12,45,0 1.6 v;T -7,-25,0/-15,-35,0/0,-44,0 1.6 v;R 0 -34 -17 0 36 -17 2 m;B 0 0 -15 9 12 7 m
surgical_tray|#C0CED3|#5D8C9C|#CAD8DD|.08,.78,.10|B 0 -9 0 68 3 43 m;B -34 -2 0 3 15 46 m;B 34 -2 0 3 15 46 m;B 0 -2 -22 68 15 3 m;B 0 -2 22 68 15 3 m;B -12 -5 0 17 2 31 w;R 11 -6 -13 11 -6 14 1.5 m;O 11 -6 15 4 1 m xz
kidney_dish|#B9C9D0|#5C8198|#CAD8DE|-.08,.74,.10|KIDNEY 34 22 12
 ambulance_stretcher|#BC795D|#D7BD86|#C5D6DB|.06,.40,.10|B 0 3 0 78 6 35 a;P -34,6/-35,28/-24,29/-13,7 32 a;R -33 -1 -16 22 -28 -16 2.5 m;R 22 -1 -16 -22 -28 -16 2.5 m;R -33 -1 16 22 -28 16 2.5 m;R 22 -1 16 -22 -28 16 2.5 m;W -22,22 -31 19 6 2.5;R -31 12 -21 28 12 -21 2 m;R -31 12 21 28 12 21 2 m;B 8 7 0 5 2 36 d
 hospital_bed|#7C91A9|#E0D3B3|#C5D6DB|-.04,.42,.10|B 0 -3 0 79 9 42 w;B -39 8 0 5 36 44 a;B 39 2 0 5 24 44 a;B -22 5 0 23 5 35 w;B 10 5 0 30 3 37 b;R -29 -8 -17 -29 -28 -17 2.5 m;R 29 -8 -17 29 -28 -17 2.5 m;R -29 -8 17 -29 -28 17 2.5 m;R 29 -8 17 29 -28 17 2.5 m;W -29,29 -32 20 5 2;R -30 16 -22 22 16 -22 2 m;R -30 16 22 22 16 22 2 m;G -24 9 23 8 1 6 0 1 14 1 m
cervical_collar|#DED0AC|#5A8399|#C5D6DB|.10,.54,.10|COLLAR 24;B 0 7 22 19 5 4 w;B -12 -2 20 5 17 4 w;B 12 -2 20 5 17 4 w;B 0 -10 20 25 4 4 w
hearing_aid|#B68C6A|#69899E|#C5D6DB|-.18,.20,.08|T -8,-23,0/-13,-9,0/-12,13,0/-5,24,0/5,24,0 6 a;T 5,24,0/17,28,0/27,17,0/25,-4,0 2.4 v;E 24 -8 0 6 8 5 w;B -12 5 5 3 12 1 d;E -9 -19 4 2 2 1 m
'''
_MEDICAL_MAP={}
for row in _MEDICAL_ROWS.strip().splitlines():
    key,main,second,metal,pose,recipe=row.strip().split('|');_MEDICAL_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
assert set(_MEDICAL_MAP)==set(_GROUPS['healthcare'])
for key,(main,*_) in _MEDICAL_MAP.items():COLORS[key]=main
_PRE_MEDICAL_GEOMETRY=geometry

def _medical_kidney(b,rx,rz,depth):
    n=64;outline=[]
    for t in np.linspace(0,math.tau,n,endpoint=False):s=math.sin(t);outline.append((rx*math.cos(t),rz*s*(1-.63*max(0,s)**4)))
    rings=[[(x*.86,-depth,z*.86) for x,z in outline],[(x,2,z) for x,z in outline],[(x*.92,2,z*.92) for x,z in outline],[(x*.78,-depth+2,z*.78) for x,z in outline]];vs=[];ix=[]
    for k in range(3):
        for i in range(n):
            q=np.array([rings[k][i],rings[k][(i+1)%n],rings[k+1][(i+1)%n],rings[k+1][i]])
            for ids in ((0,1,2),(0,2,3)):
                tri=q[list(ids)];norm=np.cross(tri[1]-tri[0],tri[2]-tri[0]);norm/=np.linalg.norm(norm);start=len(vs);vs.extend([(*p,*norm) for p in tri]);ix.extend((start,start+1,start+2))
    b.add((np.array(vs,dtype='f4'),np.array(ix,dtype='u4')),c='m');_tool_prism(b,[(x*.78,z*.78) for x,z in outline],1,'m');vv=b.parts[-1][0][0];rot=np.array(((1,0,0),(0,0,-1),(0,1,0)));vv[:,:3]=vv[:,:3]@rot.T+(0,-depth+2,0);vv[:,3:]=vv[:,3:]@rot.T

def _medical_geometry(spec):
    main,second,metal,pose,recipe=_MEDICAL_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),t=_linear('#B58C5A'),w=_linear(second),b=_linear('#729AAD'),g=_linear('#C8A05B'),m=_linear(metal),d=_linear('#2C4451'),v=_linear('#92BBC4'),r=_linear('#C36566'))
    for command in recipe.split(';'):
        a=command.split();op=a[0]
        if op=='KEYS':
            x,y,z,nx,ny,sx,sz=map(float,a[1:8]);c=a[8]
            for i in range(int(nx)):
                for j in range(int(ny)):b.B((x+i*sx,y+j*.2,z-j*sz),(sx*.6,2,sz*.6),c)
        elif op=='CRUTCH':
            z=float(a[1]);b.add(b.tube([(-10,30,z),(-10,1,z),(0,-16,z),(0,-41,z)],2.2,False,12),c='m');b.add(b.tube([(10,30,z),(10,1,z),(0,-16,z)],2.2,False,12),c='m');b.B((0,32,z),(29,8,13),'a');b.R((-10,12,z),(10,12,z),3,'a');b.E((0,-42,z),(4,4,4),'d')
        elif op=='CONE':
            x,y,z,base,tip,length=map(float,a[1:7]);b.L((0,0,0),[(0,-length/2),(base,-length/2),(tip,length/2),(0,length/2)],a[7]);vv=b.parts[-1][0][0];rot=np.array(((0,1,0),(-1,0,0),(0,0,1)));vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='MASK':
            x,y,z,rx,ry=map(float,a[1:6]);_care_bowl(b,np.array((x,y,z)),rx,ry,rx*.55,a[6],True);b.E((x,y+ry*.60,z),(rx*.28,ry*.4,rx*.22),a[6])
        elif op=='KIDNEY':_medical_kidney(b,*map(float,a[1:4]))
        elif op=='COLLAR':
            r=float(a[1]);b.L((0,0,0),[(r*.55,-16),(r,-16),(r*.9,16),(r*.7,20),(r*.62,18),(r*.8,-13),(r*.55,-13)],'a');vv,ix=b.parts[-1][0];tri=ix.reshape(-1,3);mid=vv[tri,:3].mean(1);keep=~((mid[:,2]>r*.6)&(np.abs(mid[:,0])<8)&(mid[:,1]>-9)&(mid[:,1]<8));b.parts[-1]=((vv,tri[keep].reshape(-1).copy()),*b.parts[-1][1:])
        elif op=='W':
            xs=list(map(float,a[1].split(',')));y,z,r,t=map(float,a[2:6])
            for x in xs:
                for zz in (-z,z):
                    b.O((x,y,zz),r,t,'d','xy');b.O((x,y,zz),r*.7,.9,'m','xy');b.E((x,y,zz),(r*.16,r*.16,t),'m')
                    for angle in np.linspace(0,math.tau,10,endpoint=False):b.R((x,y,zz),(x+r*.7*math.cos(angle),y+r*.7*math.sin(angle),zz),.6,'m')
        elif op=='J':
            x,y,z,n,r,t=map(float,a[1:7]);c=a[7]
            for angle in np.linspace(0,math.tau,int(n),endpoint=False):end=(x+r*math.cos(angle),y-6,z+r*math.sin(angle));b.R((x,y,z),end,t,c);b.E((end[0],end[1]-2,end[2]),(3,3,3),'d')
        elif op=='P':_tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
        else:_parse(b,command)
    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (vv,ix),tint,mm,rr in b.parts:
        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        mm,rr=(.65,.28) if tint==b.colors['m'] else (.025,.49)
        out.append(((vv,ix),tint,mm,rr))
    return out

def geometry(spec,color,base_parts):return _medical_geometry(spec) if spec.key in _MEDICAL_MAP else _PRE_MEDICAL_GEOMETRY(spec,color,base_parts)
CANDIDATE_REVISION='46.visual.2.medical.complete'

# Built structures: open spans, actual roof surfaces, hemispheres and water paths.
_ARCH_ROWS=r'''
tower_crane|#D5A33D|#506F8A|#C5D6DB|-.03,.32,.10|LATTICE 0 -31 0 8 69 a;BEAM -35 29 0 57 29 0 9 a;R 0 45 0 -35 29 0 1.1 m;R 0 45 0 57 29 0 1.1 m;R 0 37 0 0 45 0 1.5 m;B -31 24 0 17 13 18 d;B 7 24 8 12 9 13 w;R 47 28 0 47 -11 0 1.2 m;T 47,-11,0/47,-19,0/53,-19,0/55,-14,0 1.7 m;B 0 -34 0 31 7 31 m
wind_turbine|#E2DCCE|#3F8298|#C5D6DC|.06,.30,.08|L 0 0 0 0,-44/6,-44/3,26/0,26 a;E 0 27 -3 8 5 13 a;E 0 27 8 5 5 4 w;BLADE 0 27 10 3 38 a;C 0 -45 0 12 3 w
water_wheel|#9D7749|#4C8497|#C4D5DA|.10,.25,.08|WHEEL 0 0 0 32 14 20 a;R 0 0 -19 0 0 19 5 m;B -22 -39 0 11 13 27 w;B 22 -39 0 11 13 27 w
 windmill|#C6B99A|#5B8295|#C5D6DA|-.04,.30,.08|L 0 0 0 0,-35/19,-35/11,22/0,34 a;SAILS 0 17 17 37 w;B 0 -21 19 9 18 2 d;L 0 0 0 0,22/15,22/0,35 d
 lighthouse|#C47159|#E3DAC2|#C5D6DB|.06,.26,.08|L 0 0 0 0,-39/17,-39/14,-18/0,-18 a;L 0 0 0 0,-18/14,-18/11,5/0,5 w;L 0 0 0 0,5/11,5/9,24/0,24 a;C 0 25 0 16 4 w;C 0 36 0 11 17 v;L 0 0 0 0,44/17,44/0,53 w;O 0 29 0 15 1 m xz;R -10 29 -7 -10 43 -7 1.1 m;R 10 29 -7 10 43 -7 1.1 m;R -10 29 7 -10 43 7 1.1 m;R 10 29 7 10 43 7 1.1 m;B 0 -27 17 8 14 1 d
water_tower|#668CA4|#D3B26D|#C4D5DA|-.06,.30,.10|L 0 0 0 0,0/22,4/22,29/14,34/0,38 a;R -14 -37 -14 -14 5 -14 2.5 m;R 14 -37 -14 14 5 -14 2.5 m;R -14 -37 14 -14 5 14 2.5 m;R 14 -37 14 14 5 14 2.5 m;R -14 -32 -14 14 -1 -14 1.5 w;R 14 -32 -14 -14 -1 -14 1.5 w;R -14 -32 14 14 -1 14 1.5 w;R 14 -32 14 -14 -1 14 1.5 w;R 17 -35 14 17 31 14 1 m;G 17 -31 14 1 15 0 4 7 1 2 m
 pagoda|#BCC6BD|#7D8B89|#C5D6DB|.04,.28,.10|B 0 -35 0 49 7 43 w;B 0 -27 0 39 8 35 a;B 0 -17 0 27 13 25 a;HIP 0 -11 0 43 39 8 w;B 0 2 0 21 13 20 a;HIP 0 8 0 36 33 8 w;B 0 21 0 17 11 16 a;HIP 0 26 0 29 27 8 w;R 0 35 0 0 46 0 2 a;O 0 38 0 6 1 a xz
 torii|#BC5A48|#344B58|#C5D6DB|-.04,.24,.08|R -22 -40 0 -19 27 0 4 a;R 22 -40 0 19 27 0 4 a;B 0 18 0 59 5 7 a;T -37,31,0/-25,27,0/25,27,0/37,31,0 4.5 w;B 0 23 0 6 14 5 a;C -22 -38 0 6 6 d;C 22 -38 0 6 6 d
triumphal_arch|#D6CEB7|#698999|#C5D6DB|-.04,.24,.10|B -25 -8 0 16 58 23 a;B 25 -8 0 16 58 23 a;ARCH 0 5 0 17 17 5 a;B 0 32 0 69 15 27 w;B -25 -39 0 21 7 28 a;B 25 -39 0 21 7 28 a;R -28 -32 13 -28 20 13 2 w;R -21 -32 13 -21 20 13 2 w;R 21 -32 13 21 20 13 2 w;R 28 -32 13 28 20 13 2 w;B 0 34 15 27 7 1 d
suspension_bridge|#A76572|#D6B06A|#C5D6DB|.04,.44,.10|B 0 -8 0 102 5 23 a;R -29 -35 -12 -29 37 -12 2.8 m;R -29 -35 12 -29 37 12 2.8 m;R 29 -35 -12 29 37 -12 2.8 m;R 29 -35 12 29 37 12 2.8 m;R -29 29 -12 -29 29 12 2.5 a;R 29 29 -12 29 29 12 2.5 a;SUSPEND -12;SUSPEND 12
 drawbridge|#658A9A|#CEAA68|#C5D6DB|-.04,.48,.10|B -37 -10 0 27 6 29 a;B 37 -10 0 27 6 29 a;RAISED -1;RAISED 1;R -29 -31 -14 -29 26 -14 2.8 m;R -29 -31 14 -29 26 14 2.8 m;R 29 -31 -14 29 26 -14 2.8 m;R 29 -31 14 29 26 14 2.8 m;R -29 25 -14 -4 8 -14 1 w;R 29 25 14 4 8 14 1 w
igloo|#D4DFD9|#6F9EAE|#C5D6DB|.04,.32,.10|DOME 0 -29 0 33 31 1 a;ARCH 0 -20 35 12 19 4 a;R -12 -29 26 -12 -20 26 4 a;R 12 -29 26 12 -20 26 4 a;R -12 -29 43 -12 -20 43 4 a;R 12 -29 43 12 -20 43 4 a;ARCH 0 -20 26 12 19 4 a;B 0 -30 36 30 3 23 a;O 0 -13 0 27 .6 w xz
castle|#B09F8B|#9B5864|#C5D6DB|-.04,.34,.12|CASTLE 31;B -15 -15 19 16 32 9 a;B 15 -15 19 16 32 9 a;ARCH 0 -5 19 7 12 4 a;B 0 8 19 43 12 9 a;G -19 19 19 7 1 6 0 4 8 9 a
pyramid|#C29E62|#5C8295|#C5D6DB|.03,.28,.55|PYRAMID 39 66;B 0 -31 0 80 4 80 a;P -5,-30/5,-30/5,-16/0,-11/-5,-16 2 d
 observatory|#D4D3C6|#5A7C98|#C5D6DC|.06,.30,.08|L 0 0 0 0,-35/29,-35/29,3/27,3/27,-32/0,-32 a;DOME 0 3 0 30 29 2 m;R 0 8 0 0 32 35 4 w;B 0 -17 29 10 23 2 d;O 0 3 0 30 1.5 w xz
radio_telescope|#A8BEC5|#CFA861|#C5D6DB|-.06,.36,.10|R 0 -5 0 -22 -38 -13 2.5 w;R 0 -5 0 22 -38 -13 2.5 w;R 0 -5 0 0 -38 22 2.5 w;R 0 -5 0 0 12 0 5 m;DISH 0 12 0 36 19 a;R -30 25 0 0 46 0 1.5 m;R 30 25 0 0 46 0 1.5 m;R 0 25 -30 0 46 0 1.5 m;E 0 47 0 4 4 4 d
 oil_derrick|#A96750|#647E8D|#C5D6DB|.06,.28,.08|DERRICK 0 -36 0 19 79 a;R 0 -38 0 0 43 0 2 m;B 29 -29 0 22 15 29 w;B 29 -27 16 12 8 1 d;B 0 -40 0 49 5 49 m
cooling_tower|#B8BDB5|#627D8D|#C5D6DB|-.06,.30,.08|L 0 0 0 26,-26/19,-8/15,12/19,35/23,43/21,43/17,35/13,12/17,-8/24,-26 a;PILLARS 25 -35 -26 12 m;O 0 43 0 22 1 w xz
 grain_silo|#6D87AC|#D3AE67|#C5D6DB|.06,.30,.08|L 0 0 0 0,-36/23,-36/23,25/0,42 a;O 0 -23 0 23 1 m xz;O 0 -9 0 23 1 m xz;O 0 5 0 23 1 m xz;O 0 19 0 23 1 m xz;C 30 -4 0 3 66 m;R 30 30 0 0 41 0 2 m;B 0 -23 24 12 19 2 w
solar_panel|#456B97|#D5BB80|#C5D6DB|.04,.30,.10|B 0 9 0 71 49 3 a;GRIDXY 64 43 8 6 w;R -25 -14 -2 -25 -35 -20 2 m;R 25 -14 -2 25 -35 -20 2 m;R -25 15 -3 -25 -35 0 2 m;R 25 15 -3 25 -35 0 2 m;B 0 -36 -10 62 3 27 m
greenhouse|#80AFAF|#D9D6BC|#C5D6DB|.06,.38,.10|B -29 -4 0 2 40 47 a;B 29 -4 0 2 40 47 a;B 0 -4 -24 58 40 2 a;ROOFGABLE 0 16 0 61 52 25 a;R -30 -24 -25 -30 18 -25 1.7 m;R 30 -24 -25 30 18 -25 1.7 m;R -30 -24 25 -30 18 25 1.7 m;R 30 -24 25 30 18 25 1.7 m;B -18 -4 25 23 40 2 a;B 18 -4 25 23 40 2 a;B 0 13 25 13 7 2 a;R -7 -25 26 -7 9 26 1.5 w;R 7 -25 26 7 9 26 1.5 w;G -24 -4 26 9 1 6 0 1 39 1 m
 gazebo|#B8915A|#4F8A87|#C5D6DB|.04,.36,.10|GAZEBO 30;L 0 0 0 0,17/38,17/0,40 w;O 0 16 0 31 2 a xz
barn|#AB594C|#4D657A|#C5D6DB|.04,.32,.10|B -28 -8 0 4 42 47 a;B 28 -8 0 4 42 47 a;B 0 -8 -23 56 42 4 a;ROOFGABLE 0 13 0 65 55 27 w;B -19 -8 25 18 41 3 a;B 19 -8 25 18 41 3 a;B 0 12 25 23 8 3 a;B -6 -10 26 11 37 2 a;B 6 -10 26 11 37 2 a;R -11 -27 28 11 7 28 1.5 m;R 11 -27 28 -11 7 28 1.5 m;G -24 -8 27 9 1 6 0 1 38 1 w
watermill|#A47B50|#628998|#C5D6DB|-.04,.38,.10|B 0 -9 -4 47 37 36 a;ROOFGABLE 0 10 -4 58 46 23 d;WHEEL 0 -10 24 27 12 13 w;R 0 -10 16 0 -10 34 4 m;B -13 -10 -24 9 19 2 d;B 16 -2 15 10 11 1 v
 quonset_hut|#688B9C|#D4B678|#C5D6DB|.06,.38,.10|BARREL 31 31 67 a;ARCH 0 -26 34 31 1 1.5 m;B 0 -28 0 67 4 71 m;R -31 -26 0 31 -26 0 1.5 m
truss_bridge|#668C8F|#D4B16B|#C5D6DB|.06,.46,.10|B 0 -15 0 106 5 25 w;TRUSS -14 50 22 a;TRUSS 14 50 22 a;B -42 -30 0 13 26 31 m;B 42 -30 0 13 26 31 m
cantilever_bridge|#A86C61|#D0B16C|#C5D6DB|-.04,.44,.10|B 0 -16 0 111 5 25 w;CANT -14;CANT 14;R -31 -39 -15 -31 28 -15 2 m;R -31 -39 15 -31 28 15 2 m;R 31 -39 -15 31 28 -15 2 m;R 31 -39 15 31 28 15 2 m
 aqueduct|#C6BC9D|#5D8F9B|#C5D6DB|.04,.42,.10|B 0 19 0 108 6 21 a;B 0 23 -11 108 7 3 a;B 0 23 11 108 7 3 a;B 0 24 0 104 1 17 b;AQUEDUCT 6 16 15 a
 dam|#B4BDB7|#5C859D|#C5D6DB|.04,.40,.10|B -37 -4 0 14 61 35 a;B 37 -4 0 14 61 35 a;B 0 -24 0 64 18 39 a;B -20 10 0 8 34 27 a;B 0 10 0 8 34 27 a;B 20 10 0 8 34 27 a;B 0 30 0 89 6 43 w;B 0 19 -26 72 2 24 b;SPILL -20;SPILL 0;SPILL 20
 lock_gate|#658376|#D1AE69|#C5D6DB|.04,.56,.10|B 0 -26 0 79 4 65 a;B -39 -5 0 5 43 65 w;B 39 -5 0 5 43 65 w;B 0 -13 0 72 1 61 b;GATE -1;GATE 1;R -39 18 -31 -39 18 31 1.5 m;R 39 18 -31 39 18 31 1.5 m
weir|#B6B7A3|#558B9A|#C5D6DB|.06,.67,.10|B 0 -22 0 83 7 65 a;B 0 -5 -17 79 27 18 a;B 0 -13 2 79 12 19 a;B 0 -18 21 79 5 19 a;B 0 8 -23 79 1 25 b;B 0 5 -10 79 2 9 b;B 0 -7 3 79 2 18 b;B 0 -14 22 79 1 19 b
harbor_breakwater|#A6AEA8|#5A8297|#C5D6DB|.04,.50,.12|B 0 -25 0 98 9 43 a;TETRA -39 -12 -12;TETRA -13 -12 -12;TETRA 13 -12 -12;TETRA 39 -12 -12;TETRA -26 -12 13;TETRA 0 -12 13;TETRA 26 -12 13;R 42 -16 0 42 20 0 2 m;C 42 23 0 5 6 w
stupa|#D8C9A4|#B78E51|#C5D6DB|.04,.30,.08|C 0 -34 0 33 6 a;C 0 -27 0 29 7 a;DOME 0 -24 0 26 25 0 a;B 0 6 0 15 13 15 w;R 0 12 0 0 44 0 2 g;L 0 0 0 0,14/15,14/8,18/0,18 g;L 0 0 0 0,25/11,25/6,29/0,29 g;L 0 0 0 0,36/7,36/3,40/0,40 g
minaret|#6D9EAA|#D2C49F|#C5D6DB|-.04,.24,.08|C 0 -37 0 17 5 w;L 0 0 0 0,-34/11,-34/9,14/0,14 a;C 0 12 0 16 4 w;O 0 18 0 15 1 m xz;PILLARS 14 14 21 12 m;C 0 29 0 7 23 a;L 0 0 0 0,39/9,39/0,53 g;O 0 -11 0 10 1 w xz;O 0 0 0 10 1 w xz
bell_tower|#A8644F|#5B8C8C|#C5D6DB|.04,.30,.08|B -18 -13 -14 8 52 8 a;B 18 -13 -14 8 52 8 a;B -18 -13 14 8 52 8 a;B 18 -13 14 8 52 8 a;B 0 -37 0 49 6 39 w;B 0 17 0 47 7 39 a;HIP 0 21 0 55 49 23 w;L 0 0 0 0,-8/13,-8/9,-4/7,9/3,14/0,14 g;R 0 14 0 0 20 0 2 m;E 0 -6 0 2 8 2 m;ARCH 0 3 17 14 1 3 a
triumphal_column|#BD9A87|#D6C7A3|#C5D6DB|-.04,.28,.08|B 0 -38 0 37 7 37 a;B 0 -30 0 29 9 29 a;C 0 0 0 8 53 w;COLUMN 8 50;B 0 29 0 25 6 25 a;E 0 40 0 7 9 6 g;R -4 37 0 -11 30 0 1.6 g;R 4 37 0 13 44 0 1.6 g
 obelisk|#9B7563|#D1B274|#C5D6DB|.04,.30,.28|B 0 -39 0 33 7 33 a;OBELISK 12 6 70;PYRAMIDION 6 10
geodesic_dome|#7C9FA8|#D6C49B|#C5D6DB|.04,.34,.10|GEODESIC 35;O 0 -24 0 35 2 m xz;B 0 -27 0 72 4 72 w
 yurt|#DDD2B6|#A46F56|#C5D6DB|.04,.38,.10|YURT 29;L 0 0 0 6,9/31,9/8,32/6,32 w;O 0 33 0 7 1.5 m xz;B -8 -13 29 4 28 4 w;B 8 -13 29 4 28 4 w;B 0 3 29 19 4 4 w;G -24 -6 26 3 1 6 0 1 25 1 w;G 12 -6 26 3 1 6 0 1 25 1 w
sod_house|#A6855E|#638C56|#C5D6DB|.04,.40,.10|B -27 -10 0 5 36 43 a;B 27 -10 0 5 36 43 a;B 0 -10 -23 58 36 5 a;B -18 -10 23 18 36 5 a;B 18 -10 23 18 36 5 a;B 0 6 23 21 6 5 a;B 0 13 0 67 10 55 w;B 0 19 0 61 3 51 w;B -18 -2 26 12 11 1 v;B 18 -2 26 12 11 1 v;B 0 -15 25 15 25 2 d;B 19 27 -12 9 25 9 m
'''
_ARCH_MAP={}
for row in _ARCH_ROWS.strip().splitlines():
    key,main,second,metal,pose,recipe=row.strip().split('|');_ARCH_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
assert set(_ARCH_MAP)==set(_GROUPS['architecture'])
for key,(main,*_) in _ARCH_MAP.items():COLORS[key]=main
_PRE_ARCH_GEOMETRY=geometry

def _arch_dome(b,p,r,h,cut,c):
    vs=[];ix=[];rows=16;cols=48
    for j in range(rows):
        for i in range(cols):
            phi=(j+.5)/rows*math.pi/2;theta=(i+.5)/cols*math.tau
            if cut==2 and abs(theta-math.pi/2)<.18:continue
            if cut==1 and abs(theta-math.pi/2)<.36 and phi<.65:continue
            pts=[]
            for v,u in ((j,i),(j,i+1),(j+1,i+1),(j+1,i)):
                ph=min(v/rows*math.pi/2,math.pi/2-.001);th=u/cols*math.tau;pos=np.array((r*math.cos(ph)*math.cos(th),h*math.sin(ph),r*math.cos(ph)*math.sin(th)));normal=np.array((pos[0]/r**2,pos[1]/h**2,pos[2]/r**2));normal/=np.linalg.norm(normal);pts.append((* (pos+np.array(p)),*normal))
            start=len(vs);vs+=pts;ix.extend((start,start+1,start+2,start,start+2,start+3))
    b.add((np.array(vs,dtype='f4'),np.array(ix,dtype='u4')),c=c)

def _arch_roof(b,p,width,depth,h,c):
    vs=[];ix=[];n=12
    for i in range(n):
        for j in range(n):
            start=len(vs)
            for x,z in ((i,j),(i+1,j),(i+1,j+1),(i,j+1)):
                u=x/n*2-1;v=z/n*2-1;lift=3*abs(u*v)**4;y=h*(1-max(abs(u),abs(v)))+lift;eps=.0001
                def yy(uu,vv):return h*(1-max(abs(uu),abs(vv)))+3*abs(uu*vv)**4
                du=(yy(u+eps,v)-yy(u-eps,v))/(eps*width);dv=(yy(u,v+eps)-yy(u,v-eps))/(eps*depth);normal=np.array((-du,1,-dv));normal/=np.linalg.norm(normal);vs.append((p[0]+u*width/2,p[1]+y,p[2]+v*depth/2,*normal))
            ix.extend((start,start+1,start+2,start,start+2,start+3))
    b.add((np.array(vs,dtype='f4'),np.array(ix,dtype='u4')),c=c)

def _arch_geometry(spec):
    main,second,metal,pose,recipe=_ARCH_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),t=_linear('#AF8351'),w=_linear(second),b=_linear('#588DAB'),g=_linear('#BF9957'),m=_linear(metal),d=_linear('#2C444F'),v=_linear('#82B0B9'),r=_linear('#B76A56'))
    for command in recipe.split(';'):
        a=command.split();op=a[0]
        if op=='DOME':x,y,z,r,h,cut=map(float,a[1:7]);_arch_dome(b,(x,y,z),r,h,int(cut),a[7])
        elif op=='HIP':x,y,z,w,d,h=map(float,a[1:7]);_arch_roof(b,(x,y,z),w,d,h,a[7])
        elif op=='ARCH':
            x,y,z,r,depth,t=map(float,a[1:7]);c=a[7]
            for zz in (z-depth/2,z+depth/2):pts=[(x+r*math.cos(t),y+r*math.sin(t),zz) for t in np.linspace(0,math.pi,33)];b.add(b.tube(pts,t,False,12),c=c)
        elif op in ('LATTICE','DERRICK'):
            x,y,z,w,h=map(float,a[1:6]);c=a[6];levels=7
            for i in range(levels):
                low=y+i*h/levels;high=y+(i+1)*h/levels;s0=w*(1-.82*i/levels) if op=='DERRICK' else w;s1=w*(1-.82*(i+1)/levels) if op=='DERRICK' else w
                for xx,zz in ((-1,-1),(-1,1),(1,-1),(1,1)):b.R((x+xx*s0,low,z+zz*s0),(x+xx*s1,high,z+zz*s1),1.5,c)
                for zz in (-1,1):b.R((x-s0,low,z+zz*s0),(x+s1,high,z+zz*s1),1,c);b.R((x+s0,low,z+zz*s0),(x-s1,high,z+zz*s1),1,c)
        elif op=='BEAM':
            x0,y0,z0,x1,y1,z1,w=map(float,a[1:8]);c=a[8]
            for zz in (-w/2,w/2):b.R((x0,y0,z0+zz),(x1,y1,z1+zz),1.5,c);b.R((x0,y0+w,z0),(x1,y1+w,z1),1.5,c)
            for x in np.arange(x0,x1,8):b.R((x,y0,-w/2),(x+7,y0+w,0),1,c);b.R((x+7,y0+w,0),(x,y0,w/2),1,c)
        elif op=='BLADE':
            x,y,z,n,r=map(float,a[1:6]);c=a[6]
            for ang in np.linspace(0,math.tau,int(n),endpoint=False):_tool_prism(b,[(3,-2),(r*.55,-4),(r,-1),(r,1),(r*.5,2),(3,3)],1.5,c);vv=b.parts[-1][0][0];rot=np.array(((math.cos(ang),-math.sin(ang),0),(math.sin(ang),math.cos(ang),0),(0,0,1)));vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='WHEEL':
            x,y,z,r,n,depth=map(float,a[1:7]);c=a[7];b.O((x,y,z-depth/2),r,2.5,c,'xy');b.O((x,y,z+depth/2),r,2.5,c,'xy')
            for ang in np.linspace(0,math.tau,int(n),endpoint=False):
                b.R((x,y,z),(x+r*math.cos(ang),y+r*math.sin(ang),z),1.7,c);b.B((0,0,0),(6,9,depth),c);vv=b.parts[-1][0][0];rot=np.array(((math.cos(ang),-math.sin(ang),0),(math.sin(ang),math.cos(ang),0),(0,0,1)));vv[:,:3]=vv[:,:3]@rot.T+(x+r*math.cos(ang),y+r*math.sin(ang),z);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='SAILS':
            x,y,z,r=map(float,a[1:5]);c=a[5]
            for angle in np.linspace(0,math.tau,4,endpoint=False):
                rot=np.array(((math.cos(angle),-math.sin(angle),0),(math.sin(angle),math.cos(angle),0),(0,0,1)));start=len(b.parts)
                for yy in (-4,4):b.R((5,yy,0),(r,yy,0),1,c)
                for xx in np.linspace(6,r,7):b.R((xx,-4,0),(xx,4,0),1,c)
                for part in b.parts[start:]:vv=part[0][0];vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='SUSPEND':
            z=float(a[1]);pts=[(-51,-5,z),(-29,36,z)]+[(x,5+31*(x/29)**2,z) for x in np.linspace(-28,28,25)]+[(29,36,z),(51,-5,z)];b.add(b.tube(pts,1,False,10),c='m')
            for x in np.linspace(-26,26,14):b.R((x,-5,z),(x,5+31*(x/29)**2,z),.75,'m')
        elif op=='RAISED':
            sign=float(a[1]);b.B((sign*15,-5,0),(29,4,25),'w');vv=b.parts[-1][0][0];pivot=np.array((sign*30,-5,0));angle=-sign*.60;rot=np.array(((math.cos(angle),-math.sin(angle),0),(math.sin(angle),math.cos(angle),0),(0,0,1)));vv[:,:3]=(vv[:,:3]-pivot)@rot.T+pivot;vv[:,3:]=vv[:,3:]@rot.T
        elif op=='CASTLE':
            r=float(a[1]);b.B((0,-17,-19),(64,35,10),'a');b.B((-31,-17,0),(10,35,38),'a');b.B((31,-17,0),(10,35,38),'a')
            for x in (-r,r):
                for z in (-22,22):b.C((x,-1,z),10,69,'a');b.L((x,0,z),[(0,34),(14,34),(0,52)],'w')
        elif op=='PYRAMID':
            r,h=map(float,a[1:3]);corners=[(-r,-29,-r),(r,-29,-r),(r,-29,r),(-r,-29,r)]
            for i in range(4):_sport_face(b,[corners[i],corners[(i+1)%4],(0,-29+h,0)],'a')
        elif op=='DISH':
            x,y,z,r,h=map(float,a[1:6]);c=a[6];b.L((0,0,0),[(0,0),(r*.3,h*.08),(r*.6,h*.34),(r,h),(r-.8,h+1),(r*.6,h*.34+1),(r*.3,h*.08+1),(0,1)],c);vv=b.parts[-1][0][0];angle=.35;rot=np.array(((1,0,0),(0,math.cos(angle),-math.sin(angle)),(0,math.sin(angle),math.cos(angle))));vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='PILLARS':
            r,lo,hi,n=map(float,a[1:5]);c=a[5]
            for angle in np.linspace(0,math.tau,int(n),endpoint=False):b.R((r*math.cos(angle),lo,r*math.sin(angle)),(r*math.cos(angle),hi,r*math.sin(angle)),1.4,c)
        elif op=='GRIDXY':
            w,h,nx,ny=map(float,a[1:5]);c=a[5]
            for xx in np.linspace(-w/2,w/2,int(nx)):b.R((xx,9-h/2,2),(xx,9+h/2,2),.7,c)
            for yy in np.linspace(9-h/2,9+h/2,int(ny)):b.R((-w/2,yy,2),(w/2,yy,2),.7,c)
        elif op=='ROOFGABLE':
            x,y,z,w,d,h=map(float,a[1:7]);c=a[7];_sport_face(b,[(x-w/2,y,z-d/2),(x,y+h,z-d/2),(x,y+h,z+d/2),(x-w/2,y,z+d/2)],c);_sport_face(b,[(x,y+h,z-d/2),(x+w/2,y,z-d/2),(x+w/2,y,z+d/2),(x,y+h,z+d/2)],c);_sport_face(b,[(x-w/2,y,z-d/2),(x+w/2,y,z-d/2),(x,y+h,z-d/2)],c)
        elif op=='GAZEBO':
            r=float(a[1]);b.add(b.lathe([(0,-30),(r+3,-30),(r+3,-25),(0,-25)],8),c='a')
            for ang in np.linspace(0,math.tau,8,endpoint=False):b.R((r*math.cos(ang),-25,r*math.sin(ang)),(r*math.cos(ang),17,r*math.sin(ang)),2.2,'a')
        elif op=='BARREL':
            r,h,length=map(float,a[1:4]);c=a[4]
            for j in range(32):
                ang0=j*math.pi/32;ang1=(j+1)*math.pi/32;_sport_face(b,[(r*math.cos(ang0),-26+h*math.sin(ang0),-length/2),(r*math.cos(ang0),-26+h*math.sin(ang0),length/2),(r*math.cos(ang1),-26+h*math.sin(ang1),length/2),(r*math.cos(ang1),-26+h*math.sin(ang1),-length/2)],c)
            for zz in np.linspace(-length/2,length/2,9):pts=[(r*math.cos(t),-26+h*math.sin(t),zz) for t in np.linspace(0,math.pi,33)];b.add(b.tube(pts,.8,False,8),c='m')
        elif op=='TRUSS':
            z,r,h=map(float,a[1:4]);c=a[4];b.R((-r,-12,z),(r,-12,z),2,c);b.R((-r,-12+h,z),(r,-12+h,z),2,c)
            for i,x in enumerate(np.linspace(-r,r,9)[:-1]):b.R((x,-12 if i%2==0 else -12+h,z),(x+r/4,-12+h if i%2==0 else -12,z),1.6,c)
        elif op=='CANT':
            z=float(a[1]);pts=[(-54,-12,z),(-31,29,z),(-6,-12,z),(6,-12,z),(31,29,z),(54,-12,z)];b.add(b.tube(pts,2,False,10),c='a');b.R((-54,-12,z),(54,-12,z),2,'a')
            for x in (-45,-37,-29,-21,-13,13,21,29,37,45):h=max(0,29-abs(abs(x)-31)*1.7);b.R((x,-12,z),(x,h,z),1.4,'a')
        elif op=='AQUEDUCT':
            n,step,r=map(float,a[1:4]);c=a[4]
            for i in range(int(n)+1):x=(i-n/2)*step;b.B((x,-12,0),(5,47,18),c)
            for i in range(int(n)):x=(i-(n-1)/2)*step;pts=[(x+step*.5*math.cos(t),10+r*.5*math.sin(t),0) for t in np.linspace(0,math.pi,25)];b.add(b.tube(pts,2.5,False,10),c=c)
        elif op=='SPILL':
            x=float(a[1]);_sport_face(b,[(x-7,18,17),(x+7,18,17),(x+7,-32,39),(x-7,-32,39)],'b');b.R((x-8,18,17),(x-8,-32,39),1.5,'a');b.R((x+8,18,17),(x+8,-32,39),1.5,'a')
        elif op=='GATE':
            sign=float(a[1]);start=len(b.parts);b.B((sign*18,0,0),(35,35,4),'a');b.R((sign*35,-16,3),(sign*1,16,3),2,'w');b.R((sign*35,16,3),(sign*1,-16,3),2,'w');pivot=np.array((sign*37,0,0));angle=sign*.48;rot=np.array(((math.cos(angle),0,math.sin(angle)),(0,1,0),(-math.sin(angle),0,math.cos(angle))))
            for part in b.parts[start:]:vv=part[0][0];vv[:,:3]=(vv[:,:3]-pivot)@rot.T+pivot;vv[:,3:]=vv[:,3:]@rot.T
        elif op=='TETRA':
            x,y,z=map(float,a[1:4]);center=np.array((x,y,z));b.E(center,(7,7,7),'a')
            for direction in ((1,1,1),(-1,-1,1),(-1,1,-1),(1,-1,-1)):b.R(center,center+np.array(direction)*10,4.5,'a')
        elif op=='COLUMN':
            r,h=map(float,a[1:3])
            for ang in np.linspace(0,math.tau,16,endpoint=False):b.R((r*math.cos(ang),-h/2,r*math.sin(ang)),(r*math.cos(ang),h/2,r*math.sin(ang)),.7,'a')
        elif op in ('OBELISK','PYRAMIDION'):
            if op=='OBELISK':lo,hi,h=map(float,a[1:4]);p0=[(-lo,-35,-lo),(lo,-35,-lo),(lo,-35,lo),(-lo,-35,lo)];p1=[(-hi,-35+h,-hi),(hi,-35+h,-hi),(hi,-35+h,hi),(-hi,-35+h,hi)];c='a'
            else:lo,h=map(float,a[1:3]);p0=[(-lo,35,-lo),(lo,35,-lo),(lo,35,lo),(-lo,35,lo)];p1=[(0,35+h,0)]*4;c='w'
            for i in range(4):pts=[p0[i],p0[(i+1)%4],p1[(i+1)%4]];pts += [p1[i]] if op=='OBELISK' else [];_sport_face(b,pts,c)
        elif op=='GEODESIC':
            r=float(a[1]);top=np.array((0.,1.,0.));equator=[np.array(p,dtype=float) for p in ((1,0,0),(0,0,1),(-1,0,0),(0,0,-1))];triangles=[(top,equator[i],equator[(i+1)%4]) for i in range(4)]
            for _ in range(2):
                new=[]
                for u,v,w in triangles:a0=(u+v)/np.linalg.norm(u+v);b0=(v+w)/np.linalg.norm(v+w);c0=(w+u)/np.linalg.norm(w+u);new.extend([(u,a0,c0),(a0,v,b0),(c0,b0,w),(a0,b0,c0)])
                triangles=new
            edges=set()
            for tri in triangles:
                pts=[p*r+(0,-24,0) for p in tri];_sport_face(b,pts,'a')
                for i in range(3):edge=tuple(sorted((tuple(np.round(pts[i],4)),tuple(np.round(pts[(i+1)%3],4)))));edges.add(edge)
            for u,v in edges:b.R(u,v,.75,'m')
        elif op=='YURT':
            r=float(a[1]);b.L((0,0,0),[(0,-28),(r,-28),(r,9),(r-1.5,9),(r-1.5,-26),(0,-26)],'a');vv,ix=b.parts[-1][0];tri=ix.reshape(-1,3);mid=vv[tri,:3].mean(1);keep=~((mid[:,2]>r*.8)&(np.abs(mid[:,0])<7)&(mid[:,1]<0));b.parts[-1]=((vv,tri[keep].reshape(-1).copy()),*b.parts[-1][1:])
        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
        elif op=='P':_tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
        else:_parse(b,command)
    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (vv,ix),tint,mm,rr in b.parts:
        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
        mm,rr=(.52,.32) if tint==b.colors['m'] else (.025,.58)
        out.append(((vv,ix),tint,mm,rr))
    return out

def geometry(spec,color,base_parts):return _arch_geometry(spec) if spec.key in _ARCH_MAP else _PRE_ARCH_GEOMETRY(spec,color,base_parts)
CANDIDATE_REVISION='46.visual.2.architecture.complete'


# Street infrastructure: functional openings, circulation mechanisms and surface relief.
_STREET_ROWS=r"""
fire_extinguisher|#DC4B38|#F0DAB1|#BECFD7|-.18,.23,.12|L 0 0 0 0,-36/10,-36/14,-30/14,19/10,27/5,29/0,29 a;B 0 1 14 17 20 1 w;C 0 31 0 4 7 m;R -2 34 0 15 35 0 2.3 d;R -2 38 0 17 40 0 2 a;T 6,30,-2/20,27,-2/23,12,0/24,-17,0/18,-26,0 2 d;R 18 -26 0 13 -34 0 3.5 d;O 4 33 5 4 .8 w xy;R 5 33 6 7 35 6 .5 d
street_lamp|#365C77|#F3D690|#BBCBD2|.06,.30,.13|C 0 -36 0 13 5 m;L 0 0 0 0,-34/6,-34/3,-22/3,32/0,32 a;T 0,29,0/5,39,0/19,43,0/31,39,0 2.5 a;L 31 0 0 0,37/12,37/8,44/0,44 a;E 31 35 0 10 3 8 w;B -4 -26 4 7 11 2 w
traffic_light|#D5A12C|#36494E|#C1CED3|.03,.28,.10|C -22 -36 0 8 4 m;R -22 -34 0 -22 34 0 3 m;R -22 30 0 7 30 0 3 m;B 4 8 0 22 61 13 w;SIGNAL 4 27 8 7 r;SIGNAL 4 8 8 7 g;SIGNAL 4 -11 8 7 v;B 4 8 -8 15 54 3 a
mailbox|#347D9E|#E2C08A|#BDCED3|.04,.36,.12|B 0 -2 0 43 24 32 a;BARRELBOX 21 18 32 a;B 0 -2 17 39 21 2 a;R -17 9 19 17 9 19 1.5 w;B 0 -1 19 9 3 2 m;R 23 -8 2 23 29 2 1.4 m;B 30 26 2 14 10 2 r;B 0 -34 0 8 45 8 t;B 0 -41 0 27 4 24 m
postbox|#C84D42|#EAD6AB|#C1D0D5|.05,.30,.12|L 0 0 0 0,-34/17,-34/17,31/14,38/0,39 a;C 0 -35 0 21 5 m;B 0 21 17 26 4 3 d;B 0 13 17 29 6 3 w;B 0 -12 17 25 28 3 a;R -12 -25 20 12 -25 20 1 m;B 10 -7 20 3 8 2 m;B 0 -4 20 17 3 1 w
fire_hydrant|#E5AE2D|#C85043|#BECFD5|-.08,.30,.14|C 0 -32 0 17 6 m;C 0 -6 0 12 47 a;L 0 0 0 0,16/17,16/17,21/10,30/0,32 a;R -24 -1 0 24 -1 0 7 w;C 0 34 0 4 5 m;R -25 -1 0 -18 -1 0 10 m;R 18 -1 0 25 -1 0 10 m;R 0 0 4 0 0 20 8 a;E 0 0 21 9 9 3 m;T -23,-3,4/-23,-18,5/-12,-23,6/0,-13,8 1 d
vending_machine|#2A8598|#EAC36F|#C2D1D6|.03,.29,.10|B 0 0 0 47 76 29 a;B -8 10 16 28 45 2 d;G -17 -5 19 4 3 6 13 3 9 5 w;B 16 18 17 7 15 3 w;B 16 2 17 3 8 2 d;B 16 -11 18 7 6 2 m;B -7 -27 16 29 10 4 d;B -8 -30 18 27 2 5 m;B -16 -41 0 8 6 20 d;B 16 -41 0 8 6 20 d
atm|#6255A3|#88BFC3|#C1D0D5|-.04,.31,.10|B 0 -18 -4 43 43 31 a;B 0 19 -9 43 34 21 a;B 0 20 3 28 20 3 d;B 0 20 5 23 15 1 w;B 0 -4 16 34 7 23 m;KEYPAD -10 1 20 4 3 6 5;B 0 -26 13 29 5 3 d;B 12 6 16 5 3 4 g;B 0 -42 -2 50 5 36 d
ticket_gate|#3C8392|#D3B26D|#C2D1D5|.03,.47,.10|B -26 -5 0 18 46 62 a;B 26 -5 0 18 46 62 a;B -26 21 0 20 5 64 m;B 26 21 0 20 5 64 m;B -26 24 -12 11 2 18 d;B 26 24 -12 11 2 18 d;B -12 -4 5 10 28 3 w;B 12 -4 5 10 28 3 w;B -26 24 17 12 2 9 v;B 26 24 17 12 2 9 r;R -26 -27 30 -26 -27 -30 2 d;R 26 -27 30 26 -27 -30 2 d
turnstile|#D18743|#385D79|#C3D0D6|.07,.43,.18|B -14 -12 -6 22 47 25 a;B -14 15 -6 28 7 29 w;R -2 4 0 13 4 0 5 m;TRIPODARMS 14 4 0 31;B -14 20 -6 18 3 17 d;B -14 -38 -6 32 5 34 m
parking_meter|#527A98|#E0C67D|#BECED3|-.13,.24,.10|C 0 -36 0 13 5 m;R 0 -34 0 0 10 0 3.5 m;B 0 24 0 26 32 16 a;E 0 40 0 13 6 8 a;B 0 30 9 18 11 2 d;B 0 30 11 14 7 1 w;B -5 15 9 3 7 2 m;E 6 14 9 4 4 2 w;R 6 10 11 6 17 11 .7 d
bollard|#CF7144|#ECD69B|#BCCDD2|.10,.30,.20|L 0 0 0 0,-34/12,-34/8,-24/8,24/6,34/0,35 a;C 0 19 0 8.5 8 w;C 0 -33 0 15 4 m;O 0 1 0 8 .6 m xz
road_sign|#347D66|#EBDBAF|#BFCED4|-.06,.35,.12|R 0 -40 0 0 30 0 3 m;OCTAGON 0 18 0 28 4 a;ARROW -16 17 4 30 w;B 0 -41 0 22 3 22 m
speed_bump|#E2B52D|#394B56|#C0CFD4|.05,.70,.08|B 0 -14 0 87 4 38 d;HUMP 86 35 14 a;B -29 -5 0 12 2 37 d;B 0 -5 0 12 2 37 d;B 29 -5 0 12 2 37 d;E -38 -10 13 2 1 2 m;E 38 -10 13 2 1 2 m
manhole_cover|#686A7C|#A58A62|#C0CDD2|.03,.77,.12|C 0 -4 0 35 7 a;O 0 0 0 32 2 w xz;RADIALGRATE 27 5;R -26 1 0 26 1 0 1 d;R 0 1 -26 0 1 26 1 d;B -19 2 0 7 2 4 d;B 19 2 0 7 2 4 d
drain_grate|#67838B|#D0B27B|#BCCDD2|.12,.74,.08|B -37 -6 0 7 9 48 a;B 37 -6 0 7 9 48 a;B 0 -6 -22 72 9 5 a;B 0 -6 22 72 9 5 a;G -30 -3 0 11 1 6 0 3 3 40 m;B 0 -4 0 71 3 3 w
traffic_cone|#EC7533|#EEE0BA|#BACAD2|-.10,.35,.18|B 0 -34 0 43 5 43 d;L 0 0 0 0,-31/17,-31/11,-8/0,-8 a;L 0 0 0 0,-8/11,-8/8,7/0,7 w;L 0 0 0 0,7/8,7/3,31/0,31 a;O 0 31 0 3 1 m xz
road_barrier|#D8653C|#E9D9B0|#BFCDD3|.04,.35,.13|B 0 13 0 79 15 5 a;STRIPES 13 79 15 5;R -25 6 0 -36 -29 12 2 m;R -25 6 0 -14 -29 -12 2 m;R 25 6 0 14 -29 12 2 m;R 25 6 0 36 -29 -12 2 m;E -31 27 0 5 5 5 g;E 31 27 0 5 5 5 g
guardrail|#A9BEC8|#537C91|#C3D0D4|.03,.43,.10|CORRUGATED 93 0 0;B -31 -20 -4 7 37 9 w;B 31 -20 -4 7 37 9 w;B -31 -38 -4 18 4 20 m;B 31 -38 -4 18 4 20 m;E -31 0 4 2 2 1 d;E 31 0 4 2 2 1 d
pedestrian_signal|#3F657B|#DBB35E|#C0CED4|.05,.24,.13|R -19 -38 0 -19 28 0 3 m;R -19 23 0 0 23 0 2.5 m;B 4 15 0 27 39 13 a;B 4 15 8 22 34 2 d;PERSON 4 15 10;B -19 -38 0 20 4 20 m;B -17 0 4 7 10 4 w
street_name_sign|#357F9E|#E9DAB6|#BFCDD3|-.04,.37,.13|R 0 -41 0 0 38 0 3 m;B -10 22 0 54 14 4 a;B 17 7 -2 51 13 4 w;ARROW -28 22 3 35 w;ARROW 2 7 1 32 a;E 0 40 0 5 5 5 w;B 0 -42 0 23 4 23 m
bus_shelter|#735D9D|#94B9B2|#C0CED4|.03,.43,.10|B 0 29 0 88 6 50 a;R -35 -30 -19 -35 27 -19 2 m;R 35 -30 -19 35 27 -19 2 m;R -35 -30 19 -35 27 19 2 m;R 35 -30 19 35 27 19 2 m;B 0 -1 -20 72 51 2 w;B -35 -1 0 2 51 38 w;B 0 -16 0 59 4 17 t;R -21 -29 0 -21 -18 0 2 m;R 21 -29 0 21 -18 0 2 m;B 25 4 -17 17 31 2 a;B 25 8 -15 12 12 1 g
telephone_booth|#2F7B91|#E2CB9B|#C0CFD4|.04,.34,.10|B 0 -36 0 40 5 36 a;B 0 34 0 44 6 39 a;B 0 40 0 34 6 31 a;R -18 -34 -16 -18 32 -16 2.3 a;R 18 -34 -16 18 32 -16 2.3 a;R -18 -34 16 -18 32 16 2.3 a;R 18 -34 16 18 32 16 2.3 a;B 0 0 -17 35 61 1 v;B -18 0 0 1 61 31 v;B 18 0 0 1 61 31 v;B 0 17 18 36 2 2 a;B 0 -4 18 36 2 2 a;B 0 -24 18 36 2 2 a;R 0 -33 18 0 31 18 1.5 a;B -6 6 -13 14 23 5 w;T -12,17,-9/-16,17,-9/-16,0,-9/-12,0,-9 2.5 d;B 11 -4 20 2 11 2 m
public_drinking_fountain|#319783|#E7D8B7|#C1D0D6|.06,.40,.15|L 0 0 0 0,-34/17,-34/9,-28/7,10/0,10 a;BOWL 0 16 0 28 20 9 m;R 12 19 -9 12 31 -9 2 m;T 12,31,-9/12,35,-5/6,35,-2 2 m;E 6 35 -1 3 2 2 w;R -17 14 -5 -17 23 -5 1.5 m;B 0 -36 0 39 4 32 w;O -2 8 0 4 .8 d xz
bicycle_rack|#C27846|#557D98|#C0CFD4|.04,.62,.12|R -38 -25 -22 -38 -25 22 3 a;R 38 -25 -22 38 -25 22 3 a;R -38 -25 0 38 -25 0 2.5 m;BIKELOOPS 4;B -38 -28 0 12 4 48 w;B 38 -28 0 12 4 48 w
parking_boom_gate|#D4A531|#2F6286|#C1CDD3|-.04,.35,.16|B -30 -12 0 23 46 25 w;B -30 14 0 26 7 29 a;E -30 9 16 9 9 3 m;BOOM -30 13 14 83;B -30 -38 0 34 5 33 m;E -30 26 0 5 5 5 r
speed_camera|#DCA22C|#394D63|#C0CDD4|.06,.30,.14|R -13 -37 -4 -13 5 -4 4 m;B 0 19 0 30 36 23 a;B 0 20 13 25 30 3 d;E 0 27 16 8 8 2 m;E 0 27 18 5 5 1 v;B 0 9 16 16 9 2 w;B 0 40 0 37 5 31 a;R -13 -13 -4 16 -13 -4 2 m;B 16 -13 -4 4 15 13 a;B -13 -39 -4 25 4 24 m
cctv_camera|#D6D5C7|#527B92|#C0CDD4|-.12,.40,.22|B -30 -3 -7 6 31 26 w;R -27 -5 -7 4 -5 -7 3 m;R 4 -5 -7 4 11 -7 2.5 m;B 13 19 -6 43 16 22 a;B 16 30 -6 53 4 29 w;B 36 19 -6 4 18 24 d;E 39 19 -6 1.5 7 7 v;B 4 8 -6 14 5 14 m;R -27 -8 -6 -14 -19 -6 1.5 m
emergency_call_pillar|#D3653F|#E2C384|#BCCDD3|.04,.28,.10|B 0 -1 0 24 76 20 a;B 0 14 11 17 29 3 d;B 0 19 13 13 14 2 w;G -4 21 15 3 3 4 4 1 1 2 d;E 0 0 14 5 5 2 r;B 0 -21 11 15 9 2 w;B 0 40 0 29 7 25 w;E 0 47 0 7 5 6 v;B 0 -41 0 34 5 30 m
sand_bin|#D7B03B|#597B8F|#BECED3|.05,.40,.13|B 0 -10 0 59 34 43 a;HINGEDLID 59 43;B 0 -3 23 30 17 2 w;B -17 -31 0 9 8 31 d;B 17 -31 0 9 8 31 d;SAND 0 8 0
 tree_grate|#477B70|#BCA171|#BFCED2|.06,.77,.15|TREEGRATE 35 12;O 0 0 0 13 2 w xz;B -34 -4 0 4 8 72 a;B 34 -4 0 4 8 72 a;B 0 -4 -34 64 8 4 a;B 0 -4 34 64 8 4 a
utility_pole|#9E7853|#47788F|#BCCDD3|.07,.29,.13|R 0 -43 0 0 38 0 4 t;R -30 28 0 30 28 0 3 t;R -23 16 0 23 16 0 2.5 t;INSULATOR -26 34 0;INSULATOR 0 34 0;INSULATOR 26 34 0;INSULATOR -19 22 0;INSULATOR 19 22 0;C 11 3 -3 10 23 a;R 0 16 -2 11 16 -3 2 m;T -26,37,0/-26,43,0/-8,46,0/0,37,0 1 d;T 26,37,0/26,42,0/15,44,-3/11,15,-3 1 d;B 0 -41 0 21 5 21 m
sewer_vent|#507A8F|#D1B56E|#C2CFD4|-.08,.34,.18|C 0 -33 0 17 6 m;C 0 -3 0 8 55 a;L 0 0 0 0,25/18,25/10,34/0,36 w;VENTS 14 27;O 0 23 0 17 1.5 m xz;B 0 -14 9 9 13 1 w
"""
_STREET_MAP={}
for row in _STREET_ROWS.strip().splitlines():
    key,main,second,metal,pose,recipe=row.strip().split('|');_STREET_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
assert set(_STREET_MAP)==set(_GROUPS['street'])
for key,(main,*_) in _STREET_MAP.items():COLORS[key]=main
_PRE_STREET_GEOMETRY=geometry

def _street_geometry(spec):
    main,second,metal,pose,recipe=_STREET_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),w=_linear(second),m=_linear(metal),d=_linear('#253D4B'),t=_linear('#A27B4D'),g=_linear('#E5B73B'),r=_linear('#E6634E'),v=_linear('#65B4A3'))
    for command in recipe.split(';'):
        a=command.split();op=a[0]
        if op=='SIGNAL':
            x,y,z,r=map(float,a[1:5]);c=a[5];b.E((x,y,z),(r,r,2),c);b.add(b.tube([(x+r*math.cos(t),y+r*math.sin(t),z+2) for t in np.linspace(0,math.pi,20)],1.5,False,10),c='w')
        elif op=='BARRELBOX':
            r,h,depth=map(float,a[1:4]);c=a[4]
            for j in range(24):
                t=j*math.pi/24;u=(j+1)*math.pi/24;_sport_face(b,[(r*math.cos(t),10+h*math.sin(t),-depth/2),(r*math.cos(t),10+h*math.sin(t),depth/2),(r*math.cos(u),10+h*math.sin(u),depth/2),(r*math.cos(u),10+h*math.sin(u),-depth/2)],c)
        elif op=='KEYPAD':
            x,y,z,nx,ny,sx,sz=map(float,a[1:8])
            for i in range(int(nx)):
                for j in range(int(ny)):b.B((x+i*sx,y,z-j*sz),(sx*.65,2,sz*.65),'d')
        elif op=='TRIPODARMS':
            x,y,z,r=map(float,a[1:5])
            for t in (0,math.tau/3,math.tau*2/3):b.R((x,y,z),(x,y+r*math.sin(t),z+r*math.cos(t)),2.5,'m');b.E((x,y,z),(5,5,5),'w')
        elif op=='OCTAGON':
            x,y,z,r,depth=map(float,a[1:6]);c=a[6];_tool_prism(b,[(x+r*math.cos(t+math.pi/8),y+r*math.sin(t+math.pi/8)) for t in np.linspace(0,math.tau,8,endpoint=False)],depth,c);b.parts[-1][0][0][:,2]+=z
        elif op=='ARROW':
            x,y,z,width=map(float,a[1:5]);c=a[5];_tool_prism(b,[(x,y-2),(x+width*.65,y-2),(x+width*.65,y-6),(x+width,y),(x+width*.65,y+6),(x+width*.65,y+2),(x,y+2)],1,c);b.parts[-1][0][0][:,2]+=z
        elif op=='HUMP':
            w,d,h=map(float,a[1:4]);c=a[4]
            for i in range(16):
                t=i*math.pi/16;u=(i+1)*math.pi/16;_sport_face(b,[(-w/2,-12+h*math.sin(t),d/2*math.cos(t)),(w/2,-12+h*math.sin(t),d/2*math.cos(t)),(w/2,-12+h*math.sin(u),d/2*math.cos(u)),(-w/2,-12+h*math.sin(u),d/2*math.cos(u))],c)
        elif op=='RADIALGRATE':
            r,n=map(float,a[1:3])
            for k in range(1,int(n)+1):b.O((0,1,0),k*r/n,.75,'d','xz')
        elif op=='STRIPES':
            y,w,h,z=map(float,a[1:5])
            for x in np.arange(-w/2+9,w/2-5,16):_sport_face(b,[(x-5,y-h/2,z),(x+1,y-h/2,z),(x+10,y+h/2,z),(x+4,y+h/2,z)],'w')
        elif op=='CORRUGATED':
            width,y,z=map(float,a[1:4]);points=[(-10,-1),(-7,3),(-2,3),(0,-1),(2,-1),(4,3),(8,3),(11,-1)]
            for (yy,zz),(yyy,zzz) in zip(points,points[1:]):_sport_face(b,[(-width/2,y+yy,z+zz),(width/2,y+yy,z+zz),(width/2,y+yyy,z+zzz),(-width/2,y+yyy,z+zzz)],'a')
        elif op=='PERSON':
            x,y,z=map(float,a[1:4]);b.E((x,y+9,z),(3,3,1),'v');b.R((x,y+4,z),(x,y-3,z),2,'v');b.R((x,y-2,z),(x-6,y-11,z),1.5,'v');b.R((x,y-2,z),(x+6,y-11,z),1.5,'v');b.R((x,y+3,z),(x-7,y-1,z),1.3,'v');b.R((x,y+3,z),(x+7,y+6,z),1.3,'v')
        elif op=='BOWL':x,y,z,rx,rz,d=map(float,a[1:7]);_care_bowl(b,np.array((x,y,z)),rx,rz,d,a[7])
        elif op=='BIKELOOPS':
            n=int(a[1])
            for x in np.linspace(-30,30,n):pts=[(x,-25,-19),(x,-5,-19)]+[(x,-5+19*math.sin(t),19*math.cos(t)) for t in np.linspace(math.pi,0,20)]+[(x,-25,19)];b.add(b.tube(pts,2.3,False,12),c='a')
        elif op=='BOOM':
            x,y,z,w=map(float,a[1:5]);start=len(b.parts);b.B((w/2,0,0),(w,6,5),'w')
            for xx in np.arange(7,w,16):b.B((xx,0,3),(8,6,1),'r')
            angle=.26;rot=np.array(((math.cos(angle),-math.sin(angle),0),(math.sin(angle),math.cos(angle),0),(0,0,1)))
            for part in b.parts[start:]:vv=part[0][0];vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
        elif op=='HINGEDLID':
            w,d=map(float,a[1:3]);b.B((0,9,0),(w+5,5,d+5),'w');vv=b.parts[-1][0][0];pivot=np.array((0,9,-d/2));t=-.55;rot=np.array(((1,0,0),(0,math.cos(t),-math.sin(t)),(0,math.sin(t),math.cos(t))));vv[:,:3]=(vv[:,:3]-pivot)@rot.T+pivot;vv[:,3:]=vv[:,3:]@rot.T
        elif op=='SAND':
            x,y,z=map(float,a[1:4]);b.E((x,y-4,z),(24,8,17),'w')
        elif op=='TREEGRATE':
            r,hole=map(float,a[1:3]);b.O((0,0,0),r,2,'a','xz')
            for t in np.linspace(0,math.tau,24,endpoint=False):b.R((hole*math.cos(t),0,hole*math.sin(t)),(r*math.cos(t),0,r*math.sin(t)),1.2,'a')
            for radius in (20,27):b.O((0,0,0),radius,.9,'a','xz')
        elif op=='INSULATOR':
            x,y,z=map(float,a[1:4]);b.C((x,y,z),2.5,9,'w')
            for yy in (-3,0,3):b.C((x,y+yy,z),4,1.4,'w')
        elif op=='VENTS':
            r,y=map(float,a[1:3])
            for t in np.linspace(0,math.tau,12,endpoint=False):b.R((r*math.cos(t),y-5,r*math.sin(t)),(r*math.cos(t),y+5,r*math.sin(t)),1.5,'m')
        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
        else:_parse(b,command)
    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (vv,ix),tint,mm,rr in b.parts:
        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T;mm,rr=(.62,.28) if tint==b.colors['m'] else (.025,.53);out.append(((vv,ix),tint,mm,rr))
    return out

def geometry(spec,color,base_parts):return _street_geometry(spec) if spec.key in _STREET_MAP else _PRE_STREET_GEOMETRY(spec,color,base_parts)
CANDIDATE_REVISION='46.visual.2.street.complete'


# Focused review corrections: working heads dominate instead of repeated thin rods/cabs.
_B03FIX_ROWS=r"""
loom_reed|#AD7852|#82AFC2|#C0D0D6|.12,.56,.19|B 0 -17 0 85 7 9 a;B 0 17 0 85 7 9 a;REEDTEETH 38 30;B -42 0 0 5 37 9 a;B 42 0 0 5 37 9 a;R -35 -20 5 35 -20 5 1 w;R -35 20 5 35 20 5 1 w
heddle_frame|#5C83AA|#DCC292|#C1CED5|-.06,.35,.10|B 0 -34 0 59 6 10 a;B 0 34 0 59 6 10 a;R -28 -31 0 -28 31 0 1.6 a;R 28 -31 0 28 31 0 1.6 a;HEDDLES 5;O -19 38 0 4 1.2 w xy;O 19 38 0 4 1.2 w xy
etching_needle|#526E96|#DAC394|#C4D2D7|-.90,.35,.18|L 0 0 0 0,-32/5,-32/6,-24/5,-4/3,0/0,0 a;L 0 0 0 0,-4/3,-4/3,16/.6,40/0,43 m;O 0 -7 0 5 1.4 w xz;O 0 -14 0 5.5 1 w xz;O 0 -21 0 5.7 1 w xz;B 0 -15 6 4 10 1 w
engraving_burin|#B97C49|#517B8E|#C3D0D6|.78,.46,.15|E 0 -22 0 16 13 13 a;L 0 0 0 0,-22/10,-22/7,-9/4,-5/0,-5 a;O 0 -5 0 5 1.5 w xz;BURINBLADE;B -4 -21 12 5 10 2 w
engraving_roulette|#9B506C|#DAB76C|#C1D0D6|-.48,.48,.10|L 0 0 0 0,-37/6,-37/7,-28/5,-6/0,-5 a;O 0 -7 0 5 1.3 w xz;R 0 -5 0 -5 8 -2 2.3 m;R -5 8 -2 -5 20 -2 2.3 m;R -5 20 -2 0 20 -2 2 m;ROULETTE 0 22 0 16 32;E 0 22 4 3 3 2 w;R -4 -28 4 4 -28 4 .7 w
 drypoint_burnisher|#4F998B|#D6B16B|#C2D1D6|1.02,.40,.15|L 0 0 0 0,-35/6,-35/7,-24/5,-2/0,0 a;O 0 -3 0 5 1.4 w xz;T 0,-2,0/0,9,0/4,17,0 2.7 m;BURNISHER;B 0 -18 7 4 13 1 w
combine_harvester|#C2932B|#385F84|#C1D1D6|-.02,.40,.12|B -7 -1 -8 46 24 32 a;B -20 18 -8 24 13 29 a;B 14 14 -7 20 25 27 w;B 15 18 8 16 15 2 v;B 14 29 -7 26 4 32 a;W -21,20 -21 18 12 3;COMBINEREEL 0 -4 27 83 15;B 0 -18 30 87 4 22 w;T -27,12,-14/-41,20,-14/-51,20,-14 3.5 a;L -17 0 -7 0,9/17,9/18,21/0,21 a;B -6 -4 10 14 3 1 d
reaper_binder|#C16D44|#DCC48B|#C1CED4|.04,.56,.16|B -7 -15 0 74 4 40 a;W -19,22 -26 17 12 3;R -36 -12 22 32 -12 22 2 m;CUTTER -34 -10 25 21;CONVEYOR -9 -9 0 48 28 7 w;T 17,-9,-15/17,15,-15/17,23,0/17,15,15 2.5 m;R 14 17 -12 30 -7 9 1.8 a;E 27 1 6 8 17 9 w;O 27 1 6 9 1.5 a xz;R -43 -15 0 -55 -5 0 2 w
forage_harvester|#4C9783|#D6B564|#C3D0D4|.04,.52,.15|B -16 -4 -12 35 27 27 a;B 9 11 -14 23 25 28 w;B 9 16 1 17 15 2 v;W -22,15 -24 15 11 3;FORAGEHEAD 1 -4 24 24;T -18,8,-18/-18,31,-18/-9,42,-15/18,43,-10/34,33,-5 4.5 a;B 34 30 -5 11 7 13 w;B -20 13 -11 31 5 27 a;R 8 -23 -1 8 -9 17 1.5 m
beet_harvester|#9B5869|#C9AD69|#C3D0D5|.04,.60,.13|B -17 -9 -11 35 11 26 a;W -26,21 -25 16 10 3;BEETCAGE 12 10 0 31 27 31;CONVEYOR -17 -1 19 30 21 15 w;LIFTER -31 -15 30;LIFTER -12 -15 30;LIFTER 7 -15 30;R 31 23 -10 35 33 -15 2 m;B -26 12 -14 16 20 22 w;B -26 15 -2 12 12 2 v
cotton_picker|#D4C493|#76558F|#C2D0D5|.03,.44,.14|B -13 -8 -5 42 17 34 w;W -23,20 -26 20 12 3;COTTONBASKET -15 16 -10 46 34 37;B 18 11 -7 21 22 26 a;B 18 15 7 16 15 2 v;B 18 25 -7 27 4 31 w;PICKERDRUM -19 -9 28;PICKERDRUM 0 -9 28;PICKERDRUM 19 -9 28;T -19,1,27/-19,18,15/-20,31,-2 3 a;T 0,1,27/0,18,15/-8,31,-2 3 a
corn_picker|#4B7DA5|#D6A849|#C2D0D6|-.04,.57,.12|B -4 -10 -16 43 22 30 a;W -17,20 -26 18 11 3;B -17 14 -19 21 24 24 w;B -17 18 -5 16 14 2 v;B -17 28 -19 27 4 29 a;CORNHEAD 0 -10 22 65 43;CONVEYOR 16 2 -17 19 21 33 w;B 17 24 -27 23 11 25 w;R 17 4 -17 17 25 -29 2 m
"""
_B03FIX_MAP={}
for row in _B03FIX_ROWS.strip().splitlines():
    key,main,second,metal,pose,recipe=row.strip().split('|');_B03FIX_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
for key,(main,*_) in _B03FIX_MAP.items():COLORS[key]=main
_PRE_B03FIX_GEOMETRY=geometry

def _b03fix_geometry(spec):
    main,second,metal,pose,recipe=_B03FIX_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),w=_linear(second),m=_linear(metal),d=_linear('#2C414A'),v=_linear('#77B5C1'),g=_linear('#D5AC52'),r=_linear('#BE6350'))
    for command in recipe.split(';'):
        a=command.split();op=a[0]
        if op=='REEDTEETH':
            half,h=map(float,a[1:3])
            for x in np.linspace(-half,half,39):b.B((x,0,0),(.8,h,4),'m')
        elif op=='HEDDLES':
            n=int(a[1])
            for x in np.linspace(-20,20,n):
                b.R((x,-31,0),(x,-7,0),.85,'m');b.R((x,7,0),(x,31,0),.85,'m');b.add(b.tube([(x+3*math.cos(t),7*math.sin(t),0) for t in np.linspace(0,math.tau,33)],.85,False,10),c='w')
        elif op=='BURINBLADE':
            _tool_prism(b,[(-3,-5),(3,-5),(3,17),(8,31),(5,35),(-1,19)],4,'m');_sport_face(b,[(5,35,-2),(8,31,-2),(8,31,2),(5,35,2)],'w')
        elif op=='ROULETTE':
            x,y,z,r,n=map(float,a[1:6]);b.O((x,y,z),r,2,'m','xy');b.O((x,y,z),r*.73,1,'w','xy');b.E((x,y,z),(r*.4,r*.4,2),'m')
            for t in np.linspace(0,math.tau,int(n),endpoint=False):b.R((x+(r-2)*math.cos(t),y+(r-2)*math.sin(t),z),(x+(r+2)*math.cos(t),y+(r+2)*math.sin(t),z),1,'m')
        elif op=='BURNISHER':
            _tool_prism(b,[(1,12),(7,13),(13,24),(13,33),(10,39),(6,35),(3,25)],3,'m');b.E((8,28,0),(4,10,2),'m')
        elif op=='W':
            xs=list(map(float,a[1].split(',')));y,z,r,t=map(float,a[2:6])
            for x in xs:
                for zz in (-z,z):b.O((x,y,zz),r,t,'d','xy');b.E((x,y,zz),(r*.57,r*.57,t),'m');b.E((x,y,zz+t*.4),(r*.25,r*.25,t),'w')
        elif op=='COMBINEREEL':
            x,y,z,w,r=map(float,a[1:6]);b.R((x-w/2,y,z),(x+w/2,y,z),2,'m')
            for xx in (x-w/2,x+w/2):
                b.O((xx,y,z),r,1.2,'a','yz')
                for t in np.linspace(0,math.tau,6,endpoint=False):b.R((xx,y,z),(xx,y+r*math.cos(t),z+r*math.sin(t)),.85,'a')
            for t in np.linspace(0,math.tau,6,endpoint=False):
                yy=y+r*math.cos(t);zz=z+r*math.sin(t);b.R((x-w/2,yy,zz),(x+w/2,yy,zz),1,'a')
                for xx in np.linspace(x-w/2+3,x+w/2-3,14):b.R((xx,yy,zz),(xx,yy-5,zz+2),.6,'m')
        elif op=='CUTTER':
            x,y,z,n=map(float,a[1:5])
            for i in range(int(n)):_sport_face(b,[(x+i*3,y,z),(x+i*3+3,y,z),(x+i*3+1.5,y,z+6)],'m')
        elif op=='CONVEYOR':
            x,y,z,w,d,h=map(float,a[1:7]);_sport_face(b,[(x-w/2,y,z-d/2),(x+w/2,y,z-d/2),(x+w/2,y+h,z+d/2),(x-w/2,y+h,z+d/2)],'d')
            for zz in np.linspace(-d/2,d/2,8):yy=y+h*(zz+d/2)/d;b.R((x-w/2,yy,z+zz),(x+w/2,yy,z+zz),1.5,'w')
            for xx in (-w/2,w/2):b.R((x+xx,y,z-d/2),(x+xx,y+h,z+d/2),2,'a')
        elif op=='FORAGEHEAD':
            x,y,z,r=map(float,a[1:5])
            for xx in (-r*.7,r*.7):
                b.C((x+xx,y,z),r*.65,7,'a');b.O((x+xx,y+4,z),r*.65,1,'w','xz')
                for t in np.linspace(0,math.tau,12,endpoint=False):b.R((x+xx+r*.55*math.cos(t),y+3,z+r*.55*math.sin(t)),(x+xx+r*.75*math.cos(t),y+3,z+r*.75*math.sin(t)),1,'m')
            b.B((x,y+5,z-12),(r*2.7,9,7),'w')
        elif op=='BEETCAGE':
            x,y,z,w,h,d=map(float,a[1:7])
            for yy in (-h/2,h/2):b.B((x,y+yy,z),(w,3,d),'a')
            for xx in (-w/2,w/2):
                for zz in np.linspace(-d/2,d/2,8):b.R((x+xx,y-h/2,z+zz),(x+xx,y+h/2,z+zz),.8,'m')
            for zz in (-d/2,d/2):
                for xx in np.linspace(-w/2,w/2,8):b.R((x+xx,y-h/2,z+zz),(x+xx,y+h/2,z+zz),.8,'m')
        elif op=='LIFTER':
            x,y,z=map(float,a[1:4]);b.R((x-5,y-4,z+8),(x-2,y+3,z-10),1.8,'m');b.R((x+5,y-4,z+8),(x+2,y+3,z-10),1.8,'m');b.O((x,y+5,z-15),7,1,'a','yz')
        elif op=='COTTONBASKET':
            x,y,z,w,h,d=map(float,a[1:7]);b.B((x,y-h/2,z),(w,3,d),'a');b.B((x,y+h/2,z),(w+5,3,d+5),'a')
            for xx in (-w/2,w/2):
                for zz in np.linspace(-d/2,d/2,8):b.R((x+xx,y-h/2,z+zz),(x+xx,y+h/2,z+zz),1,'w')
            for zz in (-d/2,d/2):
                for xx in np.linspace(-w/2,w/2,10):b.R((x+xx,y-h/2,z+zz),(x+xx,y+h/2,z+zz),1,'w')
        elif op=='PICKERDRUM':
            x,y,z=map(float,a[1:4]);b.C((x,y,z),7,23,'a');b.O((x,y+12,z),7,1,'m','xz');b.O((x,y-12,z),7,1,'m','xz')
            for yy in (-7,0,7):
                for t in np.linspace(0,math.tau,8,endpoint=False):b.R((x+6*math.cos(t),y+yy,z+6*math.sin(t)),(x+10*math.cos(t),y+yy,z+10*math.sin(t)),.7,'m')
        elif op=='CORNHEAD':
            x,y,z,w,d=map(float,a[1:6]);b.B((x,y,z-d/2),(w,8,8),'a')
            for xx in np.linspace(-w/2+5,w/2-5,4):
                _sport_face(b,[(x+xx-6,y,z-d/2),(x+xx+6,y,z-d/2),(x+xx,y-4,z+d/2)],'w');_sport_face(b,[(x+xx-6,y,z-d/2),(x+xx,y+9,z-d*.1),(x+xx,y-4,z+d/2)],'a');_sport_face(b,[(x+xx+6,y,z-d/2),(x+xx,y+9,z-d*.1),(x+xx,y-4,z+d/2)],'a')
        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
        else:_parse(b,command)
    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (vv,ix),tint,mm,rr in b.parts:
        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T;mm,rr=(.67,.27) if tint==b.colors['m'] else (.025,.52);out.append(((vv,ix),tint,mm,rr))
    return out

def geometry(spec,color,base_parts):return _b03fix_geometry(spec) if spec.key in _B03FIX_MAP else _PRE_B03FIX_GEOMETRY(spec,color,base_parts)
CANDIDATE_REVISION='46.visual.2.b03_followup.complete'
