import exportk as X, kag20 as K
K.show(); sh=X.__dict__; S=", sheath = {"+",".join("{%d,%.3f}"%(f,d) for f,d in K.SHIFT["KagShow"])+"}"
C=lambda n,extra="": X.clip(n,K.OPT.get(n,""),extra)
keep=[X.old("BlenderKagari2",n) for n in("KagFlash","KagFlashA","KagRush")]
src="-- Blender R6 rig: vault Assets/Animation/k22/kag20.py, clips/*.blend -> export_kag.py. Shared.RigAnimator plays them. She stands, walks and runs like the Sorcerer Killer (user, 2026-12-24 16:47): every clip begins and ends in his stance."
X.write("BlenderKagari2",["-- Kagari's body clips, second set (the guard, the counter; KagFlash and KagRush are the old ones).",src],keep[:2]+[C("KagGuard"),C("KagCounter")]+keep[2:])
X.write("BlenderKagari3",["-- Kagari's body clips, third set (vanish, stabs, plunge, strikes; KagCarry and KagShow = the entrance: the head in her hand, the toss, the draw, the cut, the point).",src],[C(n) for n in("KagGo","KagStabR","KagStabL","KagStabU","KagPierce","KagPlunge","KagN1","KagN2","KagN3","KagN4")]+[X.clip("KagCarry",K.OPT["KagCarry"],"",blade=True),C("KagShow",S)])
X.write("BlenderKagari4",["-- Kagari's body clips, fourth set (flash dash, the end of the storm).",src],[C(n) for n in("KagDashF","KagDashB","KagDashL","KagDashR","KagSheathe")])
