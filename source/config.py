"""Site configuration. To make a guide for another course, copy this folder,
change SITE and PARTS, and write new topic files in content/<lang>/."""

SITE = {
    "brand": "Metrics<em>.</em>guide",
    "brand_text": "Metrics.guide",
    "tagline": "software metrics, simply",
    "title": "Software Metrics: a study guide",
    "book_title": "An Introduction to Software Metrics",
    "book_sub": "Study notes",
    "book_file": "An-Introduction-to-Software-Metrics.pdf",
    "sheet_file": "Software-Metrics-Cheat-Sheet.pdf",
    "author": "Ahmed Abu Alrob",
    "course": "SWE 539 Software Metrics",
    "instructor": "Dr. Mohammad Alshayeb",
    "university": "King Fahd University of Petroleum and Minerals (KFUPM)",
    "year": "2026",
}

# Languages: add "ar" here (and content/ar/, data/ar/) to publish an Arabic edition under /ar/.
LANGS = {
    "en": {"dir": "ltr", "prefix": "", "name": "English"},
    # "ar": {"dir": "rtl", "prefix": "ar/", "name": "العربية"},
}

STRINGS = {
    "en": {
        "search": "Search topics and terms…",
        "searchLabel": "Search the guide",
        "theme": "Switch light or dark",
        "menu": "Open topics",
        "home": "Home", "glossary": "Glossary", "formulas": "Formulas", "practice": "Practice",
        "flashcards": "Flashcards", "book": "Book (PDF)", "sheet": "Cheat sheet (PDF)", "about": "About",
        "part": "Part", "prev": "Previous", "next": "Next",
        "quick": "Quick revision", "full": "Full guide", "depth": "Reading depth",
        "read": "min read", "difficulty": "difficulty", "onPage": "On this page",
        "credit": "Based on the course <b>{course}</b> taught by <b>{instructor}</b> at {university}. Prepared by {author}.",
        "free": "A free guide to software metrics",
        "more": "More", "right": "Correct.", "wrong": "Not quite.",
        "noHits": "No match for “%s”.",
        "k_topic": "TOPIC", "k_section": "SECTION", "k_term": "TERM", "k_page": "PAGE",
        "showAll": "Show all answers", "hideAll": "Hide all answers",
    },
}

PARTS = [
    ("1", "Foundations", "What measurement is, how to do it properly, and how to study software with it.", "M", [
        ("what-is-measurement", "What measurement is"),
        ("measurement-theory", "Representation and models"),
        ("scales", "Scales and meaningfulness"),
        ("gqm", "Classifying measures and GQM"),
        ("empirical-studies", "Empirical studies"),
    ]),
    ("2", "Measuring code and design", "Size, functionality, structure and complexity of programs.", "V(g)", [
        ("size", "Size and lines of code"),
        ("function-points", "Function points"),
        ("structure", "Structure"),
        ("cyclomatic-complexity", "Cyclomatic complexity"),
        ("halstead-information-flow", "Halstead, information flow and MI"),
    ]),
    ("3", "Object-oriented metrics", "Classes and packages: inheritance, coupling, cohesion and stability.", "OO", [
        ("wmc-inheritance", "WMC and inheritance metrics"),
        ("coupling", "Coupling metrics"),
        ("cohesion", "Cohesion metrics"),
        ("package-metrics", "Package metrics"),
        ("class-stability", "Class stability"),
    ]),
    ("4", "Quality", "External attributes: quality models, defects, usability, maintainability and testing.", "Q", [
        ("quality-models", "Quality models and ISO 25010"),
        ("defects-usability-maintainability", "Defects, usability and maintainability"),
        ("test-metrics", "Test metrics"),
    ]),
    ("5", "Using metrics", "Smells, refactoring, building and validating metrics, collecting data, and LLMs.", "→", [
        ("code-smells", "Code smells and refactoring"),
        ("refactorings", "Refactoring catalogue"),
        ("detecting-smells", "Detecting smells with metrics"),
        ("validating-metrics", "Validating a metric"),
        ("proposing-a-metric", "Proposing a metric"),
        ("data-collection", "Data collection"),
        ("metrics-and-llms", "Metrics and LLMs"),
    ]),
]

PAGES = [  # shared pages: (slug, title key)
    ("index", "home"), ("glossary", "glossary"), ("formulas", "formulas"),
    ("practice", "practice"), ("flashcards", "flashcards"), ("about", "about"),
]
