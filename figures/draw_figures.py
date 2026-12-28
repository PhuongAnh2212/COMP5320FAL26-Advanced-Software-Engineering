"""Draws concept.pdf/png and system.pdf/png. Original schematic art, not survey data."""
import random, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyBboxPatch, Circle, FancyArrowPatch, Ellipse
from matplotlib.colors import to_rgb
plt.rcParams.update({"font.family": ["Liberation Sans"], "pdf.fonttype": 42})
INK, MUTE = "#17324D", "#526476"
CAFE, FOOD, FUN, SHOP, TEAL = "#B4552D", "#C8371F", "#6A4FB3", "#1F6FB2", "#0E7C86"
def soft(c, keep=.12):
    """Pull a colour towards a light neutral, keeping only a hint of its hue."""
    c=to_rgb(c); g=.3*c[0]+.59*c[1]+.11*c[2]; g=.30+.70*g
    return tuple(min(1,g+(v-(.3*c[0]+.59*c[1]+.11*c[2]))*keep) for v in c)
WATER={"#6DB7DA","#83C6E4","#4FC3C9","#74D5D8"}
def shade(c, f): return tuple(min(1, v*f) for v in to_rgb(c))

def canvas(w, h):
    fig = plt.figure(figsize=(w, h)); ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis("off"); return fig, ax
def save(fig, n):
    fig.savefig(n+".pdf"); fig.savefig(n+".png", dpi=300, facecolor="white"); plt.close(fig)
def rbox(ax, x, y, w, h, fc, ec="none", r=.07, z=50, lw=1):
    ax.add_patch(FancyBboxPatch((x+r, y+r), w-2*r, h-2*r, boxstyle=f"round,pad={r}", fc=fc, ec=ec, lw=lw, zorder=z))

# ---------- Figure 1: concept ----------
W, H = 6.69, 5.75
fig, ax = canvas(W, H)
S, OX, OY = .308, W/2, .98
def P(x, y, z=0): return (OX+(x-y)*.866*S, OY+(x+y)*.43*S+z*S)
ax.add_patch(plt.Rectangle((0,0),W,H,fc="#EFF0EE",zorder=0))
def flat(pts, c, z=1, **k):
    c = soft(c,.5) if c in WATER else soft(c)
    ax.add_patch(Polygon([P(*p) for p in pts], fc=c, ec=k.pop("ec", "none"), zorder=z, **k))
def rect(x0, y0, x1, y1, c, z=1): flat([(x0,y0),(x1,y0),(x1,y1),(x0,y1)], c, z)
# slab and ground
flat([(0,0,0),(12,0,0),(12,0,-.35),(0,0,-.35)], "#B9C6B4"); flat([(0,0,0),(0,12,0),(0,12,-.35),(0,0,-.35)], "#A3B39E")
rect(0,0,12,12,"#DCE9D3",2)
for a, b in ((3.6,4.3),(7.9,8.6)):
    rect(a,0,b,12,"#F7F7F4",3); rect(0,a,12,b,"#F7F7F4",3)
import math
def blob(cx, cy, rx, ry, c, z, wob=.06):
    flat([(cx+rx*math.cos(t)*(1+wob*math.sin(3*t)), cy+ry*math.sin(t)*(1+wob*math.cos(2*t))) for t in [i*math.pi/60 for i in range(120)]], c, z)
blob(6.1,6.1,1.72,1.72,"#C3DDB4",4); blob(6.1,6.1,1.5,1.5,"#6DB7DA",5); blob(6.2,6.2,1.1,1.05,"#83C6E4",6)
blob(1.8,10.3,1.7,1.6,"#F1DFB0",4); blob(1.8,10.4,1.3,1.2,"#4FC3C9",5); blob(1.9,10.5,.9,.8,"#74D5D8",6)
items = []
def box(x, y, w, d, h, c, win=None): items.append((x+w/2+y+d/2, "b", (x,y,w,d,h,c,win)))
def tree(x, y, s=1): items.append((x+y, "t", (x,y,s)))
wall = ["#F3EDE2", "#E9EEF2", "#F5E6D8"]
random.seed(4)
for bx in (0, 4.3, 8.6):                      # towers at the back
    for by in (0, 4.3, 8.6):
        if bx+by < 12: continue
        for i in (.35, 1.95):
            for j in (.35, 1.95):
                box(bx+i, by+j, 1.05, 1.05, random.choice([2.0,2.5,3.0,3.4]), random.choice(wall), "tower")
