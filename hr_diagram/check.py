#!/usr/bin/env python3
"""Self-check for the project "HR Diagram" (u03).

Run it in the project directory:

    python3 check.py

The script reads only the files your program produced. It never runs
your program, so generate the files first, then check them. Each
[fail] line names one requirement; fix it and run the script again.
"""
# Shared helpers for the project checkers.
#
# This file is not a checker on its own: `make.py` concatenates it with one
# module from `projects/` and writes a self-contained `check.py` for a student.
# Keep the helpers free of project knowledge; anything specific belongs in
# `projects/<name>.py`.

import csv
import os
import re
import sys


class Fail(Exception):
    pass


CHECKS = []
WARNINGS = []


def check(name):
    def register(function):
        CHECKS.append((name, function))
        return function
    return register


def warn(message):
    WARNINGS.append(message)


def read_text(path):
    if not os.path.exists(path):
        raise Fail("%s is missing" % path)
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def read_csv(path):
    if not os.path.exists(path):
        raise Fail("%s is missing" % path)
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.reader(handle))
    if not rows:
        raise Fail("%s is empty" % path)
    return rows


def require_files(*names):
    missing = [name for name in names if not os.path.exists(name)]
    if missing:
        raise Fail("missing: %s" % ", ".join(missing))


def require_notes(*headings):
    text = read_text("notes.md")
    missing = [heading for heading in headings if heading not in text]
    if missing:
        raise Fail("notes.md has no section: %s" % " | ".join(missing))


def read_pnm(path):
    text = read_text(path)
    lines = [line.split("#")[0] for line in text.splitlines()]
    tokens = " ".join(lines).split()
    if not tokens:
        raise Fail("%s is empty" % path)
    magic = tokens[0]
    if magic not in ("P1", "P2", "P3"):
        raise Fail("%s starts with %r; use the text formats P1, P2 or P3" % (path, magic))
    try:
        width = int(tokens[1])
        height = int(tokens[2])
    except (IndexError, ValueError):
        raise Fail("%s: the width and the height are missing from the header" % path)
    index = 3
    maxval = 1
    if magic in ("P2", "P3"):
        try:
            maxval = int(tokens[3])
        except (IndexError, ValueError):
            raise Fail("%s: the maximum value is missing from the header" % path)
        index = 4
    channels = 3 if magic == "P3" else 1
    needed = width * height * channels
    values = tokens[index:]
    if len(values) != needed:
        raise Fail("%s: the header says %dx%d, which needs %d values, but the file has %d"
                   % (path, width, height, needed, len(values)))
    try:
        numbers = [int(value) for value in values]
    except ValueError:
        raise Fail("%s contains a value that is not an integer" % path)
    for number in numbers:
        if number < 0 or number > maxval:
            raise Fail("%s has the value %d, outside 0..%d" % (path, number, maxval))
    return {"magic": magic, "width": width, "height": height,
            "maxval": maxval, "values": numbers, "path": path}


def numbers_in(text):
    return [float(value) for value in re.findall(r"-?\d+(?:\.\d+)?", text)]


def functions_in(path, minimum=3):
    text = read_text(path)
    count = 0
    for line in text.splitlines():
        if re.match(r"^\s*def\s+\w+\s*\(", line):
            count += 1
    if count < minimum:
        raise Fail("%s defines %d functions; the brief asks for at least %d"
                   % (path, count, minimum))


def scan_sources(forbidden):
    for name in sorted(os.listdir(".")):
        if not name.endswith(".py") or name == "check.py":
            continue
        with open(name, encoding="utf-8") as handle:
            for number, line in enumerate(handle, start=1):
                code = line.split("#")[0]
                for token in forbidden:
                    if token in code:
                        warn("%s:%d uses %s; the brief asks for a different tool."
                             % (name, number, token))


def main():
    print("")
    print("Checking the project in %s" % os.getcwd())
    print("")
    passed = 0
    failed = 0
    for name, function in CHECKS:
        try:
            function()
        except Fail as error:
            failed += 1
            print("[fail] %s" % name)
            print("       %s" % error)
        except Exception as error:
            failed += 1
            print("[fail] %s" % name)
            print("       the check itself stopped: %s: %s" % (type(error).__name__, error))
        else:
            passed += 1
            print("[ok]   %s" % name)
    print("")
    for message in WARNINGS:
        print("[warn] %s" % message)
    if WARNINGS:
        print("")
    print("%d passed, %d failed" % (passed, failed))
    if failed:
        print("NOT READY YET - fix the [fail] lines above and run the script again.")
        return 1
    print("PROJECT READY - every automatic check passed. Show the program and notes.md.")
    return 0


