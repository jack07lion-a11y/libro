"""python3 track.py video.mp4|photo.jpg out.json <models dir>: face (52 shapes, head turn), both hands, body from ordinary footage.
needs: pip install mediapipe; models face_landmarker.task, hand_landmarker.task, pose_landmarker_full.task"""
import sys, json, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks import python as P
from mediapipe.tasks.python import vision as V
src, out, md = sys.argv[1:4]; b = lambda n: P.BaseOptions(model_asset_path=f'{md}/{n}.task'); M = V.RunningMode; still = src.lower().endswith(('jpg', 'jpeg', 'png')); mode = M.IMAGE if still else M.VIDEO
face = V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=b('face_landmarker'), running_mode=mode, output_face_blendshapes=True, output_facial_transformation_matrixes=True))
hand = V.HandLandmarker.create_from_options(V.HandLandmarkerOptions(base_options=b('hand_landmarker'), running_mode=mode, num_hands=2)); pose = V.PoseLandmarker.create_from_options(V.PoseLandmarkerOptions(base_options=b('pose_landmarker_full'), running_mode=mode))
def frames():
    if still: yield cv2.imread(src), 0; return
    c = cv2.VideoCapture(src); fps = c.get(cv2.CAP_PROP_FPS) or 30; i = 0
    while True:
        ok, f = c.read()
        if not ok: return
        yield f, int(i * 1000 / fps); i += 1
xyz = lambda L: [[p.x, p.y, p.z] for p in L]; R = []; fps = 30 if still else cv2.VideoCapture(src).get(cv2.CAP_PROP_FPS)
for f, ms in frames():
    im = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)); go = (lambda d: d.detect(im)) if still else (lambda d: d.detect_for_video(im, ms)); a, h, p = go(face), go(hand), go(pose); r = {'t': ms / 1000}
    if a.face_blendshapes: r['shapes'] = {c.category_name: round(c.score, 4) for c in a.face_blendshapes[0] if c.category_name != '_neutral'}; r['head'] = np.array(a.facial_transformation_matrixes[0])[:3, :3].round(5).tolist()
    if p.pose_world_landmarks: r['body'] = np.round(xyz(p.pose_world_landmarks[0]), 4).tolist(); r['vis'] = [round(q.visibility, 2) for q in p.pose_world_landmarks[0]]
    r['hands'] = [np.round(xyz(w), 4).tolist() for w in h.hand_world_landmarks]
    if h.hand_landmarks and p.pose_landmarks:                              # which side: the wrist nearer to the body's left (15) or right (16) wrist
        W = p.pose_landmarks[0]; r['side'] = ['.L' if np.hypot(q[0].x - W[15].x, q[0].y - W[15].y) < np.hypot(q[0].x - W[16].x, q[0].y - W[16].y) else '.R' for q in h.hand_landmarks]
    else: r['hands'] = []
    R.append(r)
json.dump({'fps': fps, 'frames': R}, open(out, 'w')); print(len(R), 'frames; face in', sum('shapes' in r for r in R), 'body in', sum('body' in r for r in R), 'hands in', sum(bool(r['hands']) for r in R))
