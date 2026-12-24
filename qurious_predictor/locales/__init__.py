"""Interface language catalogs.

One module per language, discovered by ``qurious_predictor.i18n``:

    CODE = "xx-yy"          # language tag, file name lower-case with underscores
    NAME = "..."            # the language's own name, shown in the interface
    MESSAGES = {            # English source text -> translation
        "...": "...",
    }

English is the source language and needs no module.
"""
