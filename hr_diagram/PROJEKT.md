# Project – HR Diagram

**Individual Project Brief – Week 6 · u03**

Read the brief before our next meeting and bring your plan. We agree the deadline together.

## The Idea

You draw the Hertzsprung–Russell diagram from a catalogue of stars. Every star becomes a point on a plane: temperature on one axis, luminosity on the other, colour or shade from its spectral class. When you plot the numbers as they are, almost everything lands in one corner and the picture says nothing. Then you take logarithms of both axes, and the sky suddenly organises itself: a long diagonal band, a cloud of giants, a handful of white dwarfs.

That moment — when a bad plot becomes a good one because of a scale — is the project. The program does not change, only the arithmetic of one function.

## What It Will Look Like

![Hertzsprung-Russell diagram](example.png)

*The picture below is one possible result: the same stars plotted in logarithms. The diagonal band is the main sequence, the group above it are giants, and the few points below are white dwarfs.*

## Why This Project Is Yours

You proposed this diagram yourself, and you wrote that you are interested in stellar evolution, star classification, the evolution of galaxies and exoplanets. This is the plot that started stellar astrophysics: it is how astronomers separated dwarfs from giants before they knew what fusion was. You also make music and study linguistics, which is why the extra challenge asks you to treat spectral classes as an alphabet.

## What You Already Have

- Lists, tuples, indexing and slices.
- `for` and `while`, conditions, comparison and logical operators.
- `%s`, `%d` and `%.2f` formatting, `len()`.
- Functions with parameters and `return`.
- Files inside `with`, the `csv` module, and PGM images.

## The New Thing

Logarithms. Find out how to:

1. Which function returns the base-10 logarithm, and what it returns for `1`, `10` and `1000`.
2. What it returns for `0` and for a negative number, and why that matters for a catalogue.
3. How to map a range of logarithms onto pixels, and why the range must be computed from the data, not guessed.
4. Why the temperature axis is drawn with the hottest stars on the left.
5. What the slope of a line on a log-log plot means.
6. Why a star with luminosity `0.0001` is impossible to place on a linear axis next to one with `100000`.

**Write it down:** Create `notes.md` under `## The New Thing – logarithms`. Write the rule in three sentences, give the logarithms of three luminosities from your catalogue, and explain in one sentence why the linear plot failed.

## The Plan

### Milestone 1 – The catalogue

Create `stars.csv` by hand.

1. Four columns: `name,temp_k,luminosity_sun,spectral_class`.
2. At least forty stars, from a real list. Include the Sun, Sirius, Betelgeuse, Rigel, Proxima Centauri and a white dwarf.
3. Use the spectral class as one letter: `O`, `B`, `A`, `F`, `G`, `K`, `M`.
4. Keep a note in `notes.md` with the source of the data.

At the end of this step every row can be read as a physical object, not as four numbers.

### Milestone 2 – The honest bad plot

Create `hr_diagram.py`.

1. Read the file and print every row.
2. Convert temperature to `x` and luminosity to `y` with a linear scale, both axes covering the full range of the data.
3. Draw the points into a 500 by 400 grid, background white, points dark.
4. Write `linear.pgm` and open it.

At the end of this step the picture shows a heap of points in one corner. Write one sentence about what you see.

### Milestone 3 – The same plot in logarithms

1. Take the base-10 logarithm of the temperature and of the luminosity.
2. Compute the minimum and the maximum of both logarithms from the data, and map them onto the image.
3. Draw the temperature axis with the highest value on the left.
4. Write `hr.pgm` and compare it with `linear.pgm`.

At the end of this step the main sequence is a visible band and the giants are separated from the dwarfs.

### Milestone 4 – Classes as shades

1. Give every spectral class its own gray value, from dark `O` to light `M`, and draw the point with that value.
2. Print an ASCII legend of the seven classes below the picture.
3. Check that the hottest stars on the left are the dark points.
4. Write `plot.csv` with `name,temp_k,luminosity_sun,x,y`, one row per star.

At the end of this step the picture can be read without the file.

### Milestone 5 – Count and summarize

