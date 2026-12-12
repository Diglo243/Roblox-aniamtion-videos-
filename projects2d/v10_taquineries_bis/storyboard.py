"""Automatic draft (studio2d.planning.autoplan) — refine by hand, then render."""


def build(S):
    her = S.char("elle", "f")
    him = S.char("lui", "m")
    psy = S.figure("psy", "m", height=400, accessory=["glasses"])
    S.title("PSYCHOLOGIE", 'AS-TU DÉJÀ REMARQUÉ QUE LES', 'COUPLES ?')
    S.emphasize('couples', 'raconte', 'disputer', 'psychologie', 'relation', 'psychologues', 'sourire', 'blesser', 'couple', 'quelqu’un', 'cerveau', 'joie', 'études', 'heureux', 'attention', 'blessée', 'Envoie')

    # 1 — « As-tu déjà remarqué que les couples qui se taquinent le plus »
    sh = S.shot(None, 'living', mood='warm', cam='wide', trans='fade')
    sh.cam(push=0.04)
    a = sh.put(her, x=-185, d=1, pose='sit_relaxed', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='sit_lean', emo="neutral")
    a.pose('hold_chest', at='couples', dur=0.35)
    a.emo('love', at='couples')
    sh.fx("hearts", on=a, at='couples', dy=-80)

    # 2 — « sont souvent ceux qui restent ensemble le plus longtemps ? »
    sh = S.shot(3.045, 'living', mood='neutral', cam='medium_close', trans='fade')
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='relaxed', emo="neutral")
    a.emote("?", at=0.3, dur=0.9)

    # 3 — « Elle le traite de vieux parce qu’il s’endort à 21 heures. »
    sh = S.shot(5.925, 'living', mood='neutral', cam='wide', trans='fade')
    sh.cam(push=0.08)
    a = sh.put(her, x=-185, d=1, pose='sit_point', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='sit_relaxed', emo="neutral")

    # 4 — « Lui raconte à tout le monde qu’elle ne sait absolument pas se garer. »
    sh = S.shot(8.965, 'stage', mood='neutral', cam='medium', trans='cut')
    sh.cam(push=0.04)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='relaxed', emo="neutral")
    a.pose('point', at='raconte', dur=0.35)
    a.emo('happy', at='raconte')
    a.loop("gesture", at='raconte').talk(at='raconte')

    # 5 — « Et ils peuvent même se disputer pour la dernière frite comme s’il s’agissait »
    sh = S.shot(12.325, 'stage', mood='red', cam='close', trans='fade')
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose='relaxed', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='hands_hips', emo="neutral")
    a.pose('fists', at='disputer', dur=0.35)
    a.emo('angry', at='disputer')
    a.emote('anger', at='disputer', dur=1.0)

    # 6 — « d’un procès au tribunal. »
    sh = S.shot(15.685, 'stage', mood='neutral', cam='medium_close', trans='fade')
    sh.cam(push=0.08)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='arms_crossed', emo="neutral")

    # 7 — « De l’extérieur, on pourrait croire qu’ils passent leur temps à se chamailler. »
    sh = S.shot(17.285, 'living', mood='neutral', cam='medium', trans='fade')
    sh.cam(push=0.04)
    a = sh.put(her, x=-185, d=1, pose='sit_relaxed', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='sit_lean', emo="neutral")

    # 8 — « Pourtant, selon la psychologie, »
    sh = S.shot(20.709, 'void', mood='blue', cam='medium_close', trans='cut')
    sh.cam(push=0.06)
    a = sh.put(psy, x=-170, d=1, pose="point", emo="focused")
    b = sh.put(her, x=170, d=-1, pose="stand", emo="thinking")
    sh.ui("label", 'PSYCHOLOGIE', at='psychologie', y=520)

    # 9 — « ce comportement peut être l’un des signes d’une relation amoureuse épanouie. »
    sh = S.shot(22.549, 'void', mood='blue', cam='wide', trans='fade')
    sh.cam(push=0.08)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='arms_crossed', emo="neutral")
    sh.fx("thread", a=a, b=b, at='relation', tension=0.0)

    # 10 — « Les psychologues appellent cela les taquineries prosociales. »
    sh = S.shot(26.309, 'void', mood='blue', cam='medium', trans='fade')
    sh.cam(push=0.04)
    a = sh.put(psy, x=-170, d=1, pose="point", emo="focused")
    b = sh.put(her, x=170, d=-1, pose="stand", emo="thinking")
    sh.ui("label", 'PSYCHOLOGUES', at='psychologues', y=520)

    # 11 — « C’est une petite provocation enveloppée dans un sourire, »
    sh = S.shot(29.509, 'void', mood='warm', cam='close', trans='fade')
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose='relaxed', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='hands_hips', emo="neutral")
    a.pose('cheer', at='sourire', dur=0.35)
    a.emo('joy', at='sourire')
    sh.fx("hearts", on=a, at='sourire', dy=-80)

    # 12 — « sans aucune intention de blesser l’autre. »
    sh = S.shot(32.389, 'void', mood='blue', cam='medium_close', trans='cut')
    sh.cam(push=0.08)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='arms_crossed', emo="neutral")
    a.pose('cry', at='blesser', dur=0.35)
    a.emo('cry', at='blesser')
    sh.fx("cloud", on=a, at='blesser', rain=1.0, w=380, dy=-300)

    # 13 — « Si tu reconnais ton couple dans cette description, écris »
    sh = S.shot(34.389, 'void', mood='warm', cam='medium', trans='fade')
    sh.cam(push=0.04)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='relaxed', emo="neutral")
    a.pose('hold_chest', at='couple', dur=0.35)
    a.emo('love', at='couple')
    sh.fx("hearts", on=a, at='couple', dy=-80)

    # 14 — « « nous» en commentaire. Car la raison pour laquelle cela fonctionne »
    sh = S.shot(37.269, 'void', mood='blue', cam='medium_close', trans='fade')
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose='relaxed', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='hands_hips', emo="neutral")

    # 15 — « est plutôt belle. On ne plaisante de cette manière qu’avec quelqu’un »
    sh = S.shot(40.469, 'void', mood='warm', cam='wide', trans='fade')
    sh.cam(push=0.08)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='arms_crossed', emo="neutral")
    sh.ui("share", "ENVOYER À", ["Léa", "Thomas", "Maman"], pick=1, pick_at=1.0, at='quelqu’un', y=180)

    # 16 — « auprès de qui l’on se sent totalement en sécurité. »
    sh = S.shot(43.557, 'void', mood='blue', cam='medium', trans='cut')
    sh.cam(push=0.04)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='relaxed', emo="neutral")

    # 17 — « Il sait qu’elle ne prendra pas sa remarque de travers. »
    sh = S.shot(46.117, 'void', mood='blue', cam='close', trans='fade')
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose='relaxed', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='hands_hips', emo="neutral")

    # 18 — « Elle sait qu’il ne va pas remettre leur relation en question pour une simple »
    sh = S.shot(48.757, 'void', mood='blue', cam='medium_close', trans='fade')
    sh.cam(push=0.08)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='arms_crossed', emo="neutral")
    sh.fx("thread", a=a, b=b, at='relation', tension=0.0)

    # 19 — « blague. Et chaque fois qu’ils rient »
    sh = S.shot(51.797, 'void', mood='blue', cam='medium', trans='fade')
    sh.cam(push=0.04)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='relaxed', emo="neutral")

    # 20 — « ensemble, leur cerveau associe »
    sh = S.shot(53.717, 'void', mood='blue', cam='medium_close', trans='cut')
    sh.cam(push=0.06)
    a = sh.put(psy, x=-170, d=1, pose="point", emo="focused")
    b = sh.put(her, x=170, d=-1, pose="stand", emo="thinking")
    sh.ui("label", 'CERVEAU', at='cerveau', y=520)

    # 21 — « progressivement la présence de l’autre à la joie. »
    sh = S.shot(55.397, 'void', mood='warm', cam='wide', trans='fade')
    sh.cam(push=0.08)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='arms_crossed', emo="neutral")
    a.pose('cheer', at='joie', dur=0.35)
    a.emo('joy', at='joie')
    sh.fx("hearts", on=a, at='joie', dy=-80)

    # 22 — « Certaines études montrent d’ailleurs que les couples qui rient ensemble »
    sh = S.shot(57.797, 'void', mood='blue', cam='medium', trans='fade')
    sh.cam(push=0.04)
    a = sh.put(psy, x=-170, d=1, pose="point", emo="focused")
    b = sh.put(her, x=170, d=-1, pose="stand", emo="thinking")
    sh.ui("label", 'ÉTUDES', at='études', y=520)

    # 23 — « ressentent davantage de proximité et sont souvent plus heureux sur »
    sh = S.shot(60.837, 'void', mood='warm', cam='close', trans='fade')
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose='relaxed', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='hands_hips', emo="neutral")
    a.pose('cheer', at='heureux', dur=0.35)
    a.emo('joy', at='heureux')
    sh.fx("hearts", on=a, at='heureux', dy=-80)

    # 24 — « la durée. Mais attention, »
    sh = S.shot(63.877, 'void', mood='warm', cam='medium_close', trans='cut')
    sh.cam(push=0.08)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='arms_crossed', emo="neutral")
    a.emo('content', at='attention')
    b.pose('offer', at='attention', dur=0.35)
    sh.fx("hearts", on=a, at='attention', dy=-80)

    # 25 — « il y a une limite : les taquineries sont une preuve de complicité »
    sh = S.shot(65.493, 'void', mood='blue', cam='medium', trans='fade')
    sh.cam(push=0.04)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='relaxed', emo="neutral")

    # 26 — « uniquement lorsque les deux personnes en rient. »
    sh = S.shot(68.933, 'void', mood='blue', cam='medium_close', trans='fade')
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose='relaxed', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='hands_hips', emo="neutral")

    # 27 — « Si l’une est constamment blessée, ce n’est plus de l’humour. »
    sh = S.shot(71.173, 'void', mood='blue', cam='wide', trans='fade')
    sh.cam(push=0.08)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='arms_crossed', emo="neutral")
    a.pose('cry', at='blessée', dur=0.35)
    a.emo('cry', at='blessée')
    sh.fx("cloud", on=a, at='blessée', rain=1.0, w=380, dy=-300)

    # 28 — « Alors, si ton partenaire se moque gentiment de toi tous les jours, »
    sh = S.shot(74.133, 'void', mood='blue', cam='medium', trans='cut')
    sh.cam(push=0.04)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='relaxed', emo="neutral")

    # 29 — « mais te garde toujours la dernière frite, »
    sh = S.shot(77.173, 'void', mood='blue', cam='close', trans='fade')
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose='relaxed', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='hands_hips', emo="neutral")

    # 30 — « prends soin de cette personne ! Envoie cette vidéo à celui ou »
    sh = S.shot(79.253, 'void', mood='warm', cam='medium_close', trans='fade')
    sh.cam(push=0.08)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='arms_crossed', emo="neutral")
    sh.ui("share", "ENVOYER À", ["Léa", "Thomas", "Maman"], pick=1, pick_at=1.0, at='Envoie', y=180)

    # 31 — « celle qui te taquine le plus. »
    sh = S.shot(82.373, 'void', mood='blue', cam='medium', trans='fade')
    sh.cam(push=0.04)
    a = sh.put(her, x=-185, d=1, pose='stand', emo="neutral")
    b = sh.put(him, x=175, d=-1, pose='relaxed', emo="neutral")
