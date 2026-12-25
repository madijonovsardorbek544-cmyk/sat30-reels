# Trick #12: SAT Practice Test 10, Module 2, Q24 (one solution -> c = -25)
import os
D = os.path.dirname(os.path.abspath(__file__)) + "/img/"
QUESTION = ""
QIMG = D + "q.png"; QIMG_H = 200
CARD_FS = 40
CHOICES = [("A", "3"), ("B", "0"), ("C", "−25"), ("D", "−53")]
ANS = "C"; ANS_TEXT = "c = −25"
CIRCLE = None
HOOK1 = [("MOST STUDENTS", "WHITE"), ("GET THIS WRONG", "PINK")]
HOOK2 = [("CAN YOU", "CYAN"), ("BEAT DESMOS?", "YELLOW")]
FAST_HOOK1 = HOOK1; FAST_HOOK2 = HOOK2
THEME = "violet"; HOOK_STYLE = "countdown"; STAMP = None

# image coords (800x754 crops; x-axis at y=363)
X_AXIS = 363

def build(S, OFF, LEN):
    S1, S2, S3, S4, S5, S6 = S
    a0, a53, a25 = S4 + 4.41, S4 + 6.73, S4 + 9.64
    ans = S5 + 1.3
    full = (0, 0, 800, 754)
    keys = [
        dict(t=S3 - 0.1, img=D + "eq0.png", crop=(0, 40, 800, 560), label="REAL DESMOS"),
        dict(t=S3 + 1.6, img=D + "eq0.png", crop=(0, 100, 360, 200), label="c IS A SLIDER"),
        dict(t=S4, img=D + "g0.png", crop=(0, 30, 800, 520), label="c = 0"),
        dict(t=a53, img=D + "g53.png", crop=(0, 300, 800, 700), label="c = −53"),
        dict(t=a25, img=D + "g25.png", crop=(60, 250, 760, 620), label="c = −25"),
        dict(t=S5, img=D + "eq25.png", crop=(0, 100, 360, 200), label="ANSWER"),
    ]
    hl = [
        dict(t0=a0 + 0.2, t1=a53, rect=(205, X_AXIS - 25, 255, X_AXIS + 25), col=(255, 70, 165)),
        dict(t0=a0 + 0.5, t1=a53, rect=(715, X_AXIS - 25, 765, X_AXIS + 25), col=(255, 70, 165)),
        dict(t0=a25 + 0.2, t1=S5, rect=(455, X_AXIS - 30, 520, X_AXIS + 30), col=(60, 230, 140)),
        dict(t0=S5 + 0.3, t1=S6, rect=(40, 125, 150, 175), col=(60, 230, 140)),
    ]
    notes = [
        dict(t0=S4 + 0.3, t1=a0, m="1 solution = touches the x-axis ONCE", y=16),
        dict(t0=a0, t1=a53, m="c = 0: crosses TWICE", y=16),
        dict(t0=a53, t1=a25, m="c = −53: misses it", y=16),
        dict(t0=a25, t1=S5, m="c = −25: touches ONCE!", y=16, bg=(210, 250, 225, 255), bar=(60, 200, 120, 255)),
    ]
    scenes = [dict(kind="shots", bottom=1705, t0=S3 - 0.1, t1=S6 + 0.2, keys=keys, hl=hl, notes=notes)]
    return dict(hook2=S2, card_in=-1.0, ans=ans, cta=S6, scenes=scenes,
                timer=(S3, a25 + 0.4, 10),
                punches=[0.0, S3, a0, a53, a25, ans],
                still_times=[0.5, S2 + 1, S3 + 0.5, S3 + 2.2, S4 + 1, a0 + 0.8, a53 + 0.8, a25 + 0.8, ans + 0.3, S6 + 1.5])
