"""Reviewed Korean display names; source identifiers and material identities stay stable."""
NAMES = {
 'chess_knight':'체스 나이트','chess_rook':'체스 룩','chess_bishop':'체스 비숍',
 'chess_queen':'체스 퀸','chess_king':'체스 킹','chess_pawn':'체스 폰',
 'domino':'도미노 패','rubiks_cube':'루빅스 큐브','backgammon_board':'백개먼 판',
 'mancala_board':'만칼라 판','mahjong_tile':'마작 패','playing_card':'트럼프 카드',
 'dice_cup':'주사위 컵','dice_tower':'다이스 타워','jigsaw_piece':'직소 퍼즐 조각',
 'soma_cube':'소마 큐브','pentomino':'펜토미노 퍼즐','chinese_checkers_board':'차이니스 체커 판',
 'connect_four':'사목 게임판','tower_blocks':'젠가 블록 탑','jacobs_ladder':'매직 블록 사다리',
 'marble_run':'구슬 미로','pinball_machine':'핀볼 머신','foosball_table':'푸스볼 테이블',
 'air_hockey_table':'에어 하키 테이블','billiard_table':'당구대',
 'telescope':'천체 망원경','balance_scale':'양팔 저울','erlenmeyer_flask':'삼각 플라스크',
 'round_bottom_flask':'둥근바닥 플라스크','graduated_cylinder':'메스 실린더',
 'test_tube_rack':'시험관대','retort_stand':'실험용 스탠드','bunsen_burner':'분젠 버너',
 'petri_dish':'페트리 접시','distillation_apparatus':'증류 장치','volumetric_flask':'메스 플라스크',
 'separatory_funnel':'분별 깔때기','wash_bottle':'실험용 세척병','buchner_funnel':'부흐너 깔때기',
 'kipp_apparatus':'키프 장치','reagent_bottle':'시약병','laboratory_spatula':'실험용 스패출러',
 'crucible_tongs':'도가니 집게','muffle_furnace':'머플 가열로',
 'compass_drawing':'제도용 컴퍼스','rubber_stamp':'고무 도장','ink_bottle':'잉크병',
 'door_knob':'문손잡이','door_hinge':'문 경첩','safety_pin':'옷핀',
 'hole_punch':'종이 펀치','adhesive_tape_dispenser':'테이프 커터',
 'tennis_racket':'테니스 라켓','badminton_racket':'배드민턴 라켓',
 'baseball_glove':'야구 글러브','baseball_bat':'야구 배트','bowling_pin':'볼링 핀',
 'dromedary':'단봉낙타','camel':'쌍봉낙타',
}

def display_name(key, fallback):
    return NAMES.get(key, ' '.join(fallback.split()))