1. Write `classes.csv` with `class,count,mean_temp_k,mean_luminosity`, one row per class present in the catalogue.
2. Compute the means with loops, not with `sum()`.
3. Write `report.txt` with the number of stars, the number per class, the hottest star, the most luminous star and one sentence about where the Sun sits.
4. Check that the counts add up to the number of stars.

### Milestone 6 – Read your own picture

1. Find the white dwarf in `hr.pgm` and confirm that it is far below and left of the main sequence.
2. Compute the average luminosity of the `M` stars and compare it with the `B` stars.
3. Add the main sequence as a straight line in the log-log space, fitted by eye through the middle of the band, and draw it.
4. Save the final picture as `hr.pgm` and describe in `notes.md` what the line means.

## Example

```text
stars.csv
name,temp_k,luminosity_sun,spectral_class
Sun,5778,1.0,G
Sirius A,9940,25.4,A
Betelgeuse,3600,126000,M
Rigel,12100,120000,B
Proxima Centauri,3042,0.0017,M
...

plot.csv
name,temp_k,luminosity_sun,x,y
Sun,5778,1.0,268,214
Sirius A,9940,25.4,196,178
Betelgeuse,3600,126000,377,42
...

classes.csv
class,count,mean_temp_k,mean_luminosity
O,2,38000.0,450000.0
B,7,18000.0,21000.0
...

report.txt
stars: 42
classes: O 2 / B 7 / A 9 / F 6 / G 5 / K 7 / M 6
hottest: ...
most luminous: ...
```

The numbers above come from an example run. Your catalogue decides yours.

## Requirements

- One program, `hr_diagram.py`, started from the terminal with `python3 hr_diagram.py`.
- Both axes are logarithmic, and the temperature axis is inverted.
- The axis ranges are computed from the data, never typed in.
- The mapping from a star to a pixel lives in a function, and the same function is used for the points and for the line.
- `plot.csv` has the five columns from Milestone 4, and every `x` and `y` lies inside the image.
- `classes.csv` has one row per class present, and the counts add up to the number of stars.
- `hr.pgm` has a correct `P2` header, 500 by 400, and the background is white.

## Files

```text
hr_diagram/
├── catalogue_lab.py
├── hr_diagram.py
├── stars.csv
├── plot.csv
├── classes.csv
├── hr.pgm
├── linear.pgm
├── report.txt
└── notes.md
```

Commit the whole directory to your repository and push it.

Run `python3 check.py` in the project directory before you commit. It reads the files your program produced, not your code.

## How It Will Be Checked

- Every star has exactly one row in `plot.csv`.
- Every `x` is between `0` and `499`, every `y` between `0` and `399`.
- The hottest star has the smallest `x`, and the most luminous star has the smallest `y`.
- The counts in `classes.csv` add up to the number of rows in `stars.csv`.
- The pixel at every point in `hr.pgm` is not the background.
- The linear picture and the logarithmic picture differ, and you can say how.

**Hint:** Work with the logarithm of the data first and map that number to a pixel. If you map the raw value and take a logarithm later, the axes will disagree with the points and the line will not fit.

**Additional challenge:** Treat the spectral classes as a language: compute how often each class follows another in your catalogue sorted by temperature, write the transitions to `transitions.csv`, and draw the most common ones as a simple diagram in the terminal. Then say in `notes.md` whether the sequence `O B A F G K M` looks like a rule or like a convention.

## Suggested Learning Resources

- [The `math` module – logarithms and other functions](https://docs.python.org/3/library/math.html)
- [Defining functions – arguments and return values](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [The `csv` module – reading and writing tabular data](https://docs.python.org/3/library/csv.html)
- [Netpbm – description of the PGM format](https://netpbm.sourceforge.net/doc/pgm.html)
- [Hertzsprung–Russell diagram](https://en.wikipedia.org/wiki/Hertzsprung%E2%80%93Russell_diagram)

**Final goal:** By the end of this project, you should have a program that reads a star catalogue, plots it twice — once honestly badly and once logarithmically — colours the points by spectral class, summarizes the classes and explains why the second plot is the one astronomers use — using functions, loops, arithmetic, files and images from the first weeks.
