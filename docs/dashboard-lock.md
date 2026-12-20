# Bhopal Dashboard — LOCKED design (20 Dec 2026)

Somil ne ye design final kiya: `dashboard-reference.webp` (usi folder mein).
Uska rule: generated jaisa hi banna chahiye, 19-20 wala kaam nahi chahiye.
Acceptance test: final dashboard ko reference ke saath side-by-side rakhkar
compare karna hai; layout, rang, card ki jagah aur chart type match hone
chahiye. Numbers mock wale nahi — asli sourced data aayega.

## Layout (upar se neeche)
1. Header: logo + "Bhopal Water Analytics" + subtitle, right mein filters
   (Date Range, Lake, Zone, Year) + Last refreshed.
2. 4 KPI cards: Lake Level (m), Rainfall Annual (mm), Water Supply (MLD),
   Shortage Risk (Moderate, amber). Har card mein icon, bada number,
   chhota trend aur sparkline.
3. Beech ki row (3 panel):
   - Lake Levels Over Months — area/line chart, Upper vs Lower Lake.
   - Map of Bhopal Lakes — Upper/Lower Lake, Kolar, Kerwa markers.
   - Rainfall by Season — bar chart, saal vs long-term average + insight strip.
4. Neeche ki row (3 panel):
   - Water Supply by Source — donut chart (Upper Lake/Kolar/Kerwa/Groundwater/Other).
   - Zone-wise Water Supply & Coverage — table (Zone, Supply MLD, Coverage %, Per Capita LPCD, Trend).
   - Key Insights — 4 bullet insights.
5. Footer: sources (IMD Bhopal, MP WRD, BMC, PHED) + data-as-of date.

## Style
- Halka background (#f4f8f9 ke aas-paas), safed rounded cards, halki shadow.
- Teal primary (#0e5a6d / #12809c), amber sirf risk/warning ke liye.
- Saaf sans-serif font, bade KPI numbers, chhote grey labels.

## Sachai (Somil ko bataya gaya)
Power BI mein pixel-perfect copy nahi banti — map visual, icons, font spacing
mein halka farak aayega. Layout/rang/structure bilkul yahi rahega aur
side-by-side compare karke iterate hoga. Bilkul exact look chahiye to wahi
design custom HTML dashboard mein banega; Power BI version resume ke liye
skill proof hai. Dono ka data ek hi sourced dataset se aayega.
