/* Entirely fictional publication and synthetic observations for evaluation. */
window.ALDER_CONTENT = {
  "fictional": true,
  "name": "Alder Water Notes",
  "editionNote": "A fictional field publication and synthetic dataset, created for this evaluation. These are not live measurements.",
  "about": "Short reports on how water moves through the invented Alder catchment. Read the observations alongside the limits of the measurements; a short sample cannot describe every part of a district.",
  "districts": [
    "North Reach",
    "Mill Quarter",
    "South Basin"
  ],
  "bulletins": [
    {
      "id": "awn-006",
      "title": "A full gauge is not a full catchment",
      "date": "2026-10-28",
      "topic": "Reading the data",
      "deck": "Why one wet week and one measurement point tell different stories.",
      "readingMinutes": 4,
      "observationIds": [
        "AW-01",
        "AW-02",
        "AW-03",
        "AW-04",
        "AW-05",
        "AW-06",
        "AW-07",
        "AW-08",
        "AW-09"
      ],
      "paragraphs": [
        {
          "heading": "Two scales in the same week",
          "text": "The North Reach gauge recorded 18 mm of rain in the first observation week and 31 mm in the second. Over the same interval its storage reading moved from 62% to 65%. The numbers describe different things: rain collected at one point during seven days, and a storage estimate at the end of that interval."
        },
        {
          "heading": "Follow the ground",
          "text": "Rain can wet soil, enter a stream, evaporate, or arrive at storage after a delay. These records do not measure those routes. The two readings are useful context for one another, but they do not establish how much of that rain reached a particular reservoir."
        },
        {
          "heading": "An uneven picture",
          "text": "Mill Quarter and South Basin have different totals in the same weeks. Comparing them helps a reader ask where conditions differed. It does not make the three gauges a complete map of the catchment, and an average would hide those differences."
        },
        {
          "heading": "Read absence carefully",
          "text": "The final South Basin rainfall entry is missing because the gauge could not be read. It is not zero rainfall. Keep that gap visible when sorting, copying or charting the observations."
        },
        {
          "heading": "What to look at next",
          "text": "Start with the dated rows, then compare one district across the three weeks. This small fictional series supports a description of the sample; it does not support a trend claim, a forecast or advice about household restrictions."
        }
      ],
      "sourceNote": "Source: synthetic Alder gauge log, October 2026. Rainfall is a seven-day total in mm; storage is an end-of-week percentage. One gauge per district; no uncertainty estimates are supplied."
    },
    {
      "id": "awn-005",
      "title": "Where a missing reading belongs",
      "date": "2026-10-21",
      "topic": "Methods",
      "deck": "Keep a gap in view without turning it into a dry week.",
      "readingMinutes": 3,
      "observationIds": [
        "AW-07",
        "AW-08",
        "AW-09"
      ],
      "paragraphs": [
        {
          "heading": "A gap has a cause",
          "text": "The South Basin gauge was inaccessible during the last scheduled visit. The log records a missing rainfall reading and retains the separate storage estimate. One missing field does not erase the rest of the row."
        },
        {
          "heading": "Keep units with the number",
          "text": "A dash in the rainfall column means not recorded. A value of 0 mm would mean the gauge was read and showed no accumulated rain. The distinction should survive a chart, a summary and a copied note."
        },
        {
          "heading": "A useful next visit",
          "text": "A later visit may add context but cannot recreate the missing seven-day measurement. The dataset leaves the field empty rather than estimating it from a neighbouring district."
        }
      ],
      "sourceNote": "Source: synthetic field note AWN-M03. Missing values are represented by null in the supplied data and must remain explicitly missing."
    },
    {
      "id": "awn-004",
      "title": "Three places, one date",
      "date": "2026-10-14",
      "topic": "Field notes",
      "deck": "A comparison across the catchment should begin with place.",
      "readingMinutes": 3,
      "observationIds": [
        "AW-04",
        "AW-05",
        "AW-06"
      ],
      "paragraphs": [
        {
          "heading": "Start with the district",
          "text": "On 11 October the North Reach, Mill Quarter and South Basin gauges recorded 31 mm, 22 mm and 14 mm of rainfall respectively. Storage estimates were 65%, 57% and 46%. All six values share a date, but they retain separate locations and units."
        },
        {
          "heading": "Difference is not a ranking",
          "text": "A larger rainfall total does not by itself make a district more secure. This sample does not include demand, storage capacity or losses. A tidy league table would imply a conclusion these observations cannot support."
        },
        {
          "heading": "Make a comparison you can explain",
          "text": "Compare rainfall with rainfall, or storage with storage, while keeping the district names beside the values. Return to the raw rows when a summary makes a difference look more certain than it is."
        }
      ],
      "sourceNote": "Source: synthetic Alder gauge log, 11 October 2026. District names and records are fictional."
    },
    {
      "id": "awn-003",
      "title": "The weekly visit",
      "date": "2026-10-07",
      "topic": "Field notes",
      "deck": "How a small log becomes useful through repeatable timing.",
      "readingMinutes": 2,
      "observationIds": [
        "AW-01",
        "AW-02",
        "AW-03"
      ],
      "paragraphs": [
        {
          "heading": "A consistent interval",
          "text": "Each gauge visit closes a seven-day rainfall interval. Storage is recorded at the end of that visit. Keeping the interval consistent makes the rows easier to compare, while still leaving many causes unmeasured."
        },
        {
          "heading": "Write down the limits",
          "text": "A field log needs the date, place and unit as much as it needs the value. This demonstration includes one point per district and three weeks of records. It is a teaching sample, not an operational monitoring service."
        }
      ],
      "sourceNote": "Source: fictional Alder observation protocol v1. The supplied records are synthetic and not suitable for operational decisions."
    }
  ],
  "observations": [
    {
      "id": "AW-01",
      "date": "2026-10-04",
      "district": "North Reach",
      "rainfallMm": 18,
      "storagePct": 62,
      "note": "Scheduled visit."
    },
    {
      "id": "AW-02",
      "date": "2026-10-04",
      "district": "Mill Quarter",
      "rainfallMm": 12,
      "storagePct": 55,
      "note": "Scheduled visit."
    },
    {
      "id": "AW-03",
      "date": "2026-10-04",
      "district": "South Basin",
      "rainfallMm": 9,
      "storagePct": 44,
      "note": "Scheduled visit."
    },
    {
      "id": "AW-04",
      "date": "2026-10-11",
      "district": "North Reach",
      "rainfallMm": 31,
      "storagePct": 65,
      "note": "Scheduled visit."
    },
    {
      "id": "AW-05",
      "date": "2026-10-11",
      "district": "Mill Quarter",
      "rainfallMm": 22,
      "storagePct": 57,
      "note": "Scheduled visit."
    },
    {
      "id": "AW-06",
      "date": "2026-10-11",
      "district": "South Basin",
      "rainfallMm": 14,
      "storagePct": 46,
      "note": "Scheduled visit."
    },
    {
      "id": "AW-07",
      "date": "2026-10-18",
      "district": "North Reach",
      "rainfallMm": 7,
      "storagePct": 64,
      "note": "Scheduled visit."
    },
    {
      "id": "AW-08",
      "date": "2026-10-18",
      "district": "Mill Quarter",
      "rainfallMm": 5,
      "storagePct": 56,
      "note": "Scheduled visit."
    },
    {
      "id": "AW-09",
      "date": "2026-10-18",
      "district": "South Basin",
      "rainfallMm": null,
      "storagePct": 45,
      "note": "Rainfall not recorded: gauge inaccessible. Storage estimate available."
    }
  ],
  "dataNote": "Synthetic weekly observations. Rainfall: seven-day accumulated millimetres. Storage: end-of-week percentage. A missing rainfall value means not recorded, never 0. No live updates, remote saves, uncertainty estimates or operational advice are provided."
};
