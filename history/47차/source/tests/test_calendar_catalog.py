"""실제 대상·888개 월 컬렉션·날짜별 형상 연결을 검증합니다."""
from datetime import date
from pathlib import Path
import calendar
import hashlib
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from calendar_catalog import OBJECTS, POOLS, ANCHORS, COMPANIONS, all_collections, collection_for_month, joining_particle
from calendar_art import design_for_date, all_designs
from calendar_specials import special_for_date, subject_for_id


class CalendarCatalogTests(unittest.TestCase):
    def test_korean_titles_use_correct_joining_particle(self):
        for name in ('연꽃','너도밤나무 잎','바이올린','벚꽃'):
            self.assertEqual(joining_particle(name),'과')
        for name in ('장미','배','첼로'):
            self.assertEqual(joining_particle(name),'와')

    def test_only_observed_color_collision_is_adjusted_by_one_channel_step(self):
        from calendar_art import _raw_accent, _month_palette
        changes=[]
        for row in all_designs():
            original=OBJECTS[collection_for_month(row.date.year,row.date.month).subjects[row.date.day-1]]
            before=_raw_accent(row.date,original,row.seed)
            accent=_month_palette(row.date.year,row.date.month)[row.date.day-1]
            after=tuple(int(accent[i:i+2],16) for i in (1,3,5))
            if before!=after:
                changes.append(row.date)
                self.assertEqual(sum((a-b)**2 for a,b in zip(before,after)),1)
        self.assertEqual(changes,[date(2074,9,29)])
        self.assertEqual(_month_palette.cache_info().currsize,888)

    def test_all_months_have_unique_real_motif_pairs_and_subjects(self):
        collections=all_collections()
        self.assertEqual(len(collections),888)
        self.assertEqual(len(ANCHORS),37);self.assertEqual(len(COMPANIONS),24)
        self.assertFalse({x.key for x in ANCHORS}&{x.key for x in COMPANIONS})
        self.assertEqual(len({x.title for x in collections}),888)
        self.assertEqual(len({(x.anchor_id,x.companion_id) for x in collections}),888)
        signatures=set()
        for row in collections:
            year,month=map(int,row.key.split('-'))
            days=calendar.monthrange(year,month)[1]
            self.assertEqual(len(set(row.subjects[:days])),days)
            self.assertTrue(all(OBJECTS[key].category==OBJECTS[row.anchor_id].category for key in row.subjects))
            # 주연 목록만 섞지 않고 실제로 그려지는 두 월 모티프와 배치를 함께 대조합니다.
            signatures.add((row.anchor_id,row.companion_id,row.composition,frozenset(row.subjects[:days])))
        self.assertEqual(len(signatures),888)
        self.assertTrue(all(len(pool)==31 for pool in POOLS.values()))

    def test_daily_names_recipes_and_colors_are_linked(self):
        designs=list(all_designs());self.assertEqual(len(designs),27028)
        for row in designs:
            special=special_for_date(row.date)
            spec=special or subject_for_id(row.object_id)
            self.assertEqual(row.title,spec.name);self.assertEqual(row.shape_recipe,spec.recipe)
            self.assertEqual(row.theme,(special.name if '특집' in special.name else special.name+' 특집') if special else collection_for_month(row.date.year,row.date.month).title)
            if special is None:self.assertNotIn(' · ',row.title)
        for year in range(2026,2100):
            for month in range(1,13):
                rows=[design_for_date(date(year,month,day)) for day in range(1,calendar.monthrange(year,month)[1]+1)]
                rows=[row for row in rows if special_for_date(row.date) is None]
                self.assertEqual(len({row.title for row in rows}),len(rows))
                self.assertEqual(len({row.accent for row in rows}),len(rows))
        self.assertLessEqual(design_for_date.cache_info().currsize,4)
        self.assertLessEqual(collection_for_month.cache_info().currsize,888)

    def test_all_real_object_recipes_have_finite_distinct_geometry(self):
        import numpy as np
        from calendar_renderer import _object_geometry
        hashes={}
        for key,spec in OBJECTS.items():
            parts=_object_geometry(spec,(.4,.5,.6));self.assertTrue(parts,key)
            digest=hashlib.sha256()
            for (vertices,indices),_,_,_ in parts:
                self.assertTrue(np.isfinite(vertices).all(),key)
                self.assertTrue(np.allclose(np.linalg.norm(vertices[:,3:],axis=1),1,atol=2e-5),key)
                self.assertLess(int(indices.max()),len(vertices),key)
                digest.update(vertices[:,:3].tobytes());digest.update(indices.tobytes())
            value=digest.hexdigest()
            self.assertNotIn(value,hashes,f'{key} / {hashes.get(value)}')
            hashes[value]=key


if __name__=='__main__':unittest.main()
