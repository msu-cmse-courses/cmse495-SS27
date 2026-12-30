#!/usr/bin/env python3
"""
Generate _data/case_studies.yml from files in Case_Studies/
Groups case study files by their day number prefix (e.g., 06_*.md → day 06)
"""

import os
from pathlib import Path
from collections import defaultdict
import yaml

# Paths
case_studies_dir = Path(__file__).parent.parent / "Case_Studies"
output_file = Path(__file__).parent.parent / "_data" / "case_studies.yml"

# Scan for markdown files and group by day prefix
case_studies_by_day = defaultdict(list)

for md_file in sorted(case_studies_dir.glob("*.md")):
    filename = md_file.name
    if filename == "index.md":
        continue
    # Extract day number (e.g., "06" from "06_data_not_available.md")
    day = filename.split("_")[0]
    case_studies_by_day[day].append(filename)

# Sort days numerically and files alphabetically
sorted_days = sorted(case_studies_by_day.keys(), key=lambda x: int(x))

# Build data structure
data = {
    "case_studies": {day: case_studies_by_day[day] for day in sorted_days}
}

# Write to YAML
with open(output_file, "w") as f:
    yaml.dump(data, f, default_flow_style=False, sort_keys=False)

print(f"Generated {output_file}")
print(f"Found case studies for days: {', '.join(sorted_days)}")
