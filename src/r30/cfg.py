# Trick #13: Advanced set 1, Q2 ((mx+c)(nx+3) = 12x^2+5x-3 for all x -> m+n = 7)
import os
D = os.path.dirname(os.path.abspath(__file__)) + "/img/"
PREMIUM = True; THEME = "navy"
QUESTION = "If (*mx* + *c*)(*nx* + 3) = 12*x*^2^ + 5*x* − 3 for all values of *x*, where *m*, *n* and *c* are constants, what is the value of *m* + *n*?"
CARD_FS = 40
CHOICES = [("A", "7"), ("B", "8"), ("C", "12"), ("D", "13")]
ANS = "A"; ANS_TEXT = "7"
CIRCLE = None
HOOK1 = [("MOST STUDENTS", "WHITE"), ("GET THIS WRONG", "YELLOW")]
HOOK2 = [("CAN YOU", "WHITE"), ("BEAT DESMOS?", "YELLOW")]
FAST_HOOK1 = HOOK1; FAST_HOOK2 = HOOK2
HOOK_STYLE = "countdown"; STAMP = None

def build(S, OFF, LEN):
    S1, S2, S3, S4, S5, S6 = S
    weird, rnd, boom = S3 + 5.5, S4 + 5.6, S4 + 7.9
    ans = S5 + 1.4
    row = (0, 0, 572, 210); allr = (0, 0, 572, 340)
    keys = [
        dict(t=S3 - 0.1, img=D + "w1.png", crop=row, label="REAL DESMOS"),
        dict(t=rnd, img=D + "w2.png", crop=row, label="x\u2081 = random(50)"),
        dict(t=boom, img=D + "w2.png", crop=(0, 100, 420, 210), label="m = 3, n = 4"),
        dict(t=S5, img=D + "w3.png", crop=allr, label="ANSWER"),
    ]
    pink = (255, 90, 120); green = (60, 230, 140)
    hl = [
        dict(t0=weird, t1=rnd, rect=(40, 162, 360, 200), col=pink),
        dict(t0=rnd + 0.2, t1=boom, rect=(40, 15, 260, 60), col=(232, 192, 96)),
        dict(t0=boom + 0.3, t1=S5, rect=(40, 162, 360, 200), col=green),
        dict(t0=S5 + 0.4, t1=S6 + 0.3, rect=(530, 300, 575, 335), col=green),
    ]
    gold = (255, 240, 200, 255); goldbar = (232, 192, 96, 255)
    notes = [
        dict(t0=weird, t1=S4, m="Only ONE x checked = weird numbers", y=16, bg=gold, bar=goldbar),
        dict(t0=S4 + 0.3, t1=rnd, m="\"for ALL x\" = test MANY x's", y=16, bg=gold, bar=goldbar),
        dict(t0=boom + 0.3, t1=S5, m="m = 3   and   n = 4", y=16, bg=(210, 250, 225, 255), bar=(60, 200, 120, 255)),
        dict(t0=S5, t1=S6 + 0.3, m="m + n = 3 + 4 = 7", y=16, bg=(210, 250, 225, 255), bar=(60, 200, 120, 255)),
    ]
    scenes = [dict(kind="shots", bottom=1705, t0=S3 - 0.1, t1=S6 + 0.3, keys=keys, hl=hl, notes=notes)]
    return dict(hook2=S2, card_in=-1.0, ans=ans, cta=S6, scenes=scenes,
                timer=(S3, boom + 0.3, 8),
                punches=[0.0, S3, weird, rnd, boom, ans],
                still_times=[0.5, S2 + 1.5, S3 + 1, weird + 0.6, S4 + 1, rnd + 0.8, boom + 0.8, ans + 0.5, S6 + 0.8, S6 + 4])
