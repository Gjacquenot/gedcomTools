# gedcomTools

`gedcomTools` contains a set of scripts to manipulate `gedcom`
files.

The scripts require Python 3. Input files must be UTF-8 encoded.

Dependencies, defined in file `requirements.txt` can be installed with `pip` with the following command:

```
python -m pip install -r requirements.txt
```


## gedcom2gexf

`gedcom2gexf` allows to import genealogical data stored
in [Gephi](https://gephi.org),
an open-source network analysis and visualization software.

The `gedcom2gexf` script converts
a [`gedcom`](https://en.wikipedia.org/wiki/GEDCOM) file to
a [`gexf`](https://gephi.org/gexf/format) file.

A `gedcom` file contains genealogical data, that can be created
with many softwares, like [Gramps](https://gramps-project.org).

A `gexf` file contains graph data, that can be imported in `Gephi`.

```
python gedcom2gexf.py -g family.ged -o family.gexf
```

## gedcomAddLatLon

`gedcomAddLatLon` reads a gedcom file and adds latitude
and longitude to all places without these informations.
The result is written in a new gedcom file.
This script uses [`geopy`](https://github.com/geopy/geopy)
to find the latitude and longitude
of locations.

```
python gedcomAddLatLon.py -g family.ged
```

Coordinates come from [Nominatim](https://nominatim.org), so place names
of your file are sent to the OpenStreetMap servers, at most one per second.
Results are cached in `citiesLatLon.txt`, in the current directory.

## gedcomUpperCaseName and gedcomUpperCaseFirstLetterName

These scripts write a new file where family names are either fully upper cased
(`DOE`), or capitalized (`Doe`). They do not require any dependency.

```
python gedcomUpperCaseName.py -g family.ged
python gedcomUpperCaseFirstLetterName.py -g family.ged
```
