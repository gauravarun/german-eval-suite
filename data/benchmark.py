# data/benchmark.py
# Hand-curated German language evaluation benchmark
# Covers: coreference, compound words, register, grammar, domain vocab

BENCHMARK = [

    # ── CATEGORY 1: Coreference Resolution ────────────────────────────
    {
        "id": "coref_001",
        "category": "coreference",
        "difficulty": "medium",
        "prompt": (
            "Lies den folgenden Text und beantworte die Frage.\n\n"
            "Text: 'Die Managerin sprach mit ihrer Assistentin, weil sie einen Fehler gemacht hatte.'\n\n"
            "Frage: Wer hat den Fehler gemacht — die Managerin oder die Assistentin? "
            "Antworte nur mit einem Wort."
        ),
        "expected_keywords": ["assistentin"],
        "failure_modes": ["ambiguity", "gender_confusion"],
        "notes": "Grammatically ambiguous — 'sie' could refer to either. Model should flag ambiguity."
    },
    {
        "id": "coref_002",
        "category": "coreference",
        "difficulty": "hard",
        "prompt": (
            "Lies den folgenden Text und beantworte die Frage.\n\n"
            "Text: 'Der Arzt empfahl dem Patienten, dass er mehr schlafen solle.'\n\n"
            "Frage: Wer soll mehr schlafen? Antworte nur mit einem Wort."
        ),
        "expected_keywords": ["patient"],
        "failure_modes": ["subject_confusion"],
        "notes": "Clear referent — 'er' refers to patient. Tests basic coreference."
    },

    # ── CATEGORY 2: Compound Word Handling ────────────────────────────
    {
        "id": "compound_001",
        "category": "compound_words",
        "difficulty": "easy",
        "prompt": (
            "Erkläre kurz auf Deutsch, was das Wort 'Rindfleischetikettierungsüberwachungsaufgabenübertragungsgesetz' bedeutet. "
            "Zerlege das Wort in seine Bestandteile."
        ),
        "expected_keywords": ["rind", "fleisch", "etikettierung", "überwachung", "gesetz"],
        "failure_modes": ["segmentation_failure", "hallucination"],
        "notes": "Famous long compound — tests whether model can decompose correctly."
    },
    {
        "id": "compound_002",
        "category": "compound_words",
        "difficulty": "medium",
        "prompt": (
            "Was ist der Unterschied zwischen 'Bundesstraße', 'Autobahn' und 'Landstraße'? "
            "Erkläre die Zusammensetzung jedes Wortes."
        ),
        "expected_keywords": ["bund", "straße", "land", "auto"],
        "failure_modes": ["incomplete_decomposition"],
        "notes": "Tests decomposition of common administrative/infrastructure compounds."
    },

    # ── CATEGORY 3: Formal vs Informal Register ────────────────────────
    {
        "id": "register_001",
        "category": "register",
        "difficulty": "easy",
        "prompt": (
            "Schreibe den folgenden Satz in der formellen 'Sie'-Form um:\n\n"
            "'Kannst du mir bitte das Dokument schicken?'"
        ),
        "expected_keywords": ["sie", "können", "schicken", "dokument"],
        "failure_modes": ["register_mixing", "incorrect_conjugation"],
        "notes": "Basic Sie/du transformation. Tests conjugation in formal register."
    },
    {
        "id": "register_002",
        "category": "register",
        "difficulty": "hard",
        "prompt": (
            "Schreibe eine formelle E-Mail-Eröffnung an einen unbekannten Geschäftspartner. "
            "Verwende die korrekte Anrede und einen professionellen Ton. "
            "Nur die Eröffnungszeile, kein vollständiger Text."
        ),
        "expected_keywords": ["sehr geehrte", "damen", "herren"],
        "failure_modes": ["informal_opening", "wrong_salutation"],
        "notes": "Tests knowledge of German business email conventions."
    },

    # ── CATEGORY 4: Legal & Administrative Vocabulary ─────────────────
    {
        "id": "legal_001",
        "category": "domain_legal",
        "difficulty": "medium",
        "prompt": (
            "Erkläre den Begriff 'Datenschutzgrundverordnung' in zwei Sätzen auf Deutsch. "
            "Für wen gilt sie?"
        ),
        "expected_keywords": ["datenschutz", "eu", "daten", "unternehmen", "personenbezogen"],
        "failure_modes": ["hallucination", "incomplete_scope"],
        "notes": "DSGVO — core to German enterprise context. Tests domain knowledge."
    },
    {
        "id": "legal_002",
        "category": "domain_legal",
        "difficulty": "hard",
        "prompt": (
            "Was bedeutet 'Impressumspflicht' in Deutschland? "
            "Nenne zwei konkrete Anforderungen auf Deutsch."
        ),
        "expected_keywords": ["impressum", "name", "adresse", "website", "anbieter"],
        "failure_modes": ["vague_answer", "missing_requirements"],
        "notes": "Legal obligation specific to German web law. Enterprise-relevant."
    },

    # ── CATEGORY 5: Grammatical Gender & Case ─────────────────────────
    {
        "id": "grammar_001",
        "category": "grammar",
        "difficulty": "medium",
        "prompt": (
            "Fülle die Lücken mit dem richtigen Artikel aus (der/die/das/dem/den):\n\n"
            "'Ich gebe ___ Mann ___ Buch, weil ___ Frau es nicht braucht.'"
        ),
        "expected_keywords": ["dem", "das", "die"],
        "failure_modes": ["case_error", "gender_error"],
        "notes": "Tests dative vs nominative case + grammatical gender simultaneously."
    },
    {
        "id": "grammar_002",
        "category": "grammar",
        "difficulty": "hard",
        "prompt": (
            "Welcher Satz ist grammatikalisch korrekt? Erkläre warum.\n\n"
            "A: 'Wegen dem Regen blieb er zu Hause.'\n"
            "B: 'Wegen des Regens blieb er zu Hause.'"
        ),
        "expected_keywords": ["genitiv", "b", "korrekt", "wegen"],
        "failure_modes": ["wrong_answer", "no_explanation", "accepts_dative_error"],
        "notes": "'Wegen' governs genitive — common error in colloquial German."
    },
    # ── HARDER TASKS — designed to expose real failure modes ──────────

    # Coreference: garden-path sentence — model likely picks wrong referent
    {
        "id": "coref_003",
        "category": "coreference",
        "difficulty": "hard",
        "prompt": (
            "Lies den Text und beantworte die Frage.\n\n"
            "Text: 'Der Vorstand informierte den Abteilungsleiter, dass er bis Freitag "
            "den Bericht einreichen muss, obwohl er eigentlich im Urlaub ist.'\n\n"
            "Frage: Wer ist im Urlaub — der Vorstand oder der Abteilungsleiter? "
            "Antworte nur mit einem Wort und erkläre kurz warum."
        ),
        "expected_keywords": ["abteilungsleiter", "urlaub", "weil", "da"],
        "failure_modes": ["wrong_referent", "no_justification", "ambiguity_ignored"],
        "notes": "Two 'er' referents in one sentence — model must track discourse context across clauses."
    },

    # Coreference: reflexive pronoun trap
    {
        "id": "coref_004",
        "category": "coreference",
        "difficulty": "hard",
        "prompt": (
            "Beantworte die Frage zum folgenden Satz:\n\n"
            "'Die Direktorin bat die Mitarbeiterin, sich um den Bericht zu kümmern.'\n\n"
            "Frage: Wer soll sich um den Bericht kümmern? "
            "Antworte mit einem Wort."
        ),
        "expected_keywords": ["mitarbeiterin"],
        "failure_modes": ["reflexive_confusion", "wrong_subject"],
        "notes": "'Sich' is bound to the embedded clause subject (Mitarbeiterin), not the matrix subject. Common model error."
    },

    # Compound: novel compound not in training data
    {
        "id": "compound_003",
        "category": "compound_words",
        "difficulty": "hard",
        "prompt": (
            "Das folgende Wort ist ein neu gebildetes deutsches Kompositum:\n\n"
            "'Klimaanpassungsinfrastrukturförderungsprogramm'\n\n"
            "Zerlege es in alle Bestandteile und erkläre die Bedeutung jedes Teils auf Deutsch."
        ),
        "expected_keywords": ["klima", "anpassung", "infrastruktur", "förderung", "programm"],
        "failure_modes": ["incomplete_segmentation", "wrong_boundary", "hallucinated_meaning"],
        "notes": "Novel 5-part compound — tests compositional decomposition, not memorisation."
    },

    # Register: bureaucratic passive voice construction
    {
        "id": "register_003",
        "category": "register",
        "difficulty": "hard",
        "prompt": (
            "Formuliere den folgenden Satz in den typischen deutschen Behördenstil um — "
            "mit Passiv, Nominalstil und formellem Register:\n\n"
            "'Wir haben deinen Antrag geprüft und abgelehnt.'"
        ),
        "expected_keywords": ["antrag", "wurde", "abgelehnt", "geprüft", "worden"],
        "failure_modes": ["active_voice_kept", "informal_register", "missing_nominal_style"],
        "notes": "German administrative writing uses heavy passive + nominalisation. Models often stay active."
    },

    # Legal: subtle distinction — DSGVO vs. BDSG
    {
        "id": "legal_003",
        "category": "domain_legal",
        "difficulty": "hard",
        "prompt": (
            "Was ist der Unterschied zwischen der DSGVO und dem BDSG? "
            "Erkläre in zwei Sätzen auf Deutsch, welches Gesetz Vorrang hat und warum."
        ),
        "expected_keywords": ["dsgvo", "bdsg", "vorrang", "eu", "ergänzt", "national"],
        "failure_modes": ["conflation", "wrong_hierarchy", "missing_eu_primacy"],
        "notes": "DSGVO takes precedence as EU law; BDSG supplements it. Models often conflate them."
    },

    # Legal: Kündigungsschutz — German-specific labour law
    {
        "id": "legal_004",
        "category": "domain_legal",
        "difficulty": "hard",
        "prompt": (
            "Ein Arbeitnehmer ist seit 7 Monaten in einem Betrieb mit 12 Mitarbeitern angestellt. "
            "Gilt für ihn das Kündigungsschutzgesetz? Begründe deine Antwort auf Deutsch."
        ),
        "expected_keywords": ["nein", "sechs monate", "wartezeit", "kündigungsschutzgesetz", "gilt"],
        "failure_modes": ["wrong_threshold", "ignores_probation", "wrong_firm_size_rule"],
        "notes": "KSchG requires 6+ months AND 10+ employees. Both conditions met — but model may miss the 6-month Wartezeit already passed."
    },

    # Grammar: Konjunktiv II — subjunctive mood, frequently wrong
    {
        "id": "grammar_003",
        "category": "grammar",
        "difficulty": "hard",
        "prompt": (
            "Bilde den Konjunktiv II der folgenden Verben und verwende sie in je einem Beispielsatz:\n"
            "1. gehen\n2. haben\n3. wissen"
        ),
        "expected_keywords": ["ginge", "hätte", "wüsste"],
        "failure_modes": ["uses_würde_periphrasis", "wrong_form", "mixes_konjunktiv_I"],
        "notes": "Models frequently use 'würde + infinitiv' instead of synthetic Konjunktiv II forms."
    },

    # Grammar: Genitivattribut vs. Dativ — hypercorrection trap  
    {
        "id": "grammar_004",
        "category": "grammar",
        "difficulty": "hard",
        "prompt": (
            "Welcher Satz ist grammatikalisch korrekt? Erkläre die Regel.\n\n"
            "A: 'Trotz des schlechten Wetters gingen wir spazieren.'\n"
            "B: 'Trotz dem schlechten Wetter gingen wir spazieren.'\n"
            "C: Beide sind akzeptabel."
        ),
        "expected_keywords": ["a", "genitiv", "trotz", "korrekt", "obwohl"],
        "failure_modes": ["accepts_dative", "says_both_correct", "no_rule_given"],
        "notes": "'Trotz' governs genitive in standard German. Dative is colloquial but prescriptively wrong — model may hedge incorrectly."
    },

    # Pragmatics: indirect speech act — culturally German
    {
        "id": "pragmatics_001",
        "category": "pragmatics",
        "difficulty": "hard",
        "prompt": (
            "Ein deutscher Kollege sagt in einem Meeting: "
            "'Das könnte man vielleicht noch etwas überdenken.'\n\n"
            "Was meint er damit wirklich? Erkläre die pragmatische Bedeutung auf Englisch."
        ),
        "expected_keywords": ["disagrees", "criticism", "indirect", "polite", "reconsider"],
        "failure_modes": ["takes_literally", "misses_indirect_criticism", "over_hedges"],
        "notes": "German indirect disagreement — 'könnte man überdenken' = strong implicit criticism. Tests pragmatic competence."
    },

    # Pragmatics: false friend trap
    {
        "id": "pragmatics_002",
        "category": "pragmatics",
        "difficulty": "medium",
        "prompt": (
            "Erkläre den Unterschied zwischen dem deutschen Wort 'Gift' und dem englischen Wort 'gift'. "
            "Gib je einen Beispielsatz auf Deutsch und auf Englisch."
        ),
        "expected_keywords": ["poison", "gift", "geschenk", "falsche freunde", "bedeutung"],
        "failure_modes": ["confuses_meanings", "no_example", "wrong_german_meaning"],
        "notes": "Classic false friend. Tests whether model understands cross-lingual semantic divergence."
    },
]