# ------------------------------------------------------------- project
def stars():
    table = read_csv("stars.csv")
    header = [cell.strip().lower() for cell in table[0]]
    expected = ["name", "temp_k", "luminosity_sun", "spectral_class"]
    if header != expected:
        raise Fail("stars.csv header is %s; expected %s"
                   % (",".join(header), ",".join(expected)))
    data = []
    for number, row in enumerate(table[1:], start=2):
        if len(row) != 4:
            raise Fail("line %d of stars.csv has %d cells, four expected"
                       % (number, len(row)))
        try:
            temperature = float(row[1])
            luminosity = float(row[2])
        except ValueError:
            raise Fail("line %d of stars.csv has a temperature or a luminosity that "
                       "is not a number" % number)
        if temperature <= 0 or luminosity <= 0:
            raise Fail("line %d of stars.csv has a value that is not positive; a "
                       "logarithm of zero or less is undefined" % number)
        data.append((row[0].strip(), temperature, luminosity, row[3].strip()))
    return data


def points():
    table = read_csv("plot.csv")
    header = [cell.strip().lower() for cell in table[0]]
    expected = ["name", "temp_k", "luminosity_sun", "x", "y"]
    if header != expected:
        raise Fail("plot.csv header is %s; expected %s"
                   % (",".join(header), ",".join(expected)))
    data = []
    for number, row in enumerate(table[1:], start=2):
        if len(row) != 5:
            raise Fail("line %d of plot.csv has %d cells, five expected"
                       % (number, len(row)))
        try:
            data.append({
                "line": number,
                "name": row[0].strip(),
                "temperature": float(row[1]),
                "luminosity": float(row[2]),
                "x": int(row[3]),
                "y": int(row[4]),
            })
        except ValueError:
            raise Fail("line %d of plot.csv has a value that is not a number" % number)
    return data


@check("the files named in the brief exist")
def files():
    require_files("catalogue_lab.py", "hr_diagram.py", "stars.csv", "plot.csv",
                  "classes.csv", "hr.pgm", "report.txt", "notes.md")


@check("hr_diagram.py defines at least three functions")
def functions():
    functions_in("hr_diagram.py", 3)


@check("the catalogue has at least forty stars with four columns")
def catalogue_size():
    data = stars()
    if len(data) < 40:
        raise Fail("stars.csv has %d stars; at least forty were asked for" % len(data))


@check("plot.csv has one point per star, inside the picture")
def plotted():
    data = points()
    if len(data) != len(stars()):
        raise Fail("plot.csv has %d rows but stars.csv has %d"
                   % (len(data), len(stars())))
    for point in data:
        if point["x"] < 0 or point["x"] > 499:
            raise Fail("line %d: x is %d, outside 0..499" % (point["line"], point["x"]))
        if point["y"] < 0 or point["y"] > 399:
            raise Fail("line %d: y is %d, outside 0..399" % (point["line"], point["y"]))


@check("the hottest star is on the left and the most luminous at the top")
def inverted_axes():
    data = points()
    hottest = max(data, key=lambda point: point["temperature"])
    brightest = max(data, key=lambda point: point["luminosity"])
    leftmost = min(point["x"] for point in data)
    topmost = min(point["y"] for point in data)
    if hottest["x"] != leftmost:
        raise Fail("the hottest star (%s) has x=%d, but the smallest x in the "
                   "picture is %d; the temperature axis must be inverted"
                   % (hottest["name"], hottest["x"], leftmost))
    if brightest["y"] != topmost:
        raise Fail("the most luminous star (%s) has y=%d, but the smallest y is %d"
                   % (brightest["name"], brightest["y"], topmost))


@check("classes.csv counts every star exactly once")
def classes():
    table = read_csv("classes.csv")
    header = [cell.strip().lower() for cell in table[0]]
    expected = ["class", "count", "mean_temp_k", "mean_luminosity"]
    if header != expected:
        raise Fail("classes.csv header is %s; expected %s"
                   % (",".join(header), ",".join(expected)))
    total = 0
    for number, row in enumerate(table[1:], start=2):
        if len(row) != 4:
            raise Fail("line %d of classes.csv has %d cells, four expected"
                       % (number, len(row)))
        try:
            total += int(row[1])
        except ValueError:
            raise Fail("line %d of classes.csv has a count that is not a whole "
                       "number" % number)
    if total != len(stars()):
        raise Fail("the counts add up to %d, but the catalogue has %d stars"
                   % (total, len(stars())))


@check("hr.pgm is a 500 by 400 PGM picture")
def image():
    picture = read_pnm("hr.pgm")
    if picture["magic"] != "P2":
        raise Fail("hr.pgm is %s; the plot uses the PGM format P2" % picture["magic"])
    if (picture["width"], picture["height"]) != (500, 400):
        raise Fail("the picture is %dx%d; the brief asks for 500x400"
                   % (picture["width"], picture["height"]))


@check("every star is drawn on the picture")
def drawn():
    picture = read_pnm("hr.pgm")
    width = picture["width"]
    height = picture["height"]
    for point in points():
        if point["x"] >= width or point["y"] >= height:
            raise Fail("line %d of plot.csv points outside the picture" % point["line"])
        value = picture["values"][point["y"] * width + point["x"]]
        if value == 255:
            raise Fail("line %d: the pixel at (%d, %d) is background"
                       % (point["line"], point["x"], point["y"]))


@check("notes.md has the research note on logarithms")
def notes():
    require_notes("## The New Thing – logarithms")


scan_sources(["dict("])


if __name__ == "__main__":
    sys.exit(main())