for i in (.3, 1.95):                          # west and east mid-rise
    box(4.6+i, 8.95, 1.1, 1.0, 1.7+i*.4, wall[1], "tower")
    box(8.95, 4.6+i, 1.0, 1.1, 1.7+i*.4, wall[2], "tower")
for i in (.35, 1.4, 2.45):                    # low-rise shops in front
    box(i, 2.5, .8, .75, .75, "#F2C9A1", "shop"); box(i, .5, .8, .75, .65, "#F6DDB5", "shop")
for i in (.4, 1.6, 2.6): box(4.7+i, 1.6, .75, .9, .85, "#E8C3B0", "shop")
for i in (.4, 1.6, 2.6): box(1.5, 4.7+i, .9, .75, .85, "#F2D3A6", "shop")
box(9.0, .6, 2.6, 2.5, 1.0, "#BFD6EA", "mall")
for x, y in [(4.75,4.75),(5.6,4.55),(6.6,4.55),(7.5,4.8),(4.55,5.7),(4.55,6.7),(4.8,7.5),(7.6,5.8),(7.6,6.9),(6.6,7.6),(5.7,7.65),
             (.3,8.9),(1.1,8.75),(2.2,8.75),(3.2,9.0),(3.35,10),(3.35,11.2),(1.2,1.85),(2.3,1.85),(3.3,1.7),(5.2,.7),(6.4,.7),(7.4,.7),(.6,5.2),(.6,6.4),(.6,7.4),(8.85,3.35),(10.2,3.4),(11.5,3.4),(4.6,3.2),(7.6,3.2),(3.2,4.8),(3.2,7.4)]:
    tree(x, y)
for n, (_, k, a) in enumerate(sorted(items, key=lambda t: -t[0])):
    z = 10+n*.1
    if k == "t":
        x, y, s = a; px, py = P(x, y)
        ax.add_patch(Ellipse((px, py), .11, .045, fc="#C9CEC6", zorder=z)); ax.plot([px,px],[py,py+.07], c="#8C8880", lw=1, zorder=z)
        ax.add_patch(Circle((px, py+.11), .058*s, fc="#8FA08A", zorder=z)); ax.add_patch(Circle((px-.015, py+.125), .032*s, fc="#A9B8A3", zorder=z)); continue
    x, y, w, d, h, c, win = a
    flat([(x,y,0),(x,y+d,0),(x,y+d,h),(x,y,h)], shade(c,.80), z); flat([(x,y,0),(x+w,y,0),(x+w,y,h),(x,y,h)], shade(c,.93), z)
    flat([(x,y,h),(x+w,y,h),(x+w,y+d,h),(x,y+d,h)], shade(c,1.06), z)
    if win == "tower":
        zz = .3
        while zz < h-.25:
            for u in (.16,.45,.74):
                flat([(x,y+u*d,zz),(x,y+(u+.13)*d,zz),(x,y+(u+.13)*d,zz+.17),(x,y+u*d,zz+.17)], "#7E9BB3", z+.01)
                flat([(x+u*w,y,zz),(x+(u+.13)*w,y,zz),(x+(u+.13)*w,y,zz+.17),(x+u*w,y,zz+.17)], "#9DB8CC", z+.01)
            zz += .36
    if win in ("shop","mall"):
        t = .3 if win=="shop" else .42
        flat([(x+.12*w,y,.06),(x+.88*w,y,.06),(x+.88*w,y,t),(x+.12*w,y,t)], "#5F86A3", z+.01)
        flat([(x,y+.12*d,.06),(x,y+.88*d,.06),(x,y+.88*d,t),(x,y+.12*d,t)], "#4F738E", z+.01)
        aw = "#C8553D" if win=="shop" else "#3F7FB5"
        flat([(x,y,t),(x+w,y,t),(x+w,y,t+.13),(x,y,t+.13)], aw, z+.02); flat([(x,y,t),(x,y+d,t),(x,y+d,t+.13),(x,y,t+.13)], shade(aw,.82), z+.02)
