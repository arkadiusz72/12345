import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

st.set_page_config(page_title="Święty Mikołaj", page_icon="🎅")
st.title("🎅 Święty Mikołaj — Streamlit")

# Przełączniki: czapka oraz płatki śniegu
pokaz_czapke = st.checkbox("Pokaż czapkę Mikołaja", value=True)
pokaz_snieg = st.checkbox("Pokaż płatki śniegu", value=True)

np.random.seed(2026)

fig, ax = plt.subplots(figsize=(6, 7.5), dpi=120)
ax.set_xlim(0, 100)
ax.set_ylim(0, 125)
ax.set_aspect("equal")
ax.axis("off")


def c(x, y, r, fc, alpha=1.0, z=1):
    p = mpatches.Circle((x, y), r, facecolor=fc, edgecolor="none", alpha=alpha, zorder=z)
    ax.add_patch(p)


def e(x, y, w, h, fc, angle=0.0, alpha=1.0, z=1):
    p = mpatches.Ellipse((x, y), w, h, angle=angle, facecolor=fc, edgecolor="none", alpha=alpha, zorder=z)
    ax.add_patch(p)


def poly(pts, fc, alpha=1.0, z=1):
    p = mpatches.Polygon(pts, closed=True, facecolor=fc, edgecolor="none", alpha=alpha, zorder=z)
    ax.add_patch(p)


def r(x, y, w, h, fc, alpha=1.0, z=1):
    p = mpatches.Rectangle((x, y), w, h, facecolor=fc, edgecolor="none", alpha=alpha, zorder=z)
    ax.add_patch(p)


# 1. Niebo z pasów
for y0, y1, col in [
    (0, 30, "#244A73"),
    (30, 60, "#1A3859"),
    (60, 90, "#102540"),
    (90, 125, "#081426"),
]:
    r(0, y0, 100, y1 - y0 + 0.5, col, z=1)

# Księżyc i gwiazdy
c(82, 105, 8.5, "#FFE58F", alpha=0.2, z=2)
c(82, 105, 6.0, "#FFF5CC", z=3)
for _ in range(30):
    c(np.random.uniform(4, 96), np.random.uniform(62, 120), np.random.uniform(0.3, 0.7), "#FFF9DB", alpha=0.85, z=3)

# 2. Choinki
for cx, by, w, h, col in [
    (12, 22, 16, 30, "#124742"),
    (24, 24, 13, 24, "#0F3D3E"),
    (76, 24, 13, 24, "#0F3D3E"),
    (88, 22, 16, 30, "#124742"),
]:
    r(cx - w * 0.08, by - 2, w * 0.16, 5, "#3B2316", z=4)
    poly([(cx - w * 0.5, by + 2), (cx + w * 0.5, by + 2), (cx, by + h * 0.55)], col, z=5)
    poly([(cx - w * 0.4, by + h * 0.35), (cx + w * 0.4, by + h * 0.35), (cx, by + h * 0.8)], col, z=6)
    poly([(cx - w * 0.28, by + h * 0.62), (cx + w * 0.28, by + h * 0.62), (cx, by + h)], col, z=7)

# Tylne zaspy
e(25, 20, 70, 16, "#C7DCEB", z=8)
e(75, 20, 70, 16, "#C7DCEB", z=8)

# 3. Święty Mikołaj
CX = 50.0

# Buty i nogi
for s in (-1.0, 1.0):
    lx = CX + s * 8.0
    poly([(lx - 4.5, 36), (lx + 4.5, 36), (lx + 5.0, 21), (lx - 5.0, 21)], "#D62433", z=10)
    r(lx - 4.8, 15, 9.6, 6.5, "#1B222C", z=11)
    e(lx + s * 2.2, 15.8, 10.5, 5.0, "#1B222C", angle=-s * 4, z=12)

# Płaszcz
poly([(CX - 11.5, 63), (CX + 11.5, 63), (CX + 18.5, 34.5), (CX - 18.5, 34.5)], "#D62433", z=11)
e(CX - 9.5, 35.0, 20.0, 6.0, "#D62433", z=11)
e(CX + 9.5, 35.0, 20.0, 6.0, "#D62433", z=11)

# Białe obszycie pionowe i dolne
r(CX - 2.0, 35, 4.0, 27.5, "#F9FBFD", z=12)
for hx in np.linspace(CX - 18, CX + 18, 13):
    c(hx, 34.8, 2.4, "#F9FBFD", z=13)

