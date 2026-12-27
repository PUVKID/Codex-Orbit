# Full comparison

[Index](README.md) · [Previous](part-017.md) · [Next](part-019.md)

```diff
+    elif k=='lygodium_japonicum':
+        # A rachis, rather than an independent ornament, continues into the curl.
+        hook(b,[(0,20,0),(6,25,1),(11,28,4)],stem,.8)
+        tendril(b,(11,28,4),6,stem,1.1,1,.85)
+    elif k=='gloriosa_superba':
+        hook(b,[(19,-8,0),(23,-3,2),(24,5,4),(19,9,5),(15,6,5)],a,.8)
+    elif k=='cobaea_scandens':
+        for side in (-1,1):
+            hook(b,[(-5,18,0),(side*8,24,2),(side*14,27,4)],stem,.65)
+            tendril(b,(side*14,27,4),4,stem,1.2,side,.55)
+    elif k=='bignonia_capreolata':pads(b,(-8,-4,1),stem,a,19)
+    elif k=='amphilophium_crucigerum':pads(b,(2,22,0),stem,organ,14)
+    elif k=='dolichandra_unguis_cati':
+        joint=(2,0,4);b.tube([(-8,-3,1),joint],.85,stem)
+        for j in range(3):
+            x=8+j*6;y=7+j*3
+            hook(b,[joint,(x,y,5),(x+3,y+5,6),(x+7,y+3,7),(x+6,y-3,7)],stem,.9)
+    elif k=='mutisia_spinosa':
+        hook(b,[(-5,3,0),(-18,12,2),(-25,18,4),(-25,25,6),(-20,28,6)],stem,.8)
+    elif k=='smilax_aspera':
+        for side in (-1,1):
+            hook(b,[(3,7,0),(3+side*8,9,3)],stem,.55)
+            tendril(b,(3+side*8,9,3),4,stem,1.35,side,.65)
+    elif k=='cissus_sulcicaulis':
+        # Longitudinal ridges and divided adhesive tendril are spatially separated.
+        for offset in (-1.5,1.5):hook(b,[(-17+offset,-20,2.5),(-9+offset,0,2.5),(8+offset,23,2.5)],organ,.5)
+        pads(b,(-8,-4,0),organ,a,20)
+    elif k=='serjania_caracasana':
+        b.tube([(-8,-11,0),(-13,-7,3)],.65,stem)
+        tendril(b,(-13,-7,3),5,organ,1.6,-1,.6)
+    elif k=='thinouia_scandens':
+        for side in (-1,1):
+            b.tube([(0,6,0),(side*8,9,2)],.6,stem)
+            tendril(b,(side*8,9,2),4.8,organ,1.1,side,.65)
+    elif k=='hippocratea_volubilis':
+        hook(b,[(11,4,2),(22,8,3),(28,18,5),(24,28,8),(14,31,9),(8,25,9)],stem,1.8)
+    elif k=='perianthomega_vellozoi':
+        for side in (-1,1):
+            b.tube([(-3,-7,0),(side*8,-2,3)],1,stem)
+            tendril(b,(side*8,-2,3),5.3,stem,1.2,side,.9)
+    elif k=='pereskia_aculeata':
+        for x,y in [(-9,-4),(1,8),(10,16)]:
+            for side in (-1,1):hook(b,[(x,y,0),(x+side*5,y-2,3),(x+side*6,y-7,4),(x+side*3,y-9,4)],stem,.8)
+
+def geometry(spec,color,base_parts=None):
+    k=spec.key
+    if k not in COLORS:return base_parts
+    a,organ,stem=map(B.C,B.DATA[k][3:6]);b=B._Builder(color)
+    B._climber(b,k,a,organ,stem)
+    details(b,k,a,organ,stem)
+    angles,curvature=VIEWS[k]
+    return _copy_pose(organic_depth(b.finish(),curvature),angles)
--- before/src/core.py
+++ after/src/core.py
@@ -62,9 +62,11 @@
             and r['thread_name'].strip()}
 
 
-def title_catalog(index_path, cache_path):
+def title_catalog(index_path, cache_path, *, on_error=None):
     """공식 앱에서 확인해 저장한 제목과 로컬 색인의 출처를 보존합니다."""
-    rows, _ = read_jsonl_tail(index_path, max_records=10000)
+    rows, problems = read_jsonl_tail(index_path, max_records=10000)
+    if on_error is not None and any(not item.startswith('앞부분 생략:') for item in problems):
+        on_error(ValueError('제목 색인의 일부 레코드를 읽지 못했습니다.'))
     result = {r['id']: {'title': r['thread_name'], 'source': '로컬 session_index.jsonl',
                        'checked_at': r.get('updated_at', '확인 시각 미기록')}
               for r in rows if isinstance(r.get('id'), str) and isinstance(r.get('thread_name'), str)
@@ -72,13 +74,26 @@
     if Path(cache_path).exists():
         try:
             cache = json.loads(read_text_strict(cache_path))
-        except (OSError, ValueError, UnicodeError):
+        except (OSError, ValueError, UnicodeError) as error:
+            if on_error is not None:on_error(error)
             cache = {'titles': {}}
         if not isinstance(cache, dict) or not isinstance(cache.get('titles'), dict):
             cache = {'titles': {}}
-        for sid, title in cache['titles'].items():
+        for sid, entry in cache['titles'].items():
+            title = entry
+            checked_at = cache.get('checked_at') or cache.get('observed_at') or '확인 시각 미기록'
+            source = str(cache.get('source', '출처 미기록'))
+            if isinstance(entry, dict):
+                # A newly confirmed remote title must not re-date older entries.
+                title, source, checked_at = (entry.get(key) for key in ('title', 'source', 'checked_at'))
+                if not isinstance(source, str) or not source.strip() or not isinstance(checked_at, str):
+                    continue
+                try:
+                    if datetime.fromisoformat(checked_at.replace('Z', '+00:00')).tzinfo is None:
+                        continue
+                except ValueError:
+                    continue
             if isinstance(sid, str) and isinstance(title, str) and title.strip() and len(title) <= 2000:
-                checked_at = cache.get('checked_at') or cache.get('observed_at') or '확인 시각 미기록'
                 # 두 출처 모두 시각이 확인될 때만 최신 제목을 우선합니다.
                 def confirmed_time(value):
                     try:
@@ -90,7 +105,7 @@
                 indexed_time = confirmed_time(result.get(sid, {}).get('checked_at'))
                 if cached_time is not None and indexed_time is not None and indexed_time > cached_time:
                     continue
-                result[sid] = {'title': title, 'source': str(cache.get('source', '출처 미기록')) + ' 확인 캐시',
+                result[sid] = {'title': title, 'source': source + ' 확인 캐시',
                                'checked_at': checked_at}
     # Codex의 표시 이름은 JSONL 색인이 손상되거나 갱신되지 않아도 DB에 남습니다.
     # 읽기 전용으로 현재 DB를 열며 사용자 첫 메시지를 제목으로 합성하지 않습니다.
@@ -107,13 +122,19 @@
                     label_columns = {'name', 'title'}
                     label_column = "CASE WHEN trim(coalesce(name,'')) <> '' THEN name ELSE title END"
                 if {'id', 'updated_at'} | label_columns <= columns:
-                    for sid, name, updated in connection.execute(
-                            f"SELECT id,{label_column},updated_at FROM threads WHERE {label_column} IS NOT NULL AND trim({label_column}) <> ''"):
+                    display_column = 'name' if {'name', 'title'} <= columns else 'NULL'
+                    for sid, name, updated, display_name in connection.execute(
+                            f"SELECT id,{label_column},updated_at,{display_column} FROM threads WHERE {label_column} IS NOT NULL AND trim({label_column}) <> ''"):
                         if isinstance(sid, str) and isinstance(name, str) and len(name) <= 2000:
+                            # In newer DBs `title` may contain the initial prompt.
+                            # Do not replace a confirmed UI title with that fallback.
+                            if {'name', 'title'} <= columns and not (isinstance(display_name, str) and display_name.strip()) and sid in result:
+                                continue
                             result[sid] = {'title': name, 'source': '로컬 Codex DB 표시 이름',
                                            'checked_at': datetime.fromtimestamp(updated, timezone.utc).isoformat()
                                            if isinstance(updated, (int, float)) else '확인 시각 미기록'}
-        except (sqlite3.Error, OSError, ValueError, OverflowError):
+        except (sqlite3.Error, OSError, ValueError, OverflowError) as error:
+            if on_error is not None:on_error(error)
             pass  # 기존 색인·캐시가 있으면 그대로 사용하고 다음 주기에 다시 조회합니다.
     return result
 
--- before/src/culture_source46.py
+++ after/src/culture_source46.py
@@ -0,0 +1,20 @@
+"""Keep the depicted sculpture's authorship separate from authored pixel meshes."""
+import decade_objects_b07_46 as base
+
+COLORS={k:base.COLORS[k] for k,v in base.DATA.items() if v[1]=='sculptures'}
+SOURCE_INFO={k:{
+    'source':'원작 이름을 명시한 자체 저해상도 픽셀 해석',
+    'license':'자체 메시·렌더 코드: 프로젝트 라이선스. 묘사한 원작의 권리는 별도.',
+    'depicted_work':base.DATA[k][0],
+    'attribution':'Depicted work: '+base.DATA[k][0]+'; pixel interpretation: Codex Orbit.',
+    'geometry_origin':'Hand-authored simplified meshes; no museum scan imported.',
+    'original_work_rights':'Not represented as project-owned or uniformly public domain.'
+} for k in COLORS}
+
+def geometry(spec,color,base_parts=None):
+    return base.geometry(spec,color,base_parts) if spec.key in COLORS else base_parts
+
+# Original artwork reference inventory; geometry is unchanged.
+ORIGINAL_ATTRIBUTION={'willendorf_venus': {'original_title': 'Venus of Willendorf / Venus von Willendorf', 'original_artist': '작자 미상 (Unknown prehistoric maker)', 'source_url': 'https://objects.nhm.at/NHMW-PRAE-44686', 'source_authority': 'Naturhistorisches Museum Wien', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '현존 소형 석상의 신체 양감과 머리 표면을 축약. 박물관이 제공하는 3D 스캔을 사용하지 않음.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'venus_de_milo': {'original_title': 'Aphrodite, known as the Venus de Milo', 'original_artist': '작자 미상 (Unknown Hellenistic Greek sculptor; 이 기록에서 특정 작가 귀속을 확정하지 않음)', 'source_url': 'https://www.louvre.fr/en/explore/the-palace/ideal-greek-beauty', 'source_authority': 'Musée du Louvre', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '팔 없는 상체와 드레이퍼리의 대표 윤곽을 해석. 실물 복원·정밀 복제나 특정 작가 귀속의 확정이 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'winged_victory_samothrace': {'original_title': 'Winged Victory of Samothrace / Niké de Samothrace', 'original_artist': '작자 미상 (Unknown Hellenistic Greek sculptor)', 'source_url': 'https://www.louvre.fr/en/explore/visitor-trails/the-louvre-s-masterpieces/an-uplifting-sight', 'source_authority': 'Musée du Louvre', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '날개·앞으로 기운 몸·배 선수의 관계를 축약. 전시용 복원부를 포함한 실물의 치수 복제가 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'discobolus': {'original_title': 'Discobolus / Discus Thrower', 'original_artist': 'Myron (고대 그리스 원형); 현존 로마시대 사본의 제작자는 미상', 'source_url': 'https://www.classics.cam.ac.uk/museum/collections/collection-videos-1/discobolus', 'source_authority': 'University of Cambridge, Museum of Classical Archaeology', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '원반 투척 동작의 유형을 해석. 출처의 Townley Discobolus는 서기 2세기 사본이며, 특정 사본의 복원된 머리 방향이나 치수를 그대로 복제한 메시가 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'rodin_thinker': {'original_title': 'Le Penseur / The Thinker', 'original_artist': 'Auguste Rodin', 'source_url': 'https://www.musee-rodin.fr/en/musee/collections/oeuvres/penseur-meudon', 'source_authority': 'Musée Rodin', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '여러 크기와 주조본이 있는 작품의 앉은 자세를 해석. 특정 주조본의 정밀 복제·인증본이 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'boccioni_unique_forms': {'original_title': 'Forme uniche della continuità nello spazio / Unique Forms of Continuity in Space', 'original_artist': 'Umberto Boccioni', 'source_url': 'https://www.moma.org/collection/works/81179', 'source_authority': 'The Museum of Modern Art', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1913년 작품과 후대 청동 주조본의 보행 양감·벌어진 면을 축약. 원형과 특정 주조본의 제작 시점을 동일시하지 않음.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'brancusi_bird_in_space': {'original_title': "L'Oiseau dans l'espace / Bird in Space", 'original_artist': 'Constantin Brâncuși', 'source_url': 'https://www.moma.org/collection/works/81503', 'source_authority': 'The Museum of Modern Art', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '여러 대리석·청동 판본이 있는 작품군의 매끈한 상승형 윤곽을 해석. 출처의 약1941년 청동본을 포함한 특정 판본의 정확한 비례·받침 복제가 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'brancusi_endless_column': {'original_title': 'Coloana fără sfârșit / The Endless Column', 'original_artist': 'Constantin Brâncuși', 'source_url': 'https://whc.unesco.org/en/list/1473', 'source_authority': 'UNESCO World Heritage Centre', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '터르구지우 기념 앙상블의 수직 마름모 모듈 리듬을 축약. 실제 전체 모듈 수·높이·금속 표면의 정확한 복제가 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'hepworth_pelagos': {'original_title': 'Pelagos (BH 133)', 'original_artist': 'Barbara Hepworth', 'source_url': 'https://barbarahepworth.org.uk/sculptures/1946/pelagos/', 'source_authority': 'Barbara Hepworth Estate 공식 작품 목록', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '속이 열린 나무 곡면과 실의 긴장을 저해상도 부품으로 해석. 원작의 조각면이나 웹사이트 이미지 파일을 복제한 것이 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'moore_three_piece_reclining': {'original_title': 'Three Piece Reclining Figure No. 1 (LH 500)', 'original_artist': 'Henry Moore', 'source_url': 'https://www.mbam.qc.ca/en/works/73108/', 'source_authority': 'Montreal Museum of Fine Arts', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1961–1962년 작품의 떨어진 세 신체 덩어리를 해석. 특정 청동 주조본의 스캔이나 정밀 복제가 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'noguchi_red_cube': {'original_title': 'Red Cube', 'original_artist': 'Isamu Noguchi', 'source_url': 'https://noguchi.whirlihost.com/Detail/artwork/993', 'source_authority': 'The Isamu Noguchi Catalogue Raisonné / The Noguchi Museum', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1968년 공공조각의 기울어진 큐브·관통부를 축약. 실물 배치·치수의 건축 복제 모델이 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'calder_flamingo': {'original_title': 'Flamingo', 'original_artist': 'Alexander Calder', 'source_url': 'https://art.gsa.gov/objects/23671/flamingo', 'source_authority': 'U.S. General Services Administration, Fine Arts Collection', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1974년 도장 강철 조각의 아치와 판형 다리를 축약. 원작 철판 형상·두께·제작도면을 복제하지 않음.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'kapoor_cloud_gate': {'original_title': 'Cloud Gate', 'original_artist': 'Anish Kapoor', 'source_url': 'https://anishkapoor.com/110/cloud-gate-2', 'source_authority': 'Anish Kapoor 공식 작품 페이지', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '거울 같은 유기적 외피와 아래 빈 아치를 해석. 실물의 정밀 외피·반사 환경이나 승인된 복제물이 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'indiana_love': {'original_title': 'LOVE', 'original_artist': 'Robert Indiana', 'source_url': 'https://discovernewfields.org/en/love', 'source_authority': 'Indianapolis Museum of Art at Newfields', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '두 줄의 네 글자와 기울어진 O라는 작품 구성을 해석. 색·재료·크기가 다른 여러 판본 중 특정 주조/제작본을 정밀 복제했다고 표시하지 않음. 색채는 자체 팔레트 해석이며 Newfields의 내후성 강철 원작과 동일하다고 주장하지 않음.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'gormley_angel_north': {'original_title': 'Angel of the North', 'original_artist': 'Antony Gormley', 'source_url': 'https://www.antonygormley.com/works/sculpture/permanent/angel-of-the-north', 'source_authority': 'Antony Gormley 공식 작품 페이지', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '긴 가로 날개와 늑골형 표면을 축약. 작가의 신체 몰드·설계도·실물 구조를 가져온 복제가 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'di_suvero_joie_de_vivre': {'original_title': 'Joie de Vivre', 'original_artist': 'Mark di Suvero', 'source_url': 'https://downtownny.com/organization/joie-de-vivre-by-mark-di-suvero/1-liberty-plaza/', 'source_authority': 'Alliance for Downtown New York', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '주코티 공원의 열린 강철 빔 구성을 해석. 개별 빔의 실물 단면·접합·배치 도면을 재현한 것이 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'picasso_chicago_sculpture': {'original_title': 'Untitled (commonly called The Picasso / Chicago Picasso)', 'original_artist': 'Pablo Picasso', 'source_url': 'https://thedaleycenter.com/the-picasso/', 'source_authority': 'Richard J. Daley Center 공식 작품 안내', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '원작은 무제이며 Chicago Picasso는 통용 이름. 얼굴·열린 목·옆판을 축약한 자체 해석으로 원작 제목을 새로 확정하지 않음.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'tatlin_third_international_model': {'original_title': 'Monument to the Third International (project/model)', 'original_artist': 'Vladimir Tatlin (원계획); 재건 모형은 별도 제작자·시점 존재', 'source_url': 'https://www.centrepompidou.fr/en/ressources/oeuvre/cqGrB5n', 'source_authority': 'Centre Pompidou', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1919–1920년경 계획은 실제 건축물로 완공되지 않음. 출처는1979년 재건 모형이며, 본 자체 메시는 원계획의 이중 나선과 내부 입체를 축약한 해석. 특정 재건 모형의 파일 복제가 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'gabo_constructed_head': {'original_title': 'Constructed Head No. 2', 'original_artist': 'Naum Gabo', 'source_url': 'https://dma.org/art/collection/object/5145097', 'source_authority': 'Dallas Museum of Art', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1916년 원설계를 바탕으로 한 여러 판본 중 교차 판 구조를 해석. 출처의1923–1924년 rhodoid 작품과 재질·치수·판 배치가 완전히 일치하는 복제물이 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'serra_fulcrum': {'original_title': 'Fulcrum', 'original_artist': 'Richard Serra', 'source_url': 'https://www.davidzwirner.com/artworks/richard-serra-fulcrum-56904', 'source_authority': 'David Zwirner, 작가 작품 기록', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1986–1987년 강판 조각의 기대선 판과 중심 틈을 축약. 실제 강판 수·단면·구조안전이나 제작도면을 재현하는 모델이 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'niki_sun_god': {'original_title': 'Sun God', 'original_artist': 'Niki de Saint Phalle', 'source_url': 'https://stuartcollection.ucsd.edu/artist/de-saint-phalle.html', 'source_authority': 'University of California San Diego, Stuart Collection', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1983년 공공조각의 색채 새와 아치 구성을 자체 메시로 축약. 실제 색면 지도·원작 몰드·치수를 복제하지 않음.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'dubuffet_group_four_trees': {'original_title': 'Groupe de quatre arbres / Group of Four Trees', 'original_artist': 'Jean Dubuffet', 'source_url': 'https://www.fondationdubuffet.com/upload/file-1747397251379.pdf', 'source_authority': 'Fondation Dubuffet, 전시 자료', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1972년 뉴욕 설치 작품의 네 줄기와 검정 윤곽 흰 양감을 축약. 원작의 세부 윤곽·표면을 그대로 채취한 복제가 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'smithson_spiral_jetty': {'original_title': 'Spiral Jetty', 'original_artist': 'Robert Smithson', 'source_url': 'https://holtsmithsonfoundation.org/spiral-jetty', 'source_authority': 'Holt/Smithson Foundation', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1970년 대지미술의 나선 구조를 해석. 원작 현장의 지형 스캔·사진측량·실제 암석 배치를 복제하지 않음.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'chillida_comb_wind': {'original_title': 'Peine del viento XV / The Comb of the Wind XV', 'original_artist': 'Eduardo Chillida', 'source_url': 'https://www.museochillidaleku.com/agenda/agenda/peine-del-viento/', 'source_authority': 'Chillida Leku', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '해안에 설치된1977년 작품의 각진 철 갈래를 축약. 전체 설치 공간·세 조각의 실측 배치 또는 특정 조각의 정밀 복제가 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'chillida_elogio_horizonte': {'original_title': 'Elogio del horizonte / In Praise of the Horizon', 'original_artist': 'Eduardo Chillida', 'source_url': 'https://drupal.gijon.es/es/inaugurada-la-exposicion-del-30-aniversario-del-elogio', 'source_authority': 'Ayuntamiento de Gijón', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1990년 공개된 콘크리트 조각의 열린 상부와 굵은 지지부를 축약. 원작 시공도나 형틀을 복제하지 않음.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'okamoto_tower_sun': {'original_title': '太陽の塔 / Tower of the Sun', 'original_artist': 'Taro Okamoto (岡本太郎)', 'source_url': 'https://taiyounotou-expo70.jp/en/about/', 'source_authority': 'Tower of the Sun Museum 공식 안내', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1970년 작품의 벌린 팔·얼굴·몸통을 축약. 내부 전시나 건물 구조·얼굴 원형의 정밀 복제물이 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'niki_stravinsky_firebird': {'original_title': "L'Oiseau de feu, Fontaine Stravinsky / The Firebird", 'original_artist': 'Niki de Saint Phalle (불새); 분수 전체는 Jean Tinguely와 공동 작업', 'source_url': 'https://www.kornfeld.ch/g365/d4301101520_Niki-de-Saint-Phalle-Loiseau-de-feu-fontaine-Stravinsky-Feuervogel.html', 'source_authority': 'Galerie Kornfeld, 서명·작품명·판본을 기록한 경매 원작 기록', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1983년 스트라빈스키 분수의 불새 모티프를 해석. 출처의 소형 한정판이나 분수 전체를 복제하지 않으며 샬럿의 다른 Firebird 작품과 구별함.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'hepworth_single_form': {'original_title': 'Single Form (BH 325)', 'original_artist': 'Barbara Hepworth', 'source_url': 'https://barbarahepworth.org.uk/sculptures/1964/single-form-1/', 'source_authority': 'Barbara Hepworth Estate 공식 작품 목록', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1961–1964년 작품의 위쪽 구멍과 길게 선 판을 축약. 특정 청동본의 원형·표면·치수를 복제하지 않음.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'moore_oval_with_points': {'original_title': 'Oval with Points', 'original_artist': 'Henry Moore', 'source_url': 'https://artmuseum.princeton.edu/art/collections/objects/31464', 'source_authority': 'Princeton University Art Museum', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1969–1970년 타원 청동과 마주보는 끝점을 해석. 작은 마케트 또는 특정 대형 주조본의 정밀 복제가 아님.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'calder_lobster_trap_fish_tail': {'original_title': 'Lobster Trap and Fish Tail', 'original_artist': 'Alexander Calder', 'source_url': 'https://calder.org/works/hanging-mobile/lobster-trap-and-fish-tail-1939/', 'source_authority': 'Calder Foundation', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1939년 모빌의 매달린 균형 팔과 판을 저해상도 정적 조립으로 해석. 원작의 실제 평형·운동 궤도·판 배치를 복제하지 않음.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}, 'arp_cloud_shepherd': {'original_title': 'Pastor de nubes / Cloud Shepherd (also Forme de lutin)', 'original_artist': 'Jean (Hans) Arp', 'source_url': 'https://press.moma.org/wp-content/uploads/2019/02/MoMA_CisnerosSurmoderno_Checklist_FINAL.pdf', 'source_authority': 'The Museum of Modern Art, Sur moderno 전시 체크리스트', 'interpretation_note': '프로젝트에서 직접 작성한 저해상도 절차형 3D 해석. 원작 사진·텍스처·3D 스캔·배포 메시를 다운로드하거나 삽입하지 않았으며, 박물관 또는 작가가 승인한 복제물이라는 뜻이 아님.', 'specific_scope_note': '1953년 카라카스 대학도시의 유기적 조각 양감을 축약. 실제 청동 주조본의 표면·프로파일·비례를 그대로 복제하지 않음.', 'original_artwork_rights': {'status': 'not_cleared_by_this_record', 'public_domain_claim': False, 'redistribution_permission_claim': False, 'project_license_covers_original': False, 'note': '이 항목은 원작명·작가·참조 출처를 밝히는 기록이며 원작 이용 허가나 저작권 소멸의 확인이 아님. 프로젝트 코드·자체 메시의 라이선스 표시는 묘사한 원작의 권리까지 포함하거나 재허락하지 않음. 저해상도·자체 제작이라는 이유만으로 원작 권리 문제가 해소됐다고 주장하지 않음.'}}}
+for key,entry in ORIGINAL_ATTRIBUTION.items():
+    SOURCE_INFO[key].update(entry)
--- before/src/daily_runtime46.py
+++ after/src/daily_runtime46.py
@@ -0,0 +1,41 @@
+"""전체 사전 그림을 매번 읽지 않고, 해당 날짜 자원 하나만 확인하는 실행 경로입니다."""
+from pathlib import Path
+from functools import lru_cache
+import json,sys
+from datetime import date
+from daily_subjects import FIRST,LAST,SubjectNotPrepared,SubjectCatalogError
+
+def root():
+    return Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets/daily-subjects'
+
+@lru_cache(maxsize=1)
+def index():
+    path=root()/'runtime-index.json'
+    if not path.exists():raise SubjectNotPrepared('날짜별 새 소재 배정이 아직 준비되지 않았습니다.')
+    # 27,028일의 개별 출처·주제·모션 기록까지 포함한 완성 사전의 크기를 허용합니다.
+    if path.stat().st_size>128*1024*1024:raise SubjectCatalogError('날짜 배정 사전 크기 초과')
+    value=json.loads(path.read_bytes())
+    if value.get('schema_version')!=1 or value.get('policy')!='material_once':raise SubjectCatalogError('날짜 배정 정책 불일치')
+    rows=value.get('dates')
+    if not isinstance(rows,dict):raise SubjectCatalogError('날짜 배정 형식 오류')
+    if value.get('monthly_topics_required'):
+        from month_topics46 import load_groups,validate_topic_assignments
+        plan=json.loads((root()/'month-plan.json').read_bytes())
+        validate_topic_assignments(load_groups(root()),plan,rows)
+    return rows
+
+@lru_cache(maxsize=4)
+def subject_for_date(day,country='KR'):
+    if type(day) is not date or not FIRST<=day<=LAST:raise SubjectCatalogError('지원 날짜 범위 오류')
+    key=day.isoformat();row=index().get(key)
+    if not row or row.get('status')!='prepared':raise SubjectNotPrepared('이 날짜의 새 소재 미준비: '+key)
+    # 실행 시에는 해당 날짜의 자료 한 건만 검증합니다. 전체 기간 중복은 빌드 전 검사합니다.
+    from daily_subjects import SubjectCatalog
+    catalog=SubjectCatalog(root(),[row['subject']])
+    subject=catalog.subjects[row['subject']['key']]
+    countries=row.get('countries',[])
+    if countries and country not in countries:raise SubjectNotPrepared('이 지역에 맞는 새 소재 미준비: '+key)
+    return subject,row.get('theme',subject.name)
+
+def clear():
+    index.cache_clear();subject_for_date.cache_clear()
--- before/src/daily_subjects.py
+++ after/src/daily_subjects.py
@@ -0,0 +1,157 @@
+"""소재를 다시 쓰지 않는 날짜 배정. 미준비 날짜를 반복 모형으로 채우지 않습니다."""
+from dataclasses import dataclass
+from datetime import date
+import hashlib,json,re,unicodedata
+from pathlib import Path
+
+FIRST=date(2026,12,1)
+LAST=date(2099,12,31)
+DAY_COUNT=(LAST-FIRST).days+1
+# 같은 물건의 색·행사 이름 차이를 별도 소재로 세지 않습니다.
+MATERIAL_GROUPS={'muscat':'grape','special_public_holiday':'gift_box','special_christmas_eve':'gift_box',
+                 'jeon':'korean_pancake_scallion','krapfen':'sufganiyah','paczki':'sufganiyah',
+                 'pumpkin':'special_halloween','butternut_squash':'special_halloween',
+                 'stephania_erecta':'stephania_pierrei','jatropha_berlandieri':'jatropha_cathartica',
+                 'pectinaria_koreni':'lagis_koreni'}
+
+class SubjectCatalogError(ValueError):
+    pass
+
+class SubjectNotPrepared(SubjectCatalogError):
+    pass
+
+def identity(value):
+    if not isinstance(value,str) or not value.strip():
+        raise SubjectCatalogError('소재 식별자가 비었습니다.')
+    key=re.sub(r'[\W_]+','',unicodedata.normalize('NFKC',value).casefold())
+    if not key:raise SubjectCatalogError('유효한 소재 이름이 비었습니다.')
+    return key
+
+@dataclass(frozen=True)
+class Subject:
+    key:str
+    name:str
+    aliases:tuple
+    preview:str
+    preview_sha256:str
+    renderer:str
+    render_key:str
+    event_kinds:tuple=()
+    material_key:str=''
+
+class SubjectCatalog:
+    """정규 소재 ID와 동의어 검수에 근거합니다. ID만으로 의미 차이를 증명하지 않습니다."""
+    def __init__(self,root,rows):
+        self.root=Path(root).resolve()
+        self.subjects={};self.aliases={};self.images={};self.materials={};self.meshes={}
+        for row in rows:
+            value=Subject(row['key'],row['name'],tuple(row.get('aliases',[])),row['preview'],
+                          row['preview_sha256'],row['renderer'],row['render_key'],tuple(row.get('event_kinds',[])),row.get('material_key',''))
+            if value.key in self.subjects:raise SubjectCatalogError('중복 소재 ID: '+value.key)
+            raw_path=self.root/value.preview
+            path=raw_path.resolve()
+            if not path.is_relative_to(self.root) or raw_path.is_symlink():raise SubjectCatalogError('그림 경로 범위 오류')
+            if not path.is_file():raise SubjectNotPrepared('그림 파일 미준비: '+value.name)
+            actual=hashlib.sha256(path.read_bytes()).hexdigest()
+            if actual!=value.preview_sha256:raise SubjectCatalogError('그림 파일 해시 불일치: '+value.name)
+            if actual in self.images:raise SubjectCatalogError('같은 그림 재사용: '+value.name)
+            if value.renderer not in ('builtin_object','mesh_npz') or not value.render_key:
+                raise SubjectNotPrepared('모션 렌더 자원 미준비: '+value.name)
+            from calendar_specials import subject_for_id
+            try:spec=subject_for_id(value.render_key)
+            except KeyError:raise SubjectNotPrepared('등록되지 않은 실제 모형: '+value.render_key)
+            if value.renderer=='builtin_object':
+                if value.key!='builtin:'+spec.key:raise SubjectCatalogError('동일 모형의 다른 소재 ID 사용 금지')
+                material=MATERIAL_GROUPS.get(spec.key,spec.key)
+            else:
+                from external_subjects46 import record,load_geometry
+                try:external=record(value.render_key,require_reviewed=True);load_geometry(value.render_key)
+                except (ValueError,KeyError,OSError) as error:raise SubjectNotPrepared(str(error)) from error
+                material=external['material_key']
+                if value.key!='material:'+material:raise SubjectCatalogError('외부 모형의 정규 소재 ID 불일치')
+                digest=external['sha256']
+                if digest in self.meshes:raise SubjectCatalogError('같은 실제 메시 재사용')
+                self.meshes[digest]=value.key
+            if value.material_key and identity(value.material_key)!=identity(material):raise SubjectCatalogError('원본과 다른 소재 식별자 사용 금지')
+            material=identity(material)
+            if material in self.materials:raise SubjectCatalogError('같은 소재의 품종·색·행사 이름 중복: '+value.name)
+            aliases={identity(x) for x in (value.name,*value.aliases,spec.name,spec.key,material)}
+            for alias in aliases:
+                if alias in self.aliases:raise SubjectCatalogError('소재 이름·동의어 중복: '+value.name)
+            for alias in aliases:self.aliases[alias]=value.key
+            self.materials[material]=value.key;self.images[actual]=value.key;self.subjects[value.key]=value
+
+    @classmethod
+    def load(cls,folder):
+        root=Path(folder)
+        data=json.loads((root/'subjects.json').read_bytes())
+        if data.get('schema_version')!=1:raise SubjectCatalogError('소재 사전 버전 오류')
+        return cls(root,data['subjects'])
+
+class DailyAssignments:
+    @classmethod
+    def load(cls,folder):
+        root=Path(folder)
+        data=json.loads((root/'assignments.json').read_bytes())
+        if data.get('schema_version')!=1:raise SubjectCatalogError('날짜 배정 버전 오류')
+        result=cls(SubjectCatalog.load(root),data['assignments'])
+        result.release_folder=root
+        result.monthly_topics_required=data.get('policy')=='monthly_topic_material_once'
+        if data.get('policy')=='monthly_topic_material_once':
+            from month_topics46 import load_groups,validate_topic_assignments
+            plan=json.loads((root/'month-plan.json').read_bytes())
+            index=json.loads((root/'runtime-index.json').read_bytes())['dates']
+            validate_topic_assignments(load_groups(root),plan,index)
+            mapped={day:row['subject']['key'] for day,row in index.items() if row.get('status')=='prepared'}
+            if mapped!={day.isoformat():subject for day,subject in result.dates.items()}:
+                raise SubjectCatalogError('실행 사전과 날짜별 주제 배정 불일치')
+        return result
+
+    def __init__(self,catalog,rows):
+        self.catalog=catalog;self.dates={};self.used={};self.countries={}
+        for row in rows:
+            day=date.fromisoformat(row['date']);subject=row['subject']
+            if not FIRST<=day<=LAST:raise SubjectCatalogError('날짜 범위 오류')
+            if day in self.dates:raise SubjectCatalogError('같은 날짜의 이중 배정')
+            if subject not in catalog.subjects:raise SubjectNotPrepared('실제 소재가 없는 배정: '+subject)
+            if subject in self.used:raise SubjectCatalogError('소재 재사용: '+subject)
+            event=row.get('event_kind')
+            if event and event not in catalog.subjects[subject].event_kinds:
+                raise SubjectCatalogError('해당 행사로 검토되지 않은 소재: '+subject)
+            self.dates[day]=subject;self.used[subject]=day
+            countries=row.get('countries',[])
+            if not isinstance(countries,list) or any(not isinstance(x,str) or not re.fullmatch('[A-Z]{2}',x) for x in countries):
+                raise SubjectCatalogError('소재 지원 국가 형식 오류')
+            self.countries[day]=tuple(sorted(set(countries)))
+
+    def for_date(self,day):
+        if type(day) is not date or not FIRST<=day<=LAST:raise SubjectCatalogError('지원 날짜 범위 오류')
+        if day not in self.dates:raise SubjectNotPrepared('이 날짜의 새 소재가 아직 준비되지 않았습니다: '+day.isoformat())
+        return self.catalog.subjects[self.dates[day]]
+
+    def readiness(self):
+        limited=sum(bool(x) for x in self.countries.values())
+        return {'complete':len(self.dates)==DAY_COUNT and not limited,'required_days':DAY_COUNT,'assigned_days':len(self.dates),
+                'prepared_subjects':len(self.catalog.subjects),'unprepared_days':DAY_COUNT-len(self.dates),
+                'region_limited_days':limited,
+                'additional_subjects_needed':max(0,DAY_COUNT-len(self.catalog.subjects)),
+                'policy':'정규 소재 ID·동의어·그림 파일 중복 거부. 미준비 날짜 대체 없음'}
+
+    def require_release_ready(self):
+        report=self.readiness()
+        if not report['complete']:
+            raise SubjectNotPrepared(f"배포 보류: {report['unprepared_days']:,}일의 새 소재 미준비, {report['region_limited_days']:,}일의 전 지역 소재 미준비입니다.")
+        if getattr(self,'monthly_topics_required',False):
+            from calendar_release46 import verify_motions
+            verify_motions(self.release_folder)
+        return report
+
+    def require_app_release_ready(self):
+        """등록 모형과 검증된 PNG의 기능 배포. GIF 배포 검사는 별도입니다."""
+        report=self.readiness()
+        if not self.dates:raise SubjectNotPrepared('배포 보류: 사용할 수 있는 날짜 소재가 없습니다.')
+        if not getattr(self,'monthly_topics_required',False):
+            raise SubjectCatalogError('기능 배포에 필요한 월별 주제 검사가 없습니다.')
+        return {**report,'app_assets_ready':True,'all_artwork_complete':report['complete'],
+                'runtime_animation':'registered GPU models',
+                'gif_distribution_verified':False}
--- before/src/decade_botanical46.py
+++ after/src/decade_botanical46.py
@@ -0,0 +1,1300 @@
+"""Individually specified edible, botanical and festival meshes for the decade calendar.
+
+Shared primitives are construction tools; each entry has its own structural recipe.
+No dates, palette variants or cultivars create additional subject identities.
+"""
+import math
+from types import MappingProxyType
+from calendar_catalog import ObjectSpec
+
+# key | Korean subject | display color | modeled identifying anatomy
+_ROWS = '''
+carrot|당근|D88839|좁아지는 원뿔 뿌리와 갈라진 잎
+radish|무|E7E2C8|흰 긴 뿌리와 어깨의 잎자루
+beetroot|비트|8F3450|납작한 뿌리와 붉은 잎맥
+turnip|순무|B57AB7|넓은 어깨와 가는 뿌리꼬리
+sweet_potato|고구마|9D5967|양끝이 가늘고 굽은 덩이뿌리
+potato|감자|B89B64|비대칭 덩이줄기와 패인 눈
+cassava|카사바|916C43|거친 긴 원통 뿌리의 흰 절단면
+taro|토란|A08267|동심 섬유 고리가 있는 뾰족한 알줄기
+ginger_root|생강|C9A471|갈라지는 마디와 둥근 지근
+turmeric|강황|CC762E|가지 친 가는 뿌리와 주황 단면
+lotus_root|연근|D5C39A|구멍이 방사형으로 뚫린 원통
+burdock|우엉|A38760|가늘고 매우 긴 뿌리와 측근
+onion|양파|D5AC73|층진 둥근 비늘줄기와 마른 목
+shallot|샬롯|BB7886|쌍으로 갈라진 작은 긴 비늘줄기
+garlic|마늘|E1D4AE|둥글게 둘러싼 독립된 마늘쪽
+leek|리크|B3C9A2|굵은 흰 잎집과 펼쳐진 납작한 잎
+scallion|대파|CFDDAD|긴 흰 잎집과 속이 빈 푸른 잎
+asparagus|아스파라거스|789C4B|곧은 줄기와 비늘로 감싼 창끝
+celery|셀러리|AEC482|세로 골이 있는 갈라진 잎자루
+fennel_bulb|펜넬|D4DCAD|겹친 납작한 구근과 실 같은 잎
+broccoli|브로콜리|54874C|두꺼운 가지와 작은 꽃봉오리 무리
+cauliflower|콜리플라워|E3DDC2|조밀한 꽃봉오리와 감싸는 잎
+romanesco|로마네스코|B4C879|나선으로 배치된 원뿔 꽃봉오리
+artichoke|아티초크|7E9B6D|비늘처럼 겹쳐진 두꺼운 포엽
+brussels_sprout|방울양배추|99B46F|작은 구형 잎눈의 감긴 잎
+cabbage|양배추|B2C492|넓고 둥글게 포개진 잎
+napa_cabbage|배추|D4DB9A|세로로 긴 결구와 흰 중심 잎맥
+bok_choy|청경채|7FAD67|숟가락형 녹색 잎과 굵은 흰 자루
+kale|케일|638753|깊게 주름진 넓은 잎
+spinach|시금치|668E4E|삼각형 잎과 가는 줄기 묶음
+okra|오크라|87A455|다섯 능선의 뾰족한 꼬투리
+cucumber|오이|6D9251|긴 원통 몸체의 작은 돌기
+zucchini|주키니|6A8F54|한쪽이 굵은 긴 몸체와 굵은 꼭지
+eggplant|가지|71527E|아래가 불룩한 몸체와 별형 꽃받침
+bell_pepper|파프리카|D19E42|세 개의 부푼 방과 짧은 굽은 꼭지
+chili|고추|C95946|길게 휘어 끝이 가늘어지는 꼬투리
+peas|완두콩|8FB66B|벌어진 긴 꼬투리 속 동그란 콩
+broad_bean|잠두|A4B980|두꺼운 꼬투리와 납작한 콩
+corn_cob|옥수수|D5BD62|규칙적인 낟알과 벗겨진 긴 포엽
+pumpkin|호박|D49A4B|굵은 세로 골과 각진 꼭지
+butternut_squash|버터넛호박|D4B386|긴 목과 팽창한 아래 씨방
+bitter_melon|여주|8DAB5F|울퉁불퉁한 주름과 가는 양끝
+chayote|차요테|AAC084|세로 접힘과 움푹한 한쪽 끝
+avocado|아보카도|8B9A5F|두꺼운 껍질과 한 개의 큰 씨
+lychee|리치|CA857B|거친 껍질 속 흰 과육과 갈색 씨
+rambutan|람부탄|C86658|붉은 껍질 전체의 굽은 긴 털
+durian|두리안|A3A16D|길쭉한 몸체 전체의 굵은 가시
+jackfruit|잭프루트|AAA363|큰 원통 열매의 촘촘한 작은 돌기
+custard_apple|커스터드애플|ABC08A|겹비늘처럼 나뉜 큰 표면 조각
+mangosteen|망고스틴|794E76|두꺼운 둥근 껍질과 네 장의 꽃받침
+passion_fruit|패션프루트|8F637A|반으로 열린 껍질 속 수많은 씨
+cacao_pod|카카오 열매|B58B51|길쭉한 방추형의 깊은 세로 능선
+tamarind|타마린드|AD895E|콩마다 잘록한 휘어진 갈색 꼬투리
+physalis|꽈리|D38C48|종이 같은 다섯 모서리의 부푼 꽃받침
+longan|용안|BAA477|얇은 껍질을 벗긴 투명 과육과 검은 씨
+soursop|그라비올라|87A06B|하트형 큰 열매와 굽은 작은 가시
+breadfruit|빵나무 열매|AAB97B|방사상 다각 무늬의 큰 구형 열매
+jujube|대추|A65D4A|윤기 나는 타원과 깊은 꼭지 골
+date_fruit|대추야자 열매|A97A4F|세로로 주름진 긴 열매와 큰 씨
+olive_fruit|올리브 열매|929C5B|긴 타원과 한쪽에 열린 씨 자리
+chestnut|밤|9B6846|뾰족한 꼭대기와 넓은 밝은 밑면
+walnut|호두|AF926A|두 반쪽 껍질과 깊게 굽은 주름
+peanut|땅콩|D1B889|두 개의 방과 촘촘한 껍질 격자
+pistachio|피스타치오|C4BD8B|벌어진 두 껍질 속 녹색 알맹이
+cashew|캐슈너트|D7C59C|비대칭으로 휘어진 콩팥형 알맹이
+almond|아몬드|B98C5D|뾰족한 긴 타원과 세로 표면 홈
+hazelnut|헤이즐넛|B58B59|둥근 알과 톱니 모양 포엽
+pecan|피칸|AA8154|길쭉한 두쪽 알맹이의 깊은 골
+macadamia|마카다미아|B79669|두꺼운 껍질의 둥근 절단면
+brazil_nut|브라질너트|9E7C55|삼각 쐐기형의 굵은 껍질
+acorn|도토리|AA8A5E|긴 견과와 거친 반구형 깍정이
+baguette|바게트|D4AF75|긴 빵의 사선 칼집
+croissant|크루아상|D3AA70|여러 겹이 감긴 초승달 빵
+pretzel|프레첼|BD8D55|세 구멍이 있는 교차 매듭 빵
+bagel|베이글|CEAD78|가운데가 뚫린 두꺼운 고리 빵
+brioche|브리오슈|CDA56B|주름진 밑빵 위 작은 둥근 머리
+focaccia|포카치아|CFB27C|납작한 사각 빵의 깊은 손가락 자국
+sourdough|사워도우|B89968|둥근 빵의 벌어진 십자 칼집
+naan|난|D7C18E|불규칙한 긴 물방울형과 부푼 기포
+pita|피타|D2BB8B|입구가 열린 납작한 빵 주머니
+waffle|와플|D0AB6B|돌출 테두리와 사각 격자 홈
+pancake|팬케이크|D7B779|세 장의 얇은 원반과 녹는 버터
+crepe|크레이프|D9C18C|접힌 얇은 삼각형 반죽의 층
+cannoli|카놀리|BC945F|양끝이 열린 바삭한 관과 크림
+churro|추로스|B98A53|별 모양 단면의 긴 튀김
+cinnamon_roll|시나몬롤|CAAA78|윗면의 진한 소용돌이 층
+macaron|마카롱|D09BA6|두 둥근 껍질 사이 크림과 거친 발
+madeleine|마들렌|D3B47C|부채 모양 조개 홈과 등쪽 봉긋함
+financier|피낭시에|BC945C|낮은 직사각형 빵과 솟은 중앙
+scone|스콘|CBB187|쪼개지는 거친 층과 삼각 모서리
+muffin|머핀|BDA06C|골이 진 종이컵 위 버섯형 빵
+cupcake|컵케이크|CCA1B0|주름진 컵과 높이 감긴 크림
+cream_puff|슈크림|CCAA72|갈라진 둥근 슈와 옆면 크림층
+eclair|에클레어|AB7953|긴 슈 위 초콜릿 코팅
+mille_feuille|밀푀유|C9AA7C|얇은 직사각 페이스트리와 크림 층
+opera_cake|오페라 케이크|876447|정사각형의 얇은 커피크림 층
+swiss_roll|롤케이크|D3BA8B|원통 단면의 나선 크림
+baumkuchen|바움쿠헨|C8AA7C|가운데 구멍과 동심원 층
+cheesecake|치즈케이크|DED0A1|삼각 치즈층 아래 과자 받침
+pavlova|파블로바|E2DCCA|움푹한 머랭 둥지와 위의 크림
+meringue|머랭|E5DED0|홈을 따라 뾰족해지는 나선 봉우리
+panna_cotta|판나코타|E3DDC8|작은 뒤집은 푸딩과 과일 소스
+creme_brulee|크렘브륄레|CDB17A|낮은 라메킨과 얇은 탄 설탕판
+flan|플란|DBBB81|원뿔대 커스터드 위 흐른 캐러멜
+baklava|바클라바|C6A471|마름모꼴 견과 페이스트리의 층
+lokum|로쿰|D6B0AB|분가루를 입힌 반투명 사각 과자
+halva|할바|C4B28C|얇은 결이 난 삼각 참깨 과자
+marzipan|마지팬|D8C495|길쭉한 아몬드 반죽과 잘린 단면
+nougat|누가|DBD0AF|직사각 흰 과자에 박힌 견과
+rice_ball|주먹밥|D7D6BE|삼각 밥 덩어리를 감싼 김
+sushi_nigiri|니기리 초밥|D3B3A0|낟알 밥 위 길고 얇은 생선살
+maki_roll|김초밥|86926D|검은 원통 단면의 밥과 중앙 소
+kimbap|김밥|8A966D|여러 색의 길쭉한 재료가 든 김말이
+bibimbap|비빔밥|9AA36B|넓은 그릇 안 방사형 채소와 달걀
+tteokbokki|떡볶이|BC6042|붉은 소스 속 짧은 원통 떡
+mandu|만두|D6C7A2|반달 껍질의 접어 주름진 가장자리

```
