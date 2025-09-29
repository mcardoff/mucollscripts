#!/usr/bin/env python3
import sys
import pyLCIO

def dump_slcio(filename):
    reader = pyLCIO.IOIMPL.LCFactory.getInstance().createLCReader()
    reader.open(filename)

    for event in reader:
        print("="*80)
        print(f"Event #{event.getEventNumber()}  Run #{event.getRunNumber()}")
        print(f"Detector: {event.getDetectorName()}")
        names = list(event.getCollectionNames())
        print(f"Collections: {len(names)}")

        for name in event.getCollectionNames():
            try:
                col = event.getCollection(name)
                col_type = col.getTypeName()
                print(f"\n  Collection '{name}' (type {col_type}), {col.getNumberOfElements()} elements:")
            except Exception as e:
                print(f"  Could not read collection {name}: {e}")

    reader.close()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} input.slcio")
        sys.exit(1)

    dump_slcio(sys.argv[1])
