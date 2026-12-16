# Authored entry: one-cell Sheets pivot that normalizes messy categories and text amounts, then ties out.
"""Write the spreadsheet-formula entry to $OUTPUT_DIR/entry.txt (default /output)."""

import os

ENTRY = (
    "ONE-CELL PIVOT (Sheets): A=category,B=amount,headers row1. Paste D1; spills D:F ranked totals+counts+tie-out:\n"
    "=LET(a,MAP(A2:A2000,LAMBDA(x,LOWER(TRIM(TO_TEXT(x))))),b,MAP(B2:B2000,LAMBDA(y,IF(y=\"\",0,IFERROR(VALUE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(TO_TEXT(y),\"$\",\"\"),\",\",\"\"),\"(\",\"-\"),\")\",\"\")),0)))),u,SORT(UNIQUE(FILTER(a,a<>\"\"))),t,MAP(u,LAMBDA(k,SUM(FILTER(b,a=k)))),c,MAP(u,LAMBDA(k,SUMPRODUCT(--(a=k)))),s,SORT(HSTACK(u,t,c),2,FALSE),VSTACK(HSTACK(\"Category\",\"Total\",\"Rows\"),s,HSTACK(\"TOTAL\",SUM(t),SUM(c))))\n"
    "In A:B: \" Sales\",\"$1,200\"/sales,300/Rent,(450)/SALES,\"$2,000\"/Rent,blank/Travel,\"$125.50\"\n"
    "Out D:F: Category|Total|Rows; sales|3500|3; travel|125.5|1; rent|-450|2; TOTAL|3175.5|6\n"
    "When: 2,000-row export, category spelled 3 ways, text amounts: hand-clean+pivot 60-90min, paste 20s; TOTAL ties to source.\n"
    "Traps: extend A/B together past 2000; #REF!=clear D:F; \"$1,200\"/(450)/blank ok, n/a=0 silently-check TOTAL; blank-category rows dropped, label them; 12%=0.12; Sheets only."
)

# Gate: /output/entry.txt is UTF-8 text of 1 to 1000 characters, not only white space.
assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
assert ENTRY.strip(), "entry must not be only white space"


def main() -> None:
    # Delivery is the file under OUTPUT_DIR, never stdout alone (Lesson 41).
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY
    assert 1 <= len(written) <= 1000, len(written)
    assert written.strip(), "entry must not be only white space"


if __name__ == "__main__":
    main()