# delivery route on the roads
K="#0A0A0A"
rt = [P(*p) for p in [(8.25,5.2),(8.25,8.25),(5.2,8.25)]]
ax.plot(*zip(*rt), c="white", lw=6, zorder=40, solid_capstyle="round"); ax.plot(*zip(*rt), c=K, lw=2.4, ls=(0,(1.8,1.2)), zorder=41)
def tag(x, y, t, on, dy):
    w=.22+.108*len(t); ax.plot([x,x],[y,y+dy],c=K,lw=1.1,zorder=58)
    ax.add_patch(Circle((x,y),.045,fc=K,zorder=59))
    ax.add_patch(plt.Rectangle((x-w/2,y+dy),w,.27,fc=K if on else "white",ec=K,lw=.9,zorder=60))
    ax.text(x,y+dy+.128,t,ha="center",va="center",fontsize=12.4,weight="bold" if on else "normal",color="white" if on else K,zorder=61)
tag(*rt[0],"Online kitchen",True,.44)
tag(*rt[-1],"You",False,.44)
tag(*P(5.65,4.4),"Café",False,.36)
tag(*P(1.75,2.9,.75),"Food",False,.2)
tag(*P(1.95,5.1,.85),"Billiards",False,.2)
tag(*P(10.3,1.85,1),"Mall",False,.34)
tag(*P(1.8,10.4),"Lagoon",False,.42)
ax.text(.2,H-.2,"Tối nay ăn gì?",fontsize=17,va="top",color=K,weight="bold",zorder=70)
ax.text(.2,H-.53,"What should I eat tonight?",fontsize=13,va="top",color=K,zorder=70)
ax.text(W-.2,.2,"Home kitchen, delivers to you\n24 posts this week",fontsize=15,va="bottom",ha="right",color=K,linespacing=1.15,zorder=70)
save(fig,"concept")

# ---------- System diagram, drawn at final size ----------
W, H = 7.36, 1.3
fig, ax = canvas(W, H)
def arrow(a,b): ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=7,lw=.7,color=K,shrinkA=0,shrinkB=0))
def cell(x,y,w,h,t,sub=None,on=False):
    ax.add_patch(plt.Rectangle((x,y),w,h,fc=K if on else "white",ec=K,lw=.7,zorder=3)); c="white" if on else K
    ax.text(x+.08,y+h-(.14 if sub else h/2+.01),t,fontsize=8.5,weight="bold",va="center",color=c,zorder=4)
    if sub: ax.text(x+.08,y+.08,sub,fontsize=7.5,va="bottom",color=c,zorder=4,linespacing=1.2)
for i,t in enumerate(["Threads posts","Open maps","Seller updates"]):
    y=1.13-i*.325; ax.text(.0,y,t,fontsize=8.5,va="center",color=K); ax.plot([0,.93],[y-.15]*2,c="#9A9A9A",lw=.5)
cell(1.2,.36,.98,.88,"1 Crawler","Collect,\nremove spam"); cell(2.42,.36,1.2,.88,"2 Vietnamese AI","Seller, dish,\nprice, opinion",True)
cell(3.86,.36,1.12,.88,"3 Database","Merge, store,\nserve the API")
cell(5.24,.84,1.3,.4,"4 3D map"); cell(5.24,.36,1.3,.4,"5 Suggestions")
ax.text(W,.81,"Resident",fontsize=8.5,weight="bold",ha="right",va="center",color=K)
for a,b in (((.97,.8),(1.18,.8)),((2.2,.8),(2.4,.8)),((3.64,.8),(3.84,.8)),((5.0,.93),(5.22,1.04)),((5.0,.67),(5.22,.56)),((6.56,1.04),(6.8,.88)),((6.56,.56),(6.8,.74))): arrow(a,b)
ax.plot([7.1,7.1,4.42],[.7,.12,.12],c=K,lw=.7,ls=(0,(4,3))); arrow((4.42,.12),(4.42,.34))
ax.text(5.8,.12,"Saves, ratings, corrections",fontsize=7.5,ha="center",va="center",color=K,bbox=dict(fc="white",ec="none",pad=3))
save(fig,"system")
