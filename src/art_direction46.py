"""소재 정체성은 유지하고 개별 시각 설계를 적용합니다."""
from dataclasses import replace
from functools import lru_cache
import importlib

REVISION='46.visual.2'
MODULES=('spice_husks47','topic_fit_followup47','cereal_meals_followup46','survey_functional_sections46','waterworks_cutaways46','climber_attachment_scene46','fern_reproductive_scene46','mammal_january_actions46','nature_b06_readability46','culture_source46','vegetable_root_readability46','spacecraft_focal_followup46','bread_focal_followup46','seed_readability46','spacecraft_readability46','bread_month_scene46','botanical_b07_readable46','mammal_january_scene46','objects_furniture_scene46','flowers_month_scene46','nature_b05_visual46','objects_b05_visual46','nature_fish_followup46','dessert_structure46','ray_silhouette46','botanical_b06_silhouette46','botanical_b05_ingredient_silhouette46','mathematical_space_visual46','nature_b04_visual46','pastry_scenes46','botanical_b05_finalcontrast46','botanical_b05_scenes46','instrument_scenes46','string_instruments46','leaf_scenes46','paleo_inventory46','botanical_durian_material46','botanical_drink_scenes46','botanical_inventory_shape46','decade_botanical_b04_46','paleo_visual46','pasta_visual46','legacy_visual46','botanical_festive46','botanical_food_identity46','botanical_fruits46','botanical_flowers46','botanical_organs_meals46','botanical_remaining46','botanical_parts46','botanical_color46','botanical_visual46','nature_visual46','objects_visual46')

MODULES=('food_kimbap48','food_detail48')+MODULES

@lru_cache(maxsize=1)
def modules():
    result=[]
    # A reviewed new production batch can own its authored appearance without
    # editing this dispatcher for every future month. Existing overrides win.
    from decade_registry46 import batch_manifest
    names=dict.fromkeys((*MODULES,*(row['module'] for row in batch_manifest())))
    for name in names:
        try:result.append(importlib.import_module(name))
        except ModuleNotFoundError as error:
            if error.name!=name:raise
    return tuple(result)

def owner(key):
    for module in modules():
        if key in getattr(module,'COLORS',{}):return module
    return None

def apply_spec(spec):
    module=owner(spec.key)
    if module is None:return spec
    return replace(spec,color=module.COLORS[spec.key],
        feature=getattr(module,'FEATURES',{}).get(spec.key,spec.feature))

def geometry(spec,color,parts):
    module=owner(spec.key)
    return module.geometry(spec,color,parts) if module is not None else parts
