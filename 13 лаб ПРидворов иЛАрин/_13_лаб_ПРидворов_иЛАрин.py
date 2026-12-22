
import tkinter as tk

polygon = []
window = []
mode = "polygon"


def cross(a, b, p):
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def intersection(p, q, a, b):
    dx1 = q[0] - p[0]
    dy1 = q[1] - p[1]
    dx2 = b[0] - a[0]
    dy2 = b[1] - a[1]

    d = dx1 * dy2 - dy1 * dx2

    if d == 0:
        return q

    t = ((a[0] - p[0]) * dy2 - (a[1] - p[1]) * dx2) / d

    return (p[0] + t * dx1, p[1] + t * dy1)


def clip(subject, cutter):
    result = subject[:]

    area = 0
    for i in range(len(cutter)):
        a = cutter[i]
        b = cutter[(i + 1) % len(cutter)]
        area += a[0] * b[1] - b[0] * a[1]

    sign = 1 if area > 0 else -1

    for i in range(len(cutter)):
        a = cutter[i]
        b = cutter[(i + 1) % len(cutter)]

        old = result[:]
        result = []

        if not old:
            break

        p = old[-1]

        for q in old:
            pin = cross(a, b, p) * sign >= 0
            qin = cross(a, b, q) * sign >= 0

            if qin:
                if not pin:
                    result.append(intersection(p, q, a, b))
                result.append(q)
            elif pin:
                result.append(intersection(p, q, a, b))

            p = q

    return result


def draw(points, color, fill=""):
    if len(points) >= 3:
        coords = []
        for x, y in points:
            coords.extend([x, y])

        canvas.create_polygon(
            coords,
            outline=color,
            fill=fill,
            width=2
        )


def show():
    canvas.delete("all")
    draw(polygon, "blue")
    draw(window, "black")


def set_polygon():
    global mode
    mode = "polygon"


def set_window():
    global mode
    mode = "window"


def add_point(event):
    if mode == "polygon":
        polygon.append((event.x, event.y))
    else:
        window.append((event.x, event.y))

    show()


def cut():
    if len(polygon) < 3 or len(window) < 3:
        return

    result = clip(polygon, window)

    canvas.delete("all")

    draw(window, "black")
    draw(result, "red", "red")


root = tk.Tk()
root.title("Лабораторная работа 13")

bar = tk.Frame(root)
bar.pack()

tk.Button(
    bar,
    text="Многоугольник",
    command=set_polygon
).pack(side=tk.LEFT)

tk.Button(
    bar,
    text="Отсекающее окно",
    command=set_window
).pack(side=tk.LEFT)

tk.Button(
    bar,
    text="Отсечь и залить",
    command=cut
).pack(side=tk.LEFT)

canvas = tk.Canvas(
    root,
    width=800,
    height=550,
    bg="white"
)

canvas.pack()
canvas.bind("<Button-1>", add_point)

root.mainloop()
