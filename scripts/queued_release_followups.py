"""Publish reviewed Orbit follow-up drafts only after their source is on main."""
from datetime import datetime
import re
from urllib.error import HTTPError

REPOSITORY = 'PUVKID/Codex-Orbit'
PREFIX = '/repos/' + REPOSITORY + '/'
VERSIONS = {
    'v4.9.2': 'orbit-492',
    'v4.9.3': 'orbit-493',
    'v4.9.4': 'orbit-494',
    'v5.0.0': 'orbit-500',
}
SHA1 = re.compile('[0-9a-f]{40}')

def eligible(records, queue, state, now):
    published = state.get('published', {})
    indexed = {entry['id']: entry for entry in queue['entries']}
    seen = set()
    for record in records:
        tag = record['tag_name']
        if tag not in VERSIONS or tag in seen or record['repository'] != REPOSITORY:
            raise ValueError('Unexpected Orbit follow-up release')
        seen.add(tag)
        required = VERSIONS[tag]
        entry = indexed[required]
        when = datetime.fromisoformat(record['not_before'])
        if when.tzinfo is None or record['not_before'] != entry['not_before']:
            raise ValueError('Release date does not match the source package')
        if record['required_ids'] != [required] or not SHA1.fullmatch(record['source_commit']):
            raise ValueError('Unreviewed source selection')
        if now < when or required not in published:
            continue
        if published[required]['payload_commit'] != entry['payload_commit']:
            raise ValueError('Published source payload differs from the approved package')
        yield record

def run(records, queue, state, now, api, check_assets, apply):
    for record in eligible(records, queue, state, now):
        tag = record['tag_name']
        target = record['source_commit']
        endpoint = PREFIX + 'releases/' + str(record['release_id'])
        release = api(endpoint)
        if release['tag_name'] != tag or release['prerelease']:
            raise ValueError('Unexpected draft release')
        check_assets(record, api(endpoint + '/assets'))
        reviewed = api(PREFIX + 'git/ref/heads/review/' + VERSIONS[tag] + '-source')
        if reviewed['object']['type'] != 'commit' or reviewed['object']['sha'] != target:
            raise ValueError('Reviewed source branch no longer matches')
        try:
            tagged = api(PREFIX + 'git/ref/tags/' + tag)
        except HTTPError as e:
            if e.code != 404:
                raise
            tagged = None
        if tagged and (tagged['object']['type'] != 'commit' or tagged['object']['sha'] != target):
            raise ValueError('Release tag already identifies different source')
        if not release['draft']:
            if not tagged:
                raise ValueError('Published release tag could not be confirmed')
            continue
        if not apply:
            continue
        out = api(endpoint, 'PATCH', {'draft':False, 'target_commitish':target, 'make_latest':'legacy'})
        if out['draft'] or out['tag_name'] != tag:
            raise ValueError('Release publication did not complete')
        tagged = api(PREFIX + 'git/ref/tags/' + tag)
        if tagged['object']['type'] != 'commit' or tagged['object']['sha'] != target:
            raise ValueError('Published release tag verification failed')
        print('Published verified release:', out['html_url'])
