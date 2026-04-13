"""
Converts SICK.txt (from the Zenodo download) into the split files
expected by snli_logic: s1.{train,test,dev}, s2.{train,test,dev}, labels.{train,test,dev}
Run from data/SICK/ directory.
"""

import os

splits = {"TRAIN": "train", "TEST": "test", "TRIAL": "dev"}
data = {s: {"s1": [], "s2": [], "labels": []} for s in splits}

with open("SICK.txt") as f:
    for i, line in enumerate(f):
        if i == 0:
            continue  # skip header
        parts = line.rstrip("\n").split("\t")
        split_key = parts[11].strip()
        if split_key not in splits:
            continue
        premise = parts[1].strip()
        hypothesis = parts[2].strip()
        label = parts[3].strip().lower()  # entailment / neutral / contradiction
        data[split_key]["s1"].append(premise)
        data[split_key]["s2"].append(hypothesis)
        data[split_key]["labels"].append(label)

for split_key, split_name in splits.items():
    count = len(data[split_key]["s1"])
    print(f"{split_name}: {count} examples")
    for subdir in ["uncorrected_SICK", "corrected_SICK"]:
        for fname, key in [("s1", "s1"), ("s2", "s2"), ("labels", "labels")]:
            path = os.path.join(subdir, f"{fname}.{split_name}")
            with open(path, "w") as f:
                f.write("\n".join(data[split_key][key]) + "\n")

print("Done.")