# Pasek i klamra
r(CX - 15.5, 46.2, 31.0, 4.8, "#181E26", z=13)
r(CX - 4.5, 45.5, 9.0, 6.2, "#F5BE38", z=14)
r(CX - 2.8, 47.1, 5.6, 3.0, "#181E26", z=15)

# Ręce i dłonie
poly([(CX - 11.2, 61), (CX - 21.5, 52), (CX - 18.0, 48.5), (CX - 11.2, 54)], "#D62433", z=12)
for mx, my in [(-20.0, 50.2), (-21.2, 51.5), (-18.8, 49.0)]:
    c(CX + mx, my, 2.2, "#F9FBFD", z=13)
c(CX - 22.5, 53.2, 3.0, "#F9C8A6", z=14)

poly([(CX + 11.2, 61), (CX + 19.0, 44.5), (CX + 14.2, 44.0), (CX + 11.2, 54)], "#D62433", z=12)
for mx, my in [(16.5, 44.2), (14.8, 44.0), (18.2, 44.5)]:
    c(CX + mx, my, 2.2, "#F9FBFD", z=13)
c(CX + 16.8, 41.0, 3.0, "#F9C8A6", z=14)

# Głowa, twarz, rumieńce, oczy, nos
e(CX, 69.5, 14.5, 15.2, "#F9C8A6", z=15)
e(CX - 4.5, 68.2, 2.8, 1.7, "#F27979", alpha=0.55, z=16)
e(CX + 4.5, 68.2, 2.8, 1.7, "#F27979", alpha=0.55, z=16)
c(CX - 3.0, 70.7, 1.1, "#1A2230", z=17)
c(CX + 3.0, 70.7, 1.1, "#1A2230", z=17)
e(CX, 68.8, 3.6, 2.8, "#E2A782", z=18)

# Broda i wąsy
for bx, by, br in [
    (-7.2, 63.0, 3.0), (-5.8, 59.0, 3.2), (-4.0, 55.2, 3.0), (-1.8, 52.8, 2.9),
    (0.0, 51.8, 3.1), (1.8, 52.8, 2.9), (4.0, 55.2, 3.0), (5.8, 59.0, 3.2), (7.2, 63.0, 3.0),
    (-2.2, 57.8, 2.7), (2.2, 57.8, 2.7), (0.0, 56.0, 2.8),
]:
    c(CX + bx, by, br, "#F9FBFD", z=17)

e(CX - 3.2, 66.8, 7.0, 2.7, "#F9FBFD", angle=-14, z=19)
e(CX + 3.2, 66.8, 7.0, 2.7, "#F9FBFD", angle=14, z=19)

# Czapka i pompon (tylko gdy zaznaczono checkbox)
if pokaz_czapke:
    poly([(CX - 8.5, 75.5), (CX + 8.5, 75.5), (CX + 18.5, 84.5)], "#D62433", z=16)
    e(CX + 12.5, 80.5, 13.0, 6.0, "#D62433", angle=36, z=16)
    for hx in np.linspace(CX - 9, CX + 9, 10):
        c(hx, 75.6, 2.2, "#F9FBFD", z=18)
    c(CX + 19.6, 85.6, 3.6, "#F9FBFD", z=19)

# 4. Przednia zaspa
r(0, 0, 100, 11.5, "#F7FBFF", z=20)
e(25, 10.5, 75, 11.0, "#F7FBFF", z=20)
e(75, 10.5, 75, 11.0, "#F7FBFF", z=20)

# 5. Płatki śniegu (tylko gdy zaznaczono checkbox)
if pokaz_snieg:
    for i in range(70):
        fx = np.random.uniform(2, 98)
        fy = np.random.uniform(14, 122)
        fa = np.random.uniform(0.4, 0.9)
        if i % 2 == 0:
            c(fx, fy, np.random.uniform(0.35, 0.8), "#FFFFFF", alpha=fa, z=21)
        else:
            s = np.random.uniform(1.0, 1.8)
            poly(
                [
                    (fx, fy + s), (fx + s * 0.3, fy + s * 0.3), (fx + s, fy), (fx + s * 0.3, fy - s * 0.3),
                    (fx, fy - s), (fx - s * 0.3, fy - s * 0.3), (fx - s, fy), (fx - s * 0.3, fy + s * 0.3),
                ],
                "#FFFFFF",
                alpha=fa,
                z=21,
            )

plt.tight_layout(pad=0)
st.pyplot(fig)
plt.close(fig)
