from .pipeline import Draft, StagePlan, Step

ACTIVE_PLAN = StagePlan(
    drafts=(

        Draft(start='plain', model='gpt-6.2-sol', effort='high'),
    ),
    steps=(
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), focus=('materials', 'shape'), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6-astra', 'high'),), focus=('materials', 'shape'), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6-astra', 'high'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'max'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6-astra', 'high'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),

        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
    ),
    draft_keep=1,
    fill=0.999,
    render_cap=76,
    keep_dark=True,
)



from dataclasses import replace as _replace
from .prompts import PLAYBOOK as _PLAYBOOK
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_replace(step, nudge=step.nudge + _PLAYBOOK) if index in (2, 4) else step
                                               for index, step in enumerate(ACTIVE_PLAN.steps)))





ACTIVE_PLAN = _replace(ACTIVE_PLAN, tail=(ACTIVE_PLAN.steps[-1],) * 2)


_LA_NUDGE = ' This is a careful edit, not a rebuild: never remove, merge or simplify any part the module has now; every part that exists before this edit must still exist after it. Fix the details part by part where the module differs from the photo (small part shapes, edges and rims, holes, joints, trims, text and surface detail), each with a small SEARCH/REPLACE edit.'
_LA = list(ACTIVE_PLAN.steps)
for _i in (6, 8):
    assert _LA[_i].rewrites and _LA[_i].nudge, _i
    _LA[_i] = _replace(_LA[_i], rewrites=(("gpt-6.2-astra", "high"),), fallback=None, patch=True,
                       nudge=_LA_NUDGE + _LA[_i].nudge)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_LA))


_P14 = 14
assert len(ACTIVE_PLAN.steps) >= _P14
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=ACTIVE_PLAN.steps[:_P14])


_R25 = list(ACTIVE_PLAN.steps)
for _i in (1, 4):
    assert _R25[_i].rewrites[0][0] == 'gpt-6-astra', _i
    _R25[_i] = _replace(_R25[_i], rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'))
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_R25))


_SKC = list(ACTIVE_PLAN.steps)
assert _SKC[0].focus and _SKC[0].focus[0] == 'materials', _SKC[0].focus
_SKC[0] = _replace(_SKC[0], focus=('shapekc',))
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_SKC))


_RL = (" Also make every raised decoration the photo shows (sculpted figures, reliefs, embossing, carved patterns, feathers"
       " and other attached pieces) as real 3D geometry, not a texture, with its size and height as in the photo.")
_FS = list(ACTIVE_PLAN.steps)
assert "small visible details" in _FS[8].nudge and "raised decoration" not in _FS[8].nudge
_FS[8] = _replace(_FS[8], nudge=_FS[8].nudge + _RL)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_FS))



_VP = "\n\n" + "The current module is checked work, not a draft. Change a part only when you can name what is wrong with it against the photo. Copy every other part as it is, with its code, numbers, colours and textures unchanged: do not re-estimate, re-tune or re-write it on the way. A part the judge's notes say both versions capture, or name as better in the current module, counts as right unless the same notes or the photo show a fault in it. This limits nothing you fix: any part the photo or the notes show wrong, simplified or missing you may change, rebuild or add as boldly as the fix needs."
_VPS = list(ACTIVE_PLAN.steps)
assert _VPS[5].rewrites and not _VPS[5].patch and _VPS[5].rewrites[0][1] == 'max' and _VP not in _VPS[5].nudge
_VPS[5] = _replace(_VPS[5], nudge=_VPS[5].nudge + _VP)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_VPS))


_LE = list(ACTIVE_PLAN.steps)
assert len(_LE) == 14 and _LE[9].gate_views == 2 and not _LE[9].patch and _LE[5].rewrites[0][1] == 'max'
_PARTS = (" Before anything else, compare the reference photo with the current model part by part and find what a viewer would see"
          " as wrong at first glance. Fix these, the ones that cover the most of the picture first: a part the photo shows that the"
          " model lacks or only hints at with a stub or a plain block; a part whose colour or material plainly differs from the"
          " photo; a part with the wrong shape or size, or in the wrong place; a plain surface where the photo shows a pattern, a"
          " print or relief. Finish the two or three biggest of them completely, with real geometry where the photo shows depth,"
          " instead of many tiny touches. Do not add a part the photo does not show. Keep the pose, the overall proportions and"
          " every part that already matches as they are.")
ACTIVE_PLAN = _replace(ACTIVE_PLAN, full=tuple(_LE), steps=tuple(_LE[:5]) + (
    _replace(_LE[9], rewrites=(("gpt-6.3-astra", "high"),), fallback=None, patch=True, nudge=_PARTS),) * 9)


_LANDMARKS = (
    " Before writing code, name the three to five largest visible parts in the photo and in the current front views."
    " For each, compare its width and height relative to the whole object, its center relative to adjacent parts,"
    " its tilt, and which part overlaps which. Identify the single largest mismatch in those relationships and fix"
    " that part's geometry or position in this rewrite. Make the corrected relationship visible in the renders."
    " Do not substitute tiny surface details for this correction; do not move or rebuild parts whose layout already"
    " matches. Keep the existing colors, materials, text, openings and pose unless the photo clearly requires a change."
)
_LS = list(ACTIVE_PLAN.steps)
assert _LS[0].focus == ('shapekc',)
_LS[0] = _replace(_LS[0], nudge=_LS[0].nudge + _LANDMARKS)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_LS))


# The first module and every round are written by the late edit model. A photo whose first module fails goes back to USUAL_PLAN.
USUAL_PLAN = ACTIVE_PLAN
_KEPT = "Keep the pose, the overall proportions and every part that already matches as they are."
assert _PARTS.endswith(_KEPT)
_LARGE = " Start with the largest surfaces: what covers most of the picture and differs from the photo comes before any detail."
_OPENING = (" Keep every part that already matches. The current module is a first version that nobody has checked yet: set the outline,"
            " the pose and the proportions of the whole object right before anything else, and where a part is wrong as a whole,"
            " write its lines anew instead of adjusting its numbers.")
_SECOND = (" Before anything else, go through the object part by part, compare the reference photo with the current model, and list for"
           " yourself the six to ten differences a careful viewer would find: a part that is missing or not in the photo, a wrong count,"
           " shape, size or place, a colour or material that is off, a missing print, pattern, seam or edge. Correct them one after the"
           " other, the ones that are easiest to see first, and finish each before the next. Then add the small things the photo shows"
           " and the model lacks. Do not add a part the photo does not show. Keep the pose, the overall proportions and every part that"
           " already matches as they are.")
_EDIT = _LE[9]
ACTIVE_PLAN = _replace(
    ACTIVE_PLAN, full=(), drafts=tuple(_replace(draft, model="gpt-6.3-astra", effort="medium") for draft in ACTIVE_PLAN.drafts),
    steps=tuple(_replace(_EDIT, rewrites=(("gpt-6.3-astra", "high"),), fallback=None, patch=True, info=(),
                         nudge=(_SECOND + _LARGE if k else _PARTS.removesuffix(" " + _KEPT) + _OPENING + _LARGE + _PLAYBOOK))
                for k in range(14)))
