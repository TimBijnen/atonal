{
 "patcher": {
  "fileversion": 1,
  "appversion": {
   "major": 8,
   "minor": 5,
   "revision": 0,
   "architecture": "x64",
   "modernui": 1
  },
  "classnamespace": "box",
  "rect": [
   80,
   80,
   1400,
   900
  ],
  "openinpresentation": 1,
  "default_fontsize": 10.0,
  "boxes": [
   {
    "box": {
     "id": "obj-1",
     "maxclass": "newobj",
     "patching_rect": [
      400,
      400,
      200,
      22
     ],
     "text": "js seri.js"
    }
   },
   {
    "box": {
     "id": "obj-2",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Mode",
     "presentation": 1,
     "presentation_rect": [
      8,
      4,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-3",
     "maxclass": "live.menu",
     "patching_rect": [
      40,
      40,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      20,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Mode",
       "parameter_shortname": "Mode",
       "parameter_type": 2,
       "parameter_enum": [
        "Matrix",
        "Clock",
        "Arp"
       ],
       "parameter_mmax": 2,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-4",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      70,
      100,
      22
     ],
     "text": "prepend mode"
    }
   },
   {
    "box": {
     "id": "obj-5",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Form",
     "presentation": 1,
     "presentation_rect": [
      84,
      4,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-6",
     "maxclass": "live.menu",
     "patching_rect": [
      190,
      40,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      84,
      20,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Form",
       "parameter_shortname": "Form",
       "parameter_type": 2,
       "parameter_enum": [
        "P",
        "R",
        "I",
        "RI"
       ],
       "parameter_mmax": 3,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-7",
     "maxclass": "newobj",
     "patching_rect": [
      190,
      70,
      100,
      22
     ],
     "text": "prepend form"
    }
   },
   {
    "box": {
     "id": "obj-8",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Row number",
     "presentation": 1,
     "presentation_rect": [
      160,
      4,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-9",
     "maxclass": "live.numbox",
     "patching_rect": [
      340,
      40,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      160,
      20,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Number",
       "parameter_shortname": "Number",
       "parameter_type": 1,
       "parameter_mmin": 0,
       "parameter_mmax": 11,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 0
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-10",
     "maxclass": "newobj",
     "patching_rect": [
      340,
      70,
      93,
      22
     ],
     "text": "prepend num"
    }
   },
   {
    "box": {
     "id": "obj-11",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Transpose",
     "presentation": 1,
     "presentation_rect": [
      236,
      4,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-12",
     "maxclass": "live.numbox",
     "patching_rect": [
      490,
      40,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      236,
      20,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Transpose",
       "parameter_shortname": "Transpose",
       "parameter_type": 1,
       "parameter_mmin": 0,
       "parameter_mmax": 11,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 0
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-13",
     "maxclass": "newobj",
     "patching_rect": [
      490,
      70,
      135,
      22
     ],
     "text": "prepend transpose"
    }
   },
   {
    "box": {
     "id": "obj-14",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Octave",
     "presentation": 1,
     "presentation_rect": [
      312,
      4,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-15",
     "maxclass": "live.numbox",
     "patching_rect": [
      640,
      40,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      312,
      20,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Octave",
       "parameter_shortname": "Octave",
       "parameter_type": 1,
       "parameter_mmin": -2,
       "parameter_mmax": 8,
       "parameter_initial": [
        3
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 0
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-16",
     "maxclass": "newobj",
     "patching_rect": [
      640,
      70,
      114,
      22
     ],
     "text": "prepend octave"
    }
   },
   {
    "box": {
     "id": "obj-17",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "This track",
     "presentation": 1,
     "presentation_rect": [
      388,
      4,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-18",
     "maxclass": "live.menu",
     "patching_rect": [
      790,
      40,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      388,
      20,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Local out",
       "parameter_shortname": "Local out",
       "parameter_type": 2,
       "parameter_enum": [
        "voice 1",
        "all",
        "none"
       ],
       "parameter_mmax": 2,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-19",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Hour",
     "presentation": 1,
     "presentation_rect": [
      8,
      40,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-20",
     "maxclass": "live.numbox",
     "patching_rect": [
      40,
      120,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      56,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Hour",
       "parameter_shortname": "Hour",
       "parameter_type": 1,
       "parameter_mmin": 1,
       "parameter_mmax": 12,
       "parameter_initial": [
        1
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 0
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-21",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      150,
      100,
      22
     ],
     "text": "prepend hour"
    }
   },
   {
    "box": {
     "id": "obj-22",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Field (0-3)",
     "presentation": 1,
     "presentation_rect": [
      84,
      40,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-23",
     "maxclass": "live.numbox",
     "patching_rect": [
      190,
      120,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      84,
      56,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Field",
       "parameter_shortname": "Field",
       "parameter_type": 1,
       "parameter_mmin": 0,
       "parameter_mmax": 3,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 0
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-24",
     "maxclass": "newobj",
     "patching_rect": [
      190,
      150,
      107,
      22
     ],
     "text": "prepend field"
    }
   },
   {
    "box": {
     "id": "obj-25",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Play",
     "presentation": 1,
     "presentation_rect": [
      160,
      40,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-26",
     "maxclass": "live.menu",
     "patching_rect": [
      340,
      120,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      160,
      56,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Play",
       "parameter_shortname": "Play",
       "parameter_type": 2,
       "parameter_enum": [
        "triangle",
        "field"
       ],
       "parameter_mmax": 1,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-27",
     "maxclass": "newobj",
     "patching_rect": [
      340,
      150,
      100,
      22
     ],
     "text": "prepend play"
    }
   },
   {
    "box": {
     "id": "obj-28",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Triangle (0-3)",
     "presentation": 1,
     "presentation_rect": [
      236,
      40,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-29",
     "maxclass": "live.numbox",
     "patching_rect": [
      490,
      120,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      236,
      56,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Triangle",
       "parameter_shortname": "Triangle",
       "parameter_type": 1,
       "parameter_mmin": 0,
       "parameter_mmax": 3,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 0
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-30",
     "maxclass": "newobj",
     "patching_rect": [
      490,
      150,
      128,
      22
     ],
     "text": "prepend triangle"
    }
   },
   {
    "box": {
     "id": "obj-31",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Arp direction",
     "presentation": 1,
     "presentation_rect": [
      312,
      40,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-32",
     "maxclass": "live.menu",
     "patching_rect": [
      640,
      120,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      312,
      56,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Direction",
       "parameter_shortname": "Direction",
       "parameter_type": 2,
       "parameter_enum": [
        "up",
        "down",
        "up-down",
        "down-up",
        "up-down+",
        "down-up+",
        "converge",
        "diverge",
        "as played"
       ],
       "parameter_mmax": 8,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-33",
     "maxclass": "newobj",
     "patching_rect": [
      640,
      150,
      114,
      22
     ],
     "text": "prepend arpdir"
    }
   },
   {
    "box": {
     "id": "obj-34",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Gate %",
     "presentation": 1,
     "presentation_rect": [
      388,
      40,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-35",
     "maxclass": "live.numbox",
     "patching_rect": [
      790,
      120,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      388,
      56,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Gate",
       "parameter_shortname": "Gate",
       "parameter_type": 1,
       "parameter_mmin": 5,
       "parameter_mmax": 100,
       "parameter_initial": [
        50
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 0
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-36",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Voice 2",
     "presentation": 1,
     "presentation_rect": [
      8,
      76,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-37",
     "maxclass": "live.menu",
     "patching_rect": [
      40,
      200,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      92,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Voice 2",
       "parameter_shortname": "Voice 2",
       "parameter_type": 2,
       "parameter_enum": [
        "off",
        "mirror",
        "canon",
        "next",
        "unison"
       ],
       "parameter_mmax": 4,
       "parameter_initial": [
        1
       ],
       "parameter_initial_enable": 1
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-38",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      230,
      114,
      22
     ],
     "text": "prepend vsrc 2"
    }
   },
   {
    "box": {
     "id": "obj-39",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "V2 semitones",
     "presentation": 1,
     "presentation_rect": [
      8,
      112,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-40",
     "maxclass": "live.numbox",
     "patching_rect": [
      190,
      200,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      128,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "V2 trans",
       "parameter_shortname": "V2 trans",
       "parameter_type": 1,
       "parameter_mmin": -36,
       "parameter_mmax": 36,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 0
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-41",
     "maxclass": "newobj",
     "patching_rect": [
      190,
      230,
      128,
      22
     ],
     "text": "prepend vtrans 2"
    }
   },
   {
    "box": {
     "id": "obj-42",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Voice 3",
     "presentation": 1,
     "presentation_rect": [
      84,
      76,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-43",
     "maxclass": "live.menu",
     "patching_rect": [
      340,
      200,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      84,
      92,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Voice 3",
       "parameter_shortname": "Voice 3",
       "parameter_type": 2,
       "parameter_enum": [
        "off",
        "mirror",
        "canon",
        "next",
        "unison"
       ],
       "parameter_mmax": 4,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-44",
     "maxclass": "newobj",
     "patching_rect": [
      340,
      230,
      114,
      22
     ],
     "text": "prepend vsrc 3"
    }
   },
   {
    "box": {
     "id": "obj-45",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "V3 semitones",
     "presentation": 1,
     "presentation_rect": [
      84,
      112,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-46",
     "maxclass": "live.numbox",
     "patching_rect": [
      490,
      200,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      84,
      128,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "V3 trans",
       "parameter_shortname": "V3 trans",
       "parameter_type": 1,
       "parameter_mmin": -36,
       "parameter_mmax": 36,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 0
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-47",
     "maxclass": "newobj",
     "patching_rect": [
      490,
      230,
      128,
      22
     ],
     "text": "prepend vtrans 3"
    }
   },
   {
    "box": {
     "id": "obj-48",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Voice 4",
     "presentation": 1,
     "presentation_rect": [
      160,
      76,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-49",
     "maxclass": "live.menu",
     "patching_rect": [
      640,
      200,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      160,
      92,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Voice 4",
       "parameter_shortname": "Voice 4",
       "parameter_type": 2,
       "parameter_enum": [
        "off",
        "mirror",
        "canon",
        "next",
        "unison"
       ],
       "parameter_mmax": 4,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-50",
     "maxclass": "newobj",
     "patching_rect": [
      640,
      230,
      114,
      22
     ],
     "text": "prepend vsrc 4"
    }
   },
   {
    "box": {
     "id": "obj-51",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "V4 semitones",
     "presentation": 1,
     "presentation_rect": [
      160,
      112,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-52",
     "maxclass": "live.numbox",
     "patching_rect": [
      790,
      200,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      160,
      128,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "V4 trans",
       "parameter_shortname": "V4 trans",
       "parameter_type": 1,
       "parameter_mmin": -36,
       "parameter_mmax": 36,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 0
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-53",
     "maxclass": "newobj",
     "patching_rect": [
      790,
      230,
      128,
      22
     ],
     "text": "prepend vtrans 4"
    }
   },
   {
    "box": {
     "id": "obj-54",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Canon shift",
     "presentation": 1,
     "presentation_rect": [
      236,
      76,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-55",
     "maxclass": "live.numbox",
     "patching_rect": [
      40,
      280,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      236,
      92,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Canon shift",
       "parameter_shortname": "Canon shift",
       "parameter_type": 1,
       "parameter_mmin": 1,
       "parameter_mmax": 11,
       "parameter_initial": [
        3
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 0
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-56",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      310,
      107,
      22
     ],
     "text": "prepend shift"
    }
   },
   {
    "box": {
     "id": "obj-57",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Reverse",
     "presentation": 1,
     "presentation_rect": [
      312,
      76,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-58",
     "maxclass": "live.text",
     "patching_rect": [
      190,
      280,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      312,
      92,
      70,
      15
     ],
     "mode": 1,
     "text": "reverse",
     "texton": "reverse",
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Reverse",
       "parameter_shortname": "Reverse",
       "parameter_type": 2,
       "parameter_enum": [
        "off",
        "on"
       ],
       "parameter_mmax": 1
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-59",
     "maxclass": "newobj",
     "patching_rect": [
      190,
      310,
      121,
      22
     ],
     "text": "prepend reverse"
    }
   },
   {
    "box": {
     "id": "obj-60",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "Rate",
     "presentation": 1,
     "presentation_rect": [
      388,
      76,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-61",
     "maxclass": "live.menu",
     "patching_rect": [
      340,
      280,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      388,
      92,
      70,
      15
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Rate",
       "parameter_shortname": "Rate",
       "parameter_type": 2,
       "parameter_enum": [
        "1/4",
        "1/8",
        "1/8T",
        "1/16",
        "1/16T",
        "1/32"
       ],
       "parameter_mmax": 5,
       "parameter_initial": [
        3
       ],
       "parameter_initial_enable": 1
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-62",
     "maxclass": "comment",
     "patching_rect": [
      0,
      0,
      74,
      18
     ],
     "text": "New row",
     "presentation": 1,
     "presentation_rect": [
      236,
      112,
      74,
      18
     ]
    }
   },
   {
    "box": {
     "id": "obj-63",
     "maxclass": "live.text",
     "patching_rect": [
      490,
      280,
      70,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      236,
      128,
      70,
      15
     ],
     "mode": 0,
     "text": "new row",
     "texton": "new row",
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "New row",
       "parameter_shortname": "New row",
       "parameter_type": 2,
       "parameter_enum": [
        "off",
        "on"
       ],
       "parameter_mmax": 1
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-64",
     "maxclass": "message",
     "patching_rect": [
      900,
      70,
      58,
      22
     ],
     "text": "newrow"
    }
   },
   {
    "box": {
     "id": "obj-65",
     "maxclass": "jsui",
     "patching_rect": [
      900,
      400,
      150,
      150
     ],
     "presentation": 1,
     "presentation_rect": [
      466,
      4,
      150,
      150
     ],
     "filename": "seri-ui.js",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-66",
     "maxclass": "message",
     "patching_rect": [
      400,
      700,
      600,
      22
     ],
     "text": "",
     "presentation": 1,
     "presentation_rect": [
      8,
      150,
      450,
      15
     ]
    }
   },
   {
    "box": {
     "id": "obj-67",
     "maxclass": "newobj",
     "patching_rect": [
      650,
      470,
      142,
      22
     ],
     "text": "route row arpnotes"
    }
   },
   {
    "box": {
     "id": "obj-68",
     "maxclass": "newobj",
     "patching_rect": [
      650,
      500,
      93,
      22
     ],
     "text": "prepend set"
    }
   },
   {
    "box": {
     "id": "obj-69",
     "maxclass": "newobj",
     "patching_rect": [
      650,
      530,
      114,
      22
     ],
     "text": "pattr seri_row",
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "seri_row",
       "parameter_shortname": "seri_row",
       "parameter_type": 3,
       "parameter_invisible": 1
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-70",
     "maxclass": "newobj",
     "patching_rect": [
      650,
      560,
      93,
      22
     ],
     "text": "prepend row"
    }
   },
   {
    "box": {
     "id": "obj-71",
     "maxclass": "newobj",
     "patching_rect": [
      780,
      500,
      93,
      22
     ],
     "text": "prepend set"
    }
   },
   {
    "box": {
     "id": "obj-72",
     "maxclass": "newobj",
     "patching_rect": [
      780,
      530,
      149,
      22
     ],
     "text": "pattr seri_arpnotes",
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "seri_arpnotes",
       "parameter_shortname": "seri_arpnotes",
       "parameter_type": 3,
       "parameter_invisible": 1
      }
     }
    }
   },
   {
    "box": {
     "id": "obj-73",
     "maxclass": "newobj",
     "patching_rect": [
      780,
      560,
      128,
      22
     ],
     "text": "prepend arpnotes"
    }
   },
   {
    "box": {
     "id": "obj-74",
     "maxclass": "newobj",
     "patching_rect": [
      400,
      200,
      121,
      22
     ],
     "text": "live.thisdevice"
    }
   },
   {
    "box": {
     "id": "obj-75",
     "maxclass": "newobj",
     "patching_rect": [
      400,
      230,
      65,
      22
     ],
     "text": "t b b b"
    }
   },
   {
    "box": {
     "id": "obj-76",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      630,
      121,
      22
     ],
     "text": "sel 0 1 2 3 4 5"
    }
   },
   {
    "box": {
     "id": "obj-77",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      700,
      220,
      22
     ],
     "text": "metro 16n @quantize 16n @active 1"
    }
   },
   {
    "box": {
     "id": "obj-78",
     "maxclass": "message",
     "patching_rect": [
      40,
      660,
      115,
      22
     ],
     "text": "interval 4n, quantize 4n"
    }
   },
   {
    "box": {
     "id": "obj-79",
     "maxclass": "message",
     "patching_rect": [
      160,
      660,
      115,
      22
     ],
     "text": "interval 8n, quantize 8n"
    }
   },
   {
    "box": {
     "id": "obj-80",
     "maxclass": "message",
     "patching_rect": [
      280,
      660,
      115,
      22
     ],
     "text": "interval 8nt, quantize 8nt"
    }
   },
   {
    "box": {
     "id": "obj-81",
     "maxclass": "message",
     "patching_rect": [
      400,
      660,
      115,
      22
     ],
     "text": "interval 16n, quantize 16n"
    }
   },
   {
    "box": {
     "id": "obj-82",
     "maxclass": "message",
     "patching_rect": [
      520,
      660,
      115,
      22
     ],
     "text": "interval 16nt, quantize 16nt"
    }
   },
   {
    "box": {
     "id": "obj-83",
     "maxclass": "message",
     "patching_rect": [
      640,
      660,
      115,
      22
     ],
     "text": "interval 32n, quantize 32n"
    }
   },
   {
    "box": {
     "id": "obj-84",
     "maxclass": "newobj",
     "patching_rect": [
      600,
      600,
      79,
      22
     ],
     "text": "plugsync~"
    }
   },
   {
    "box": {
     "id": "obj-85",
     "maxclass": "newobj",
     "patching_rect": [
      600,
      630,
      58,
      22
     ],
     "text": "change"
    }
   },
   {
    "box": {
     "id": "obj-86",
     "maxclass": "newobj",
     "patching_rect": [
      600,
      660,
      65,
      22
     ],
     "text": "sel 1 0"
    }
   },
   {
    "box": {
     "id": "obj-87",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      730,
      72,
      22
     ],
     "text": "gate 1 0"
    }
   },
   {
    "box": {
     "id": "obj-88",
     "maxclass": "message",
     "patching_rect": [
      600,
      690,
      40,
      22
     ],
     "text": "0"
    }
   },
   {
    "box": {
     "id": "obj-89",
     "maxclass": "message",
     "patching_rect": [
      680,
      690,
      44,
      22
     ],
     "text": "stop"
    }
   },
   {
    "box": {
     "id": "obj-90",
     "maxclass": "newobj",
     "patching_rect": [
      680,
      720,
      79,
      22
     ],
     "text": "s ---stop"
    }
   },
   {
    "box": {
     "id": "obj-91",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      760,
      65,
      22
     ],
     "text": "t b b b"
    }
   },
   {
    "box": {
     "id": "obj-92",
     "maxclass": "newobj",
     "patching_rect": [
      200,
      790,
      51,
      22
     ],
     "text": "timer"
    }
   },
   {
    "box": {
     "id": "obj-93",
     "maxclass": "newobj",
     "patching_rect": [
      200,
      820,
      150,
      22
     ],
     "text": "expr $f1 * $f2 / 100."
    }
   },
   {
    "box": {
     "id": "obj-94",
     "maxclass": "newobj",
     "patching_rect": [
      200,
      850,
      114,
      22
     ],
     "text": "clip 5. 10000."
    }
   },
   {
    "box": {
     "id": "obj-95",
     "maxclass": "newobj",
     "patching_rect": [
      200,
      880,
      72,
      22
     ],
     "text": "s ---dur"
    }
   },
   {
    "box": {
     "id": "obj-96",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      790,
      40,
      22
     ],
     "text": "i"
    }
   },
   {
    "box": {
     "id": "obj-97",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      820,
      44,
      22
     ],
     "text": "% 12"
    }
   },
   {
    "box": {
     "id": "obj-98",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      850,
      51,
      22
     ],
     "text": "t i i"
    }
   },
   {
    "box": {
     "id": "obj-99",
     "maxclass": "newobj",
     "patching_rect": [
      120,
      850,
      40,
      22
     ],
     "text": "+ 1"
    }
   },
   {
    "box": {
     "id": "obj-100",
     "maxclass": "newobj",
     "patching_rect": [
      120,
      880,
      44,
      22
     ],
     "text": "% 12"
    }
   },
   {
    "box": {
     "id": "obj-101",
     "maxclass": "newobj",
     "patching_rect": [
      400,
      440,
      100,
      22
     ],
     "text": "route length"
    }
   },
   {
    "box": {
     "id": "obj-102",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      910,
      150,
      22
     ],
     "text": "coll ---seri_steps"
    }
   },
   {
    "box": {
     "id": "obj-103",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      940,
      114,
      22
     ],
     "text": "unpack 0 0 0 0"
    }
   },
   {
    "box": {
     "id": "obj-104",
     "maxclass": "newobj",
     "patching_rect": [
      1000,
      630,
      107,
      22
     ],
     "text": "expr $i1 != 2"
    }
   },
   {
    "box": {
     "id": "obj-105",
     "maxclass": "newobj",
     "patching_rect": [
      1100,
      630,
      107,
      22
     ],
     "text": "expr $i1 == 1"
    }
   },
   {
    "box": {
     "id": "obj-106",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      1200,
      86,
      22
     ],
     "text": "midiformat"
    }
   },
   {
    "box": {
     "id": "obj-107",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      1230,
      65,
      22
     ],
     "text": "midiout"
    }
   },
   {
    "box": {
     "id": "obj-108",
     "maxclass": "newobj",
     "patching_rect": [
      300,
      1170,
      58,
      22
     ],
     "text": "midiin"
    }
   },
   {
    "box": {
     "id": "obj-109",
     "maxclass": "newobj",
     "patching_rect": [
      700,
      1000,
      79,
      22
     ],
     "text": "r ---stop"
    }
   },
   {
    "box": {
     "id": "obj-110",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      970,
      58,
      22
     ],
     "text": "sel -1"
    }
   },
   {
    "box": {
     "id": "obj-111",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      1000,
      107,
      22
     ],
     "text": "pack 0 100 0."
    }
   },
   {
    "box": {
     "id": "obj-112",
     "maxclass": "newobj",
     "patching_rect": [
      140,
      970,
      72,
      22
     ],
     "text": "r ---dur"
    }
   },
   {
    "box": {
     "id": "obj-113",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      1030,
      51,
      22
     ],
     "text": "t l l"
    }
   },
   {
    "box": {
     "id": "obj-114",
     "maxclass": "newobj",
     "patching_rect": [
      100,
      1060,
      79,
      22
     ],
     "text": "s seri_v1"
    }
   },
   {
    "box": {
     "id": "obj-115",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      1060,
      72,
      22
     ],
     "text": "gate 1 1"
    }
   },
   {
    "box": {
     "id": "obj-116",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      1090,
      107,
      22
     ],
     "text": "unpack 0 0 0."
    }
   },
   {
    "box": {
     "id": "obj-117",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      1120,
      128,
      22
     ],
     "text": "makenote 100 100"
    }
   },
   {
    "box": {
     "id": "obj-118",
     "maxclass": "newobj",
     "patching_rect": [
      40,
      1150,
      72,
      22
     ],
     "text": "pack 0 0"
    }
   },
   {
    "box": {
     "id": "obj-119",
     "maxclass": "newobj",
     "patching_rect": [
      160,
      1150,
      86,
      22
     ],
     "text": "loadmess 1"
    }
   },
   {
    "box": {
     "id": "obj-120",
     "maxclass": "newobj",
     "patching_rect": [
      270,
      970,
      58,
      22
     ],
     "text": "sel -1"
    }
   },
   {
    "box": {
     "id": "obj-121",
     "maxclass": "newobj",
     "patching_rect": [
      270,
      1000,
      107,
      22
     ],
     "text": "pack 0 100 0."
    }
   },
   {
    "box": {
     "id": "obj-122",
     "maxclass": "newobj",
     "patching_rect": [
      370,
      970,
      72,
      22
     ],
     "text": "r ---dur"
    }
   },
   {
    "box": {
     "id": "obj-123",
     "maxclass": "newobj",
     "patching_rect": [
      270,
      1030,
      51,
      22
     ],
     "text": "t l l"
    }
   },
   {
    "box": {
     "id": "obj-124",
     "maxclass": "newobj",
     "patching_rect": [
      330,
      1060,
      79,
      22
     ],
     "text": "s seri_v2"
    }
   },
   {
    "box": {
     "id": "obj-125",
     "maxclass": "newobj",
     "patching_rect": [
      270,
      1060,
      72,
      22
     ],
     "text": "gate 1 1"
    }
   },
   {
    "box": {
     "id": "obj-126",
     "maxclass": "newobj",
     "patching_rect": [
      270,
      1090,
      107,
      22
     ],
     "text": "unpack 0 0 0."
    }
   },
   {
    "box": {
     "id": "obj-127",
     "maxclass": "newobj",
     "patching_rect": [
      270,
      1120,
      128,
      22
     ],
     "text": "makenote 100 100"
    }
   },
   {
    "box": {
     "id": "obj-128",
     "maxclass": "newobj",
     "patching_rect": [
      270,
      1150,
      72,
      22
     ],
     "text": "pack 0 0"
    }
   },
   {
    "box": {
     "id": "obj-129",
     "maxclass": "newobj",
     "patching_rect": [
      390,
      1150,
      86,
      22
     ],
     "text": "loadmess 2"
    }
   },
   {
    "box": {
     "id": "obj-130",
     "maxclass": "newobj",
     "patching_rect": [
      500,
      970,
      58,
      22
     ],
     "text": "sel -1"
    }
   },
   {
    "box": {
     "id": "obj-131",
     "maxclass": "newobj",
     "patching_rect": [
      500,
      1000,
      107,
      22
     ],
     "text": "pack 0 100 0."
    }
   },
   {
    "box": {
     "id": "obj-132",
     "maxclass": "newobj",
     "patching_rect": [
      600,
      970,
      72,
      22
     ],
     "text": "r ---dur"
    }
   },
   {
    "box": {
     "id": "obj-133",
     "maxclass": "newobj",
     "patching_rect": [
      500,
      1030,
      51,
      22
     ],
     "text": "t l l"
    }
   },
   {
    "box": {
     "id": "obj-134",
     "maxclass": "newobj",
     "patching_rect": [
      560,
      1060,
      79,
      22
     ],
     "text": "s seri_v3"
    }
   },
   {
    "box": {
     "id": "obj-135",
     "maxclass": "newobj",
     "patching_rect": [
      500,
      1060,
      72,
      22
     ],
     "text": "gate 1 1"
    }
   },
   {
    "box": {
     "id": "obj-136",
     "maxclass": "newobj",
     "patching_rect": [
      500,
      1090,
      107,
      22
     ],
     "text": "unpack 0 0 0."
    }
   },
   {
    "box": {
     "id": "obj-137",
     "maxclass": "newobj",
     "patching_rect": [
      500,
      1120,
      128,
      22
     ],
     "text": "makenote 100 100"
    }
   },
   {
    "box": {
     "id": "obj-138",
     "maxclass": "newobj",
     "patching_rect": [
      500,
      1150,
      72,
      22
     ],
     "text": "pack 0 0"
    }
   },
   {
    "box": {
     "id": "obj-139",
     "maxclass": "newobj",
     "patching_rect": [
      620,
      1150,
      86,
      22
     ],
     "text": "loadmess 3"
    }
   },
   {
    "box": {
     "id": "obj-140",
     "maxclass": "newobj",
     "patching_rect": [
      730,
      970,
      58,
      22
     ],
     "text": "sel -1"
    }
   },
   {
    "box": {
     "id": "obj-141",
     "maxclass": "newobj",
     "patching_rect": [
      730,
      1000,
      107,
      22
     ],
     "text": "pack 0 100 0."
    }
   },
   {
    "box": {
     "id": "obj-142",
     "maxclass": "newobj",
     "patching_rect": [
      830,
      970,
      72,
      22
     ],
     "text": "r ---dur"
    }
   },
   {
    "box": {
     "id": "obj-143",
     "maxclass": "newobj",
     "patching_rect": [
      730,
      1030,
      51,
      22
     ],
     "text": "t l l"
    }
   },
   {
    "box": {
     "id": "obj-144",
     "maxclass": "newobj",
     "patching_rect": [
      790,
      1060,
      79,
      22
     ],
     "text": "s seri_v4"
    }
   },
   {
    "box": {
     "id": "obj-145",
     "maxclass": "newobj",
     "patching_rect": [
      730,
      1060,
      72,
      22
     ],
     "text": "gate 1 1"
    }
   },
   {
    "box": {
     "id": "obj-146",
     "maxclass": "newobj",
     "patching_rect": [
      730,
      1090,
      107,
      22
     ],
     "text": "unpack 0 0 0."
    }
   },
   {
    "box": {
     "id": "obj-147",
     "maxclass": "newobj",
     "patching_rect": [
      730,
      1120,
      128,
      22
     ],
     "text": "makenote 100 100"
    }
   },
   {
    "box": {
     "id": "obj-148",
     "maxclass": "newobj",
     "patching_rect": [
      730,
      1150,
      72,
      22
     ],
     "text": "pack 0 0"
    }
   },
   {
    "box": {
     "id": "obj-149",
     "maxclass": "newobj",
     "patching_rect": [
      850,
      1150,
      86,
      22
     ],
     "text": "loadmess 4"
    }
   }
  ],
  "lines": [
   {
    "patchline": {
     "source": [
      "obj-3",
      0
     ],
     "destination": [
      "obj-4",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-4",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-6",
      0
     ],
     "destination": [
      "obj-7",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-7",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-9",
      0
     ],
     "destination": [
      "obj-10",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-10",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-12",
      0
     ],
     "destination": [
      "obj-13",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-13",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-15",
      0
     ],
     "destination": [
      "obj-16",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-16",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-20",
      0
     ],
     "destination": [
      "obj-21",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-21",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-23",
      0
     ],
     "destination": [
      "obj-24",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-24",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-26",
      0
     ],
     "destination": [
      "obj-27",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-27",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-29",
      0
     ],
     "destination": [
      "obj-30",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-30",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-32",
      0
     ],
     "destination": [
      "obj-33",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-33",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-37",
      0
     ],
     "destination": [
      "obj-38",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-38",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-40",
      0
     ],
     "destination": [
      "obj-41",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-41",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-43",
      0
     ],
     "destination": [
      "obj-44",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-44",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-46",
      0
     ],
     "destination": [
      "obj-47",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-47",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-49",
      0
     ],
     "destination": [
      "obj-50",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-50",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-52",
      0
     ],
     "destination": [
      "obj-53",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-53",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-55",
      0
     ],
     "destination": [
      "obj-56",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-56",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-58",
      0
     ],
     "destination": [
      "obj-59",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-59",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-63",
      0
     ],
     "destination": [
      "obj-64",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-64",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      2
     ],
     "destination": [
      "obj-65",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-65",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      4
     ],
     "destination": [
      "obj-66",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      3
     ],
     "destination": [
      "obj-67",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-67",
      0
     ],
     "destination": [
      "obj-68",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-68",
      0
     ],
     "destination": [
      "obj-69",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-69",
      0
     ],
     "destination": [
      "obj-70",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-70",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-67",
      1
     ],
     "destination": [
      "obj-71",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-71",
      0
     ],
     "destination": [
      "obj-72",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-72",
      0
     ],
     "destination": [
      "obj-73",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-73",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-74",
      0
     ],
     "destination": [
      "obj-75",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-75",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-75",
      1
     ],
     "destination": [
      "obj-69",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-75",
      1
     ],
     "destination": [
      "obj-72",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-61",
      0
     ],
     "destination": [
      "obj-76",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-76",
      0
     ],
     "destination": [
      "obj-78",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-78",
      0
     ],
     "destination": [
      "obj-77",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-76",
      1
     ],
     "destination": [
      "obj-79",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-79",
      0
     ],
     "destination": [
      "obj-77",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-76",
      2
     ],
     "destination": [
      "obj-80",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-80",
      0
     ],
     "destination": [
      "obj-77",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-76",
      3
     ],
     "destination": [
      "obj-81",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-81",
      0
     ],
     "destination": [
      "obj-77",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-76",
      4
     ],
     "destination": [
      "obj-82",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-82",
      0
     ],
     "destination": [
      "obj-77",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-76",
      5
     ],
     "destination": [
      "obj-83",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-83",
      0
     ],
     "destination": [
      "obj-77",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-84",
      0
     ],
     "destination": [
      "obj-85",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-85",
      0
     ],
     "destination": [
      "obj-86",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-85",
      0
     ],
     "destination": [
      "obj-87",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-77",
      0
     ],
     "destination": [
      "obj-87",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-86",
      0
     ],
     "destination": [
      "obj-88",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-86",
      1
     ],
     "destination": [
      "obj-89",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-89",
      0
     ],
     "destination": [
      "obj-90",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-87",
      0
     ],
     "destination": [
      "obj-91",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-91",
      2
     ],
     "destination": [
      "obj-92",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-91",
      1
     ],
     "destination": [
      "obj-92",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-92",
      0
     ],
     "destination": [
      "obj-93",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-35",
      0
     ],
     "destination": [
      "obj-93",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-93",
      0
     ],
     "destination": [
      "obj-94",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-94",
      0
     ],
     "destination": [
      "obj-95",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-91",
      0
     ],
     "destination": [
      "obj-96",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-88",
      0
     ],
     "destination": [
      "obj-96",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-96",
      0
     ],
     "destination": [
      "obj-97",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-97",
      0
     ],
     "destination": [
      "obj-98",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-98",
      1
     ],
     "destination": [
      "obj-99",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-99",
      0
     ],
     "destination": [
      "obj-100",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-100",
      0
     ],
     "destination": [
      "obj-96",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      1
     ],
     "destination": [
      "obj-101",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-101",
      0
     ],
     "destination": [
      "obj-97",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-101",
      0
     ],
     "destination": [
      "obj-100",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      0
     ],
     "destination": [
      "obj-102",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-98",
      0
     ],
     "destination": [
      "obj-102",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-98",
      0
     ],
     "destination": [
      "obj-65",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-102",
      0
     ],
     "destination": [
      "obj-103",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-18",
      0
     ],
     "destination": [
      "obj-104",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-18",
      0
     ],
     "destination": [
      "obj-105",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-106",
      0
     ],
     "destination": [
      "obj-107",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-108",
      0
     ],
     "destination": [
      "obj-107",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-103",
      0
     ],
     "destination": [
      "obj-110",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-110",
      1
     ],
     "destination": [
      "obj-111",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-112",
      0
     ],
     "destination": [
      "obj-111",
      2
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-111",
      0
     ],
     "destination": [
      "obj-113",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-113",
      1
     ],
     "destination": [
      "obj-114",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-104",
      0
     ],
     "destination": [
      "obj-115",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-113",
      0
     ],
     "destination": [
      "obj-115",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-115",
      0
     ],
     "destination": [
      "obj-116",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-116",
      0
     ],
     "destination": [
      "obj-117",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-116",
      1
     ],
     "destination": [
      "obj-117",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-116",
      2
     ],
     "destination": [
      "obj-117",
      2
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-109",
      0
     ],
     "destination": [
      "obj-117",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-117",
      0
     ],
     "destination": [
      "obj-118",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-117",
      1
     ],
     "destination": [
      "obj-118",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-118",
      0
     ],
     "destination": [
      "obj-106",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-119",
      0
     ],
     "destination": [
      "obj-106",
      6
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-103",
      1
     ],
     "destination": [
      "obj-120",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-120",
      1
     ],
     "destination": [
      "obj-121",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-122",
      0
     ],
     "destination": [
      "obj-121",
      2
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-121",
      0
     ],
     "destination": [
      "obj-123",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-123",
      1
     ],
     "destination": [
      "obj-124",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-105",
      0
     ],
     "destination": [
      "obj-125",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-123",
      0
     ],
     "destination": [
      "obj-125",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-125",
      0
     ],
     "destination": [
      "obj-126",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-126",
      0
     ],
     "destination": [
      "obj-127",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-126",
      1
     ],
     "destination": [
      "obj-127",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-126",
      2
     ],
     "destination": [
      "obj-127",
      2
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-109",
      0
     ],
     "destination": [
      "obj-127",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-127",
      0
     ],
     "destination": [
      "obj-128",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-127",
      1
     ],
     "destination": [
      "obj-128",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-128",
      0
     ],
     "destination": [
      "obj-106",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-129",
      0
     ],
     "destination": [
      "obj-106",
      6
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-103",
      2
     ],
     "destination": [
      "obj-130",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-130",
      1
     ],
     "destination": [
      "obj-131",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-132",
      0
     ],
     "destination": [
      "obj-131",
      2
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-131",
      0
     ],
     "destination": [
      "obj-133",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-133",
      1
     ],
     "destination": [
      "obj-134",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-105",
      0
     ],
     "destination": [
      "obj-135",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-133",
      0
     ],
     "destination": [
      "obj-135",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-135",
      0
     ],
     "destination": [
      "obj-136",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-136",
      0
     ],
     "destination": [
      "obj-137",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-136",
      1
     ],
     "destination": [
      "obj-137",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-136",
      2
     ],
     "destination": [
      "obj-137",
      2
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-109",
      0
     ],
     "destination": [
      "obj-137",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-137",
      0
     ],
     "destination": [
      "obj-138",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-137",
      1
     ],
     "destination": [
      "obj-138",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-138",
      0
     ],
     "destination": [
      "obj-106",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-139",
      0
     ],
     "destination": [
      "obj-106",
      6
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-103",
      3
     ],
     "destination": [
      "obj-140",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-140",
      1
     ],
     "destination": [
      "obj-141",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-142",
      0
     ],
     "destination": [
      "obj-141",
      2
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-141",
      0
     ],
     "destination": [
      "obj-143",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-143",
      1
     ],
     "destination": [
      "obj-144",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-105",
      0
     ],
     "destination": [
      "obj-145",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-143",
      0
     ],
     "destination": [
      "obj-145",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-145",
      0
     ],
     "destination": [
      "obj-146",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-146",
      0
     ],
     "destination": [
      "obj-147",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-146",
      1
     ],
     "destination": [
      "obj-147",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-146",
      2
     ],
     "destination": [
      "obj-147",
      2
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-109",
      0
     ],
     "destination": [
      "obj-147",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-147",
      0
     ],
     "destination": [
      "obj-148",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-147",
      1
     ],
     "destination": [
      "obj-148",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-148",
      0
     ],
     "destination": [
      "obj-106",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-149",
      0
     ],
     "destination": [
      "obj-106",
      6
     ]
    }
   }
  ]
 }
}