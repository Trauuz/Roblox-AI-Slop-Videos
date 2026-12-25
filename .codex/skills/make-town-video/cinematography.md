# Directing a moving scene

Use this guide with the staging section of SKILL.md. Apply the camera and lighting principles to new
stories. Use the walking setup when people travel for several seconds. Preserve the user's script and
any requested style. Invent the route, stakes, wardrobe and action for the current story.

## Direct the scene around what the viewer needs to see

Choose the shot that makes the next piece of information clear. Vary the order to fit the story.

- **Reveal the scale of a situation.** Open close on a face in motion with a slight camera tilt.
  Level the horizon as the character lifts their head. Pull back until the companions are visible.
  Let their expressions register, then rise to show the route and the scale of what lies ahead
  or behind. Keep the lead in view throughout the move.
- **Show a physical detail.** Drop to ground level when a step, obstacle or object explains what
  happens next. Let the pavement sweep through the foreground. Frame the important contact
  above or below the captions and hold long enough to see the result.
- **Stage a conversation in motion.** Let the listener react before cutting to their reply.
  Widen enough to see a gesture and the next step. Turn the head toward the other speaker
  while the hips and feet stay aligned with the route.
- **Establish distance.** Use a high angle to show how far the group must travel. Return to
  ground level and let a nearby object pass across the edge of the frame to convey speed.
- **Track a group.** Move backward at the walkers' pace with a little sideways drift. Keep
  their apparent size steady while road markings slide diagonally beneath them. Stagger the
  steps so each walker has a distinct rhythm.
- **Time a physical joke.** Cut from the cause to the face of the person who notices it.
  Widen to clarify who did what, then cut close on the consequence.
- **Show time passing.** Match a landmark or insert a clock before changing the light. Keep
  the walkers in their lanes as warm daylight gives way to deep blue shadows. For dawn, bring
  a pink glow back along the horizon before the sun reaches the characters.

Start near 0.8 seconds per shot for a fast sequence. Allow 0.7–1.3 seconds per conversational
angle and 1.5–2.7 seconds for a wider reveal. Reserve 0.3–0.6 second inserts for instantly
recognizable details. Give a new location or a small sign more time than a surprised glance.
Keep each shot within the project's three-second limit.

## Build the route before placing cameras

1. Decide what the viewer needs to discover. Map a start mark, direction, obstacle and destination.
   Pick a set whose `stage` in `bounce/core/setinfo.py` fits that distance. Check the ground under every
   foot. Supply a new set if the story requires a road the available sets cannot show.
2. Give each walker a lane. For the example below the cast walks along +Y at yaw 0 in lanes five
   studs apart. Start adjacent walkers 0.125–0.25 s apart and offset their depth slightly. Check arm
   clearance at maximum swing. Use a curb, fence or row of windows to make speed visible.
3. Keep one uninterrupted walk inside **one beat with several shots**. Combine neighboring sentences
   that share a route, retaining every word in order. Recount the wN marks and check them against
   timings.json. Each beat rebuilds actors. At a necessary boundary, match the outgoing formation,
   gaze, wardrobe and screen direction. Cut away to an insert if the step phase would jump.
4. Use `walk` for sustained travel. Preserve opposite arm and leg swings, a small weight shift toward
   the planted foot and a quiet head. Show fatigue through a head dip, delayed glance or drooping
   expression. Reserve `run` for a visible change of urgency. Keep the stride going through dialogue.
   Use `look` to turn the head and upper body, `turn` when the route changes. Avoid keying both arms
   through a walk unless the action needs them.
5. Set `"stop":false` and place the destination beyond the last visible step. This suppresses the stop
   pose. Translation still slows and ends at the destination. For continuing travel, allow about
   5.3 studs/s with the example gait or 12 studs/s with the stock brisk walk, plus a couple of studs
   of clearance. Verify the baked motion. For a deliberate stop let the body settle over the feet.

## Movement checks

For every shot, list who moves, who stays put, where each should end, and how they get there.
Check all cast members, background walkers, animals, riders and vehicles. Compare the intended
action with the final animation. A character walking across the screen can be facing forward in
the world. Compare body direction with the path on the ground, independent of the camera.

- For forward travel, aim the hips or animal's chest along the path. Recompute heading as the path
  curves. With a +Y forward model, use yaw in radians `atan2(-dx, dy)`. For other models calibrate
  the actual local forward axis first. Keep the last heading during a pause. Rotate the camera to get
  a three-quarter view. Turning the body alone makes it slide sideways.
- Check foot or hoof plants against a fixed ground detail. Match stride length and cadence to speed.
  Attach the rider to the saddle's local position and orientation through turns, bobs and stops.
  Let the head look independently. Check wheel direction and ground contact for vehicles.
- Inspect the first and last frame, at least two strides when available, turns and cut boundaries.
  If a tracking shot masks drift, check a fixed overhead or side view. Check for feet cycling in
  place, frozen legs during travel, reversed motion, teleports, loose riders and missed stops.
  Preserve deliberate sidesteps, skids, backing up and resting poses when the action calls for them.
- Run `make_video.py check`. TRAVEL samples standard walk segments for all actors. Custom motion
  added in Blender can replace those transforms. For each such rig run the following check **after**
  its final overrides, during a preflight pass through frames in order. Start a new list for each
  continuous forward move. Split at teleports, hidden intervals and intentional changes of movement
  mode. Never split just because the camera cuts.

```python
# In Blender, with bounce/tools on sys.path. Initialize samples = [] before each forward move.
# After applying animation at each frame, use the evaluated body root, not a rotating head or wheel.
import bpy
from mathutils import Vector
from shot_check import check_travel

def sample_motion(samples, body, seconds, local_forward=(0, 1, 0)):
    graph = bpy.context.evaluated_depsgraph_get()
    world = body.evaluated_get(graph).matrix_world
    p = world.translation
    f = world.to_3x3() @ Vector(local_forward)
    samples.append((seconds, p.x, p.y, f.x, f.y))

# After sampling the entire move, before starting the render:
def verify_motion(body, samples):
    if len(samples) < 2:
        raise ValueError(f"Missing travel samples for {body.name}")
    errors = check_travel(body.name, samples)
    if errors:
        raise ValueError(errors[0])
```

Fix the source motion, then rerun the checks and preview. A passing direction check alone cannot
establish that the correct action happened. Verify the gait, destination and timing visually too.

## Choose a camera for each change in information

Start the shots list at zero. Each row below is an alternative shot object. Adapt roles, timing and
angles to the action. In plan.json `az` is relative to the first actor unless `world_az` is true.
A group's first actor is the tracking target. Put the stable center walker first.

- **Stay with the group.** `{"at":0,"on":["leo","mia","jax"],"size":"group","height":"chest","az":0,"move":"hold","follow":true}`
  keeps the lens steady while the camera travels. Check the outer arms at the start, middle and end.
  If the group crowds the edges, ease farther back or reduce the number of people in frame.
- **Start a reply in motion.** `{"at":"w4","on":"mia","size":"close","az":16,"move":"push","amount":0.12,"follow":true,"face_y":0.39}`.
  Stage the other speaker looking back across frame. Check both eyelines after auto-rotation. A face
  change, a glance or a blink can carry the line. Save a punch for the one word that changes the scene.
- **Change perspective.** `{"at":"w7","on":"leo","size":"medium","height":"ground","az":26,"move":"push","amount":0.10,"follow":true}`.
  Try this for a step or looming obstacle. For a small static object use `"on":"prop:<name>"` without
  follow. A moving handheld detail needs a separately framed insert. Preview that its letters or
  physical contact read at phone size.
- **Show geography.** `{"at":"w10","on":["leo","mia","jax"],"size":"wide","height":"high","az":12,"move":"pull","amount":0.18,"follow":true}`.
  Keep the horizon intelligible. Come back to a face before the next emotionally important line.

Use near, middle and distant objects moving at different apparent speeds. Keep the camera smooth
across each footfall. Avoid a repeated in/out zoom on every line. Switch sides only after a neutral
front view or an establishing angle makes the new positions obvious. Cut on a foot plant or a gaze
change. For a continuous rise use the clip-level example below. A fixed high angle alone cannot
make the camera rise.

## Light the route

- **Low sun.** Start with the daylight override below on a day exterior. Keep one side of the face
  warm, a cooler shadow side, a readable sky and long diagonal shadows. Keep sun direction fixed
  in world space between reverse angles. Reduce exposure if a pale face loses its eyes or mouth.
- **Night.** Use the set's night version or the exterior override below. Stage walkers through separate
  pools of light with cool shadows and a few warm windows, lamps or headlights. A look changes
  illumination. Visible lamps and their local lights must exist in the set. Check night faces between
  light sources and raise local fill if expressions disappear. Keep the background darker than skin.
- **Time passing.** For a dawn transition use a cooler, dimmer variation of the daylight sky first,
  then warm the horizon and bring back directional shadows. Match the same lane and landmark.
  A look is constant within a beat. Change it at a cut. Keep interiors on their own room presets.
- Keep the far background recognizable in a wide shot. Let the ground texture and edges of buildings
  supply depth. Check the graded preview for blown highlights, flat shadows and distracting glow.

For an exterior like the driveway, replace the entire beat's `look` value with this object for a
moonlit version. It leaves the direction of travel and camera intact. The stock night preset can
make pale pavement look sunlit. If the cast is too dark, test a modest increase in ambient strength
before raising exposure across the entire scene.

```json
{
  "night": true,
  "exposure": -0.45,
  "sun": {"elev":24,"az":-32,"color":"#b2c9ff","energy":1.15,"angle":4},
  "ambient": {"color":"#7887c0","strength":0.32},
  "bloom": 0.18,
  "haze": {"color":"#101934","start":27,"scale":46,"max":0.72}
}
```

## Working example for a 24 fps clip

Use the pace below for sustained group travel. Keep the normal brisk gait for quick entrances.
At 24 fps, place alternating footfalls nine frames apart. That gives 0.375 seconds per step
and 0.75 seconds for one full stride. The stock walk gives four frames per step.
Shortening the path alone changes the number of steps more than their cadence.

This is a **motion test** using a 3.45 s beat, a 2.67 s continuous reveal and a low tracking cut.
Use the current story's text, cast, set and timing. Keep the reveal only if it explains the story.
The empty driveway isolates the motion in this test. Dress a populated location with passersby
or followers and leave the foreground lanes clear.

```json
{
  "caption_style": "phrase",
  "cast": {"leo":"red","mia":"mia","jax":"jax"},
  "beats": [{
    "text": "I looked up. Both of them were still walking.",
    "set": "driveway",
    "look": {
      "sun": {"elev":21,"az":-42,"color":"#ffddad","energy":3.2,"angle":2},
      "ambient": {"color":"#b6c4ed","strength":0.48},
      "bloom": 0.16,
      "exposure": -0.25,
      "sky": [[0,"#ffd59d"],[0.09,"#f1d0a4"],[0.32,"#82b1c4"],[0.8,"#36698b"]],
      "clouds": [[0.5,"#d7b699"],[0.75,"#ffe2c9"]]
    },
    "place": {"leo":[0,-7,0],"mia":[-5,-7.5,0],"jax":[5,-7,0]},
    "do": [
      {"who":"leo","do":"walk","to":[0,11],"at":0,"stop":false},
      {"who":"mia","do":"walk","to":[-5,10.5],"at":0.125,"stop":false},
      {"who":"jax","do":"walk","to":[5,11],"at":0.25,"stop":false},
      {"who":"leo","do":"look","turn":20,"at":0.76},
      {"who":"leo","do":"face","face":"worried","at":0.83},
      {"who":"leo","do":"face","face":"neutral","at":0},
      {"who":"leo","do":"look","nod":12,"at":0},
      {"who":"leo","do":"look","nod":-6,"at":0.16},
      {"who":"leo","do":"look","turn":0,"at":1.31}
    ],
    "shots": [
      {"at":0,"on":"leo","size":"close","move":"hold","follow":true},
      {"at":2.666,"on":"leo","size":"medium","height":"ground","az":26,"move":"push","amount":0.1,"follow":true}
    ],
    "life": [0,0]
  }]
}
```

For new plans, append the following block once to that clip's standard story.py. On revisions,
integrate it into the existing build function if customized. Set travel_beats to the zero-based
beat numbers with sustained walking. Use rise_beats = set() for a normal tracking sequence.
Only include a rise when the first shot has at least two seconds, one centered walking lead,
a clear camera path and the same hold/follow setup as above. The override affects all walk
actions built in the selected beat, including extras. Leave the shared engine untouched.

```python
# Append once to the generated story.py after plan_story.load(...).
_build_plan = build
travel_beats = {0}
rise_beats = {0}

def build(index=None):
    i = int(os.environ.get("SEG", "0")) if index is None else index
    if i not in travel_beats:
        return _build_plan(i)
    gaits = plan_story.W.P["gaits"]
    original = gaits["walk"]
    try:
        gaits["walk"] = dict(original, step=9 / FPS, lean=4.0, arm=23.0,
                             bob=0.045, roll=-3.0, head_bob=2.0)
        scene = _build_plan(i)
    finally:
        gaits["walk"] = original
    if i in rise_beats:
        # First shot is a centered, forward-facing walker with hold + follow.
        cam = scene.cuts[0][1]
        end = scene.cuts[1][0] if len(scene.cuts) > 1 else scene.duration
        cam.key(0, dist=5.2, az=8, el=9, roll=-5, sy=-0.12)
        cam.key(end * 0.34, dist=28, az=0, el=3, roll=0, sy=-0.06)
        cam.key(end * 0.53, dist=29, az=-2, el=4, roll=0, sy=-0.05)
        cam.key(end, dist=39, az=-7, el=32, roll=0, sy=0.04)
    return scene
```

After voice timing, recheck where the steps land and adjust the shot times and destination.
With the example timings, lead step events start at 0.25, 0.625 and 1.00 s. Inspect the first
close frame, the widest formation, the rise and the first low angle. If the outside shoulders
clip, increase the two middle distances together. If faces become too small, shorten the final
distance or put fewer people abreast. Adjust to the actual cast's hair, hats and formation.
