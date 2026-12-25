#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Requires Python 3.
#
# It requires:
#
# - networkx package for graph handling
# - gedcompy package to parse gedcom file
#
# python -m pip install -r requirements.txt
#
# Be careful, this package may collide with python-gedcom.

import gedcom
import networkx as nx
import os

def gedcom2gephi(gedcomFilename='gedcom.ged', gephiFilename=None):
    getId = lambda n: n.id[1:-1]

    def getNames(individual):
        """Return (first name, family name), empty strings when unknown"""
        if 'NAME' not in individual:
            return '', ''
        first, last = individual.name
        return first or '', last or ''

    # utf-8-sig also accepts files starting with a byte order mark
    with open(gedcomFilename, 'r', encoding='utf-8-sig') as f:
        g = gedcom.parse_fp(f)
    dg = nx.DiGraph()
    for p in g.individuals:
        first, last = getNames(p)
        name = ' '.join(n for n in (first, last) if n)
        dg.add_node(getId(p), label=name, name=name, familyName=last)
    # Family records are used to link parents and children: this also works
    # when the sex of a parent is unknown, or when a child has several families
    for family in g.families:
        for parent in family.partners:
            for child in family.get_list('CHIL'):
                if parent.value in g.pointers and child.value in g.pointers:
                    dg.add_edge(getId(g[parent.value]),
                                getId(g[child.value]))
    if gephiFilename is None:
        gephiFilename = os.path.splitext(gedcomFilename)[0] + '.gexf'
    nx.write_gexf(dg, gephiFilename)

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(
        description = 'This script converts a gedcom file to a gexf file')
    pa = parser.add_argument
    pa('-g','--gedcom', type = str, default = 'my_gedcom_file.ged',
       help = 'Gedcom filename')
    pa('-o','--outputGexf', type = str, default = None,
       help='Optional output name. If not provided, a filename will be generated from the gedcom filename')
    args = parser.parse_args()
    gedcom2gephi(gedcomFilename=args.gedcom, gephiFilename=args.outputGexf)
