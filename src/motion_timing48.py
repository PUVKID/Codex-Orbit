"""UI animation pacing targets; this is not a monitor presentation measurement."""
QUALITY_FPS={'eco':30,'balanced':60,'high':120}

def target_fps(quality):
    return QUALITY_FPS.get(quality,60) if isinstance(quality,str) else 60

def frame_interval(quality):
    return max(1,round(1000/target_fps(quality)))
