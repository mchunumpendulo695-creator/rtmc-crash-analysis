# Festive-season road deaths by province

Which provinces had the most road deaths relative to registered vehicles?

## Source

Road Traffic Management Corporation, *State of Road Safety Report, 2023-2024 Festive*.
Fatalities: Table 2, page 21. Registered vehicles (December 2023): Table 4, page 31.

## Result (1 December 2023 to 11 January 2024)

Eastern Cape had the highest rate (25.3 deaths per 100,000 registered vehicles).
Gauteng had the most deaths (316) but the lowest rate (6.3).

## Run it

Save the report as `data/report.pdf`, then:

    pip install -r requirements.txt
    python extract.py
    python analyse.py

## Checks and limits

- Province figures must add up to the national total. This would not catch two provinces swapped.
- The scripts use page positions from this one report and will probably not work on another.
- Covers one festive period only. Vehicle totals include towed vehicles.
- Vehicles are not necessarily driven where they are registered. The rate does not show causes.

## Errors noticed in the report

- Page 8 says professional driving permits decreased; page 41 shows an increase of 78,150.
- Page 8 gives learner licence growth as 6.02%; Table 6 shows 0.94%.

## AI use

The code and this README were drafted with AI assistance.
