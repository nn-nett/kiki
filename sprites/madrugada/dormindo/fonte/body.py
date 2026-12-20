from lib import *
def rec(parts, canvas=(32,32)):
    return {"name":"x","canvas":list(canvas),"frames":[{"duration":100,"parts":parts}]}
def rend(parts, canvas=(32,32)):
    im = frames_of(rec(parts, canvas))[0][1]
    return [list(r) for r in image_to_matrix(im, PAL)]
BODY = rend([{"id":"legs","part":"legs_base","at":[0,19]},{"id":"torso","part":"torso","at":[0,0]}])
HEAD = load("head")
A = load("dormir_A")
if __name__ == "__main__":
    show(BODY)
