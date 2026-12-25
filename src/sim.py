"""bakes the looping cloak simulation into cache/cloak_loop.npy"""
import anim, preview as pv, coat, dress, time
pv.reset(); H = coat.Horse('lo', 2000); H.update(anim.state(0), 0); t = time.time(); anim.cloaks(dress.Rider(H), H); print('baked', time.time() - t)
