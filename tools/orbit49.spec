# 빌드 대상 두 패키지의 자료·바이너리·하위 모듈·메타를 명시적으로 수집합니다.
import os,json,runpy,ssl
from pathlib import Path
from PyInstaller.utils.hooks import collect_data_files, collect_dynamic_libs, collect_submodules, copy_metadata
root=Path(SPECPATH).parent
runtime=Path(os.environ['ORBIT_RUNTIME_ASSETS'])
datas=[(str(runtime),'assets')];binaries=[];hiddenimports=['daily_subjects','daily_runtime46','calendar_subjects45','calendar_month46','external_subjects46','decade_registry46','decade_botanical46','decade_nature46','decade_objects46']
# This Python distribution's SSLContext loads its runtime trust policy beside
# ssl.py. Keep that required public certificate data at the same frozen path.
trust_policy=Path(ssl.__file__).with_name('codex-rejected-cas.pem')
if trust_policy.is_file():
    if b'PRIVATE KEY' in trust_policy.read_bytes():raise ValueError('Unexpected private key in runtime trust policy')
    datas.append((str(trust_policy),'.'))
elif 'codex-rejected-cas.pem' in Path(ssl.__file__).read_text(encoding='utf-8'):
    raise ValueError('Required Python runtime trust policy is missing')
hiddenimports += ['month_topics46','seed_geometry46','emoji_widgets47','design_sync47']
hiddenimports += ['cereal_meals_followup46','survey_functional_sections46','waterworks_cutaways46','climber_attachment_scene46','fern_reproductive_scene46','mammal_january_actions46','subject_names46','regional_calendar46','nature_b06_readability46','culture_source46','vegetable_root_readability46','spacecraft_focal_followup46','bread_focal_followup46','seed_readability46','spacecraft_readability46','bread_month_scene46','botanical_b07_readable46','mammal_january_scene46','objects_furniture_scene46','flowers_month_scene46','nature_b05_visual46','objects_b05_visual46','nature_fish_followup46','dessert_structure46','ray_silhouette46','botanical_b06_silhouette46','botanical_b05_ingredient_silhouette46','mathematical_space_visual46','nature_b04_visual46','pastry_scenes46','botanical_b05_finalcontrast46','botanical_b05_scenes46','instrument_scenes46','string_instruments46','leaf_scenes46','paleo_inventory46','botanical_durian_material46','botanical_drink_scenes46','botanical_inventory_shape46','paleo_visual46','pasta_visual46','art_direction46','legacy_visual46','botanical_festive46','botanical_food_identity46','botanical_fruits46','botanical_flowers46','botanical_organs_meals46','botanical_remaining46','botanical_parts46','botanical_color46','botanical_visual46','nature_visual46','objects_visual46']
manifest=runtime/'daily-subjects/production-batches.json'
if manifest.exists():hiddenimports += [row['module'] for row in json.loads(manifest.read_bytes())['modules']]
# Keep future authored appearance modules in the executable as well as source runs.
# Read the final dispatcher value, including later additions. Reading only the
# first AST assignment silently omitted revision 48's detailed food modules.
appearance_modules=runpy.run_path(str(root/'src/art_direction46.py'))['MODULES']
for name in appearance_modules:
    if not (root/'src'/(name+'.py')).is_file():raise ValueError('디자인 모듈 파일 누락: '+name)
hiddenimports=list(dict.fromkeys([*hiddenimports,*appearance_modules]))
for name in ('moderngl','glcontext'):
    datas+=collect_data_files(name,include_py_files=True)
    binaries+=collect_dynamic_libs(name)
    hiddenimports+=collect_submodules(name)
    # 모든 설치 패키지의 파일 존재 여부를 조사하지 않고 실제 대상 메타를 보존합니다.
    datas+=copy_metadata(name)
datas.append((str(root/'assets/orbit_weather_guard.dll'),'assets'))
datas.append((str(root/'assets/astryx-theme.exe'),'assets'))
a=Analysis([str(root/'src/orbit_entry.py')],pathex=[str(root/'src')],binaries=binaries,datas=datas,hiddenimports=hiddenimports,hookspath=[],hooksconfig={},runtime_hooks=[],excludes=[],noarchive=False,optimize=0)
pyz=PYZ(a.pure)
exe=EXE(pyz,a.scripts,a.binaries,a.datas,[],name='CodexOrbit',debug=False,bootloader_ignore_signals=False,strip=False,upx=True,upx_exclude=[],runtime_tmpdir=None,console=False,disable_windowed_traceback=False,argv_emulation=False,target_arch=None,codesign_identity=None,entitlements_file=None,icon=[str(root/'assets/Orbit.ico')])
