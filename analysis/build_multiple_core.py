"""Generalize the audited four-triple enumerator without editing its source."""
from pathlib import Path
p=Path(__file__).parent
source=(p/'four_core_enum.cpp').read_text()
source=source.replace('exactly four triple crossings','a specified number of triple crossings')
source=source.replace('n>9','n>10')
source=source.replace('[maxnodes]','[maxnodes] [triplepoints]')
source=source.replace('out.open(argv[2]);','if(argc>4)target=atoi(argv[4]);\n  if(target<1 || target>n*(n-1)/6)return 1;\n  out.open(argv[2]);')
(p/'multiple_core_enum.cpp').write_text(source)
