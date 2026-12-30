# MH Rise Qurious Predictor (Simplified Chinese Edition)

[简体中文](README.md) | **English**

Offline loadout and Qurious Crafting predictor for *Monster Hunter Rise: Sunbreak* (PC / Steam). It reads the random generator states stored in your character save, reproduces the game's own Qurious Crafting and talisman melding algorithms, predicts what comes next, and feeds those results into set search. The game does not need to be running, no mod is needed, and the save is only read, never written.

[Upstream project](https://github.com/Gustavo-Ragazzi/mhrise-qurious-predictor) · [MIT License](LICENSE) · Based on upstream v0.27.7

![Target armor augments](docs/screenshots/augment-selected-piece.jpg)

## About this edition

This repository is the Simplified Chinese edition of [Gustavo-Ragazzi/mhrise-qurious-predictor](https://github.com/Gustavo-Ragazzi/mhrise-qurious-predictor), based on upstream v0.27.7 (commit `4cd4ce5`).

This edition adds **i18n (internationalization) support**: interface text and program messages use the English source text as their key and are loaded through one translation layer. Language catalogs are one module per language under `qurious_predictor/locales/` (Simplified Chinese in `zh_cn.py`) and are discovered at startup. The interface language follows the Windows display language by default, regional variants normalize to their base language, missing translations fall back to English, and the interface language and game data language are set separately. There are 2 **interface languages**: Simplified Chinese and English. The 14 **data languages** come from the game text languages in your installation: English, 日本語, 简体中文, 繁體中文, 한국어, Deutsch, Français, Italiano, Español, Español (Latinoamérica), Português (Brasil), Русский, Polski, العربية. This edition translates the interface, documentation and skill value supplements, and ships a complete Simplified Chinese catalog. The prediction, melding and set-search algorithms are unchanged from upstream.

## Features

The main window has five tabs: **Predictions**, **My equipment**, **Set builder**, **Skills** and **Weapons**. The armor list covers every master-rank piece that can take Qurious Crafting. It can be filtered by name or skill, part and rarity, with a **Crafted only** option.

### Predictions

#### Target armor augments

For any qurious-capable armor piece (master rank, crafted or not) and each of the four options (Augment, Augment: Stability, Augment: Skills+ and Augment: Slots+), it predicts successive augment results, with a configurable number of rolls. Filters cover a minimum skill level (combined with AND / OR), minimum slots, minimum defense, no skill loss and no negative resistance. Matching results appear as they are found and show the defense change, the resulting slots, the five resistances and the skills gained or lost.

#### Target condition augments

This mode targets conditions instead: it scans every armor piece and all four augment options at once and lists the closest results, fewest rolls first, so you can compare which piece and option can reach a wanted skill most easily. Here a wanted skill must be added by the augment itself. A piece with no match reports how far it was searched.

![Target condition augments](docs/screenshots/augment-search-all.jpg)

#### Augment result ranking

Ranks the augments of every armor piece and option with weighted skill presets: each option simulates its next N rolls and the best result takes part in the ranking. Built-in presets target endgame builds of all 14 weapon types: All skills (Blademaster + Gunner), Blademaster, Gunner, Blademaster, no element and Gunner, no element. Skill weights follow how hard a skill is to obtain; slots are scored by level and upgrade. Presets can be created, cloned, renamed, deleted, imported and exported. The ranking can be filtered by part, rarity, option, minimum score and skill conditions, and sorted by Score (the best piece after the augment) or Gain (what the augment adds or removes).

![Augment result ranking](docs/screenshots/augment-ranking.jpg)

#### Talismans

Predicts the next talismans of all 10 melding methods (Melding—Reflecting Pool, Haze, Moonbow, Aurora, Anima, Rebirth, Reincarnation, Wisp of Mystery, and Qurious Melding—Vigor and Cyclus), up to 100,000,000 talismans (20 million take a few seconds). You can filter by two skills (any skill or a minimum level) and by minimum slots. Each talisman shows:

- **Score** and **Rank**: skills and slots scored with the same weighting presets as the augment ranking, and the talisman's place among all simulated talismans;
- **Perfection**: its skill levels and slots as a percentage of the best talisman the method can make with the same skills, with separate bars for skill 1, skill 2 and slots;
- **Notes**: *missed* when the picked skill misses and skill 1 becomes a random skill; *?* when the second skill of Qurious Melding—Cyclus depends on an unsaved generator; and a note that the second skill of Aurora or Cyclus can change depending on other methods melded earlier in the same game session. The prediction is exact right after loading the save.

Results can be sorted by talisman number, rank, score or perfection, with the top 1,000 rows shown for each sort. Every method has its own sequence in the save, and only that method advances it.

![Talismans](docs/screenshots/talisman-prediction.jpg)

### My equipment

#### Inventory

Scores every armor piece in your item box (low, high and master rank, with its qurious augments applied: defense, resistances, slots and skills) and every talisman with a ranking preset. Armor gets an overall rank and a part rank; talismans get a rank and a perfection percentage against the best talisman any method can make with the same skills, with the best method named. Filter by armor/talisman view, part, name or skill, or show **Qurious only** armor.

![Inventory](docs/screenshots/armor-box.jpg)

#### My Loadouts

Lists the loadouts in your save (what you wear now and every My Set), showing the weapon, armor pieces, decorations, talisman, skills and score, and marking each piece's Qurious Crafting changes. You can send a loadout's skills and weapon slots to the Set builder to search again, or share its skills.

![My Loadouts](docs/screenshots/loadouts.jpg)

#### Export

Exports talismans and qurious armor as wiki-db import lines (the same `ExportedTalismans.txt` and `ExportedQuriousArmors.txt` that MHRiseExporter writes), or exports talismans, all armor and decorations as CSV or JSON.

### Set builder

A skill simulator like the one on mhrise.wiki-db.com, with future Qurious Crafting and talismans included. Enter the skills and levels you want, choose a weapon (any of the 14 weapon types and a specific weapon from your installation, using its decoration slots; or set the slots manually) and armor ranks, and it searches for sets that satisfy every skill, fewest rolls first. Equipment sources include:

- **My armor / My talismans**: armor in your item box (with its existing qurious augments) and your talismans;
- **Game armor**: armor you have not crafted yet;
- **Saved sets' pieces**: armor and talismans planned by saved sets (tagged *planned*), used as they will be once made;
- **Future qurious augments**: the next N rolls of every option on every qurious-capable piece, on brand-new copies;
- **Future talismans**: the next N talismans of Qurious Melding—Vigor and Qurious Melding—Cyclus, with any skill they can pick;
- **Decorations**: all decorations, or only the ones you own (counted from your box and already slotted).

N has no limit (the search runs in Rust; very large values take longer). Search can exclude specific pieces (**Exclude piece**) or every piece, talisman and decoration with a skill (**Avoid skill**). The number of results and the time limit can be set; progress is shown while searching and the search can be stopped. Sets are listed fewest rolls first (ties: highest defense or preset score), with the augments each set keeps and the **what to do** steps (pieces to craft, which augment to keep on which piece and which talisman to keep).

Rolls are counted per sequence: pieces with the same cost and option share a sequence, and augments #3 and #7 of a sequence cost 7 rolls in total, not 10. How far an augment moves the sequence depends on what it rolls and sometimes on the piece, so two pieces of one sequence combine only when the second piece's augment still comes after the first piece's. The app checks this against the save.

![Set builder](docs/screenshots/set-builder.jpg)

![Set builder with the next 10000 qurious augments and 10000 talismans](docs/screenshots/set-builder-future.jpg)

#### Saved sets & planner

Sets saved from Set builder results are kept across sessions, and a plan (roadmap) can be generated from the current save. The planner:

- lists, per sequence, the path to every wanted armor piece with the roll count, order and augment to keep at each step; lists, per Qurious Melding sequence, how many talismans to meld, which skill to pick and which talisman to keep; and lists the pieces to craft;
- totals the rolls and the rolls per option, and the cost: zenny, Amber Essence points, melding points and talismans used by Cyclus, with how many of each Amber Essence or melding material would pay for it;
- prefers brand-new copies, so pieces you already use are never modified;
- after melding or augmenting in game and the save is written, checks progress against the current save: completed steps are marked *done*, the next step shows how many rolls are left, and sequences off the route are flagged;
- when the rolls before a wanted augment should go on another piece, shows a separate card with the pieces that can take them and what their last throwaway roll gives, so you can pick the piece you will actually use and follow its progress;
- lists the rolls each saved set currently needs, highlighted when that differs from when it was saved; when a set alone would need more rolls, counts along the roadmap of the other saved sets.

Plans are kept across sessions. A new roll never breaks an existing roadmap: it either comes after the roadmap (*after plan*) or is equivalent to one of the roadmap's augments (*in plan*, same sequence and same result, only on another piece). Pieces planned by saved sets follow the same roadmap when the Set builder uses them.

#### Share skills

Skill requirements can be shared as text: **Export skills** / **Share skills** outputs the chosen skills, levels and weapon slots (and the set's original name), and **Import skills** restores them and selects the matching weapon automatically, even across name languages. Sharing includes only skill requirements and weapon slots, never equipment or save data.

### Skills

Lists all 147 equipment skills with their descriptions and per-level effects, searchable by name or effect. Text follows the selected data language with English as the fallback, and comes from your installed game (including Sunbreak updates). For skills whose in-game text omits numbers, **Values** callouts add researched bonuses, durations and weapon/scroll differences, with a source link on each supplemented card (available in English, Portuguese and Simplified Chinese); **Missing / partial values** filters the entries whose numbers still need verification. Available decorations are shown on each skill card with the game's jewel icons; hover shows the jewel name, required slot level and skill points. This tab does not need a save.

![Skills](docs/screenshots/skills.jpg)

### Weapons

A save-independent reference for all 14 weapon types: browse upgrade trees, search by name, filter by element/status and rarity, or show only fully upgraded entries. The sortable table shows attack, affinity (including chaotic weapons), defense, element, decoration and Rampage slots, sharpness, and forge/upgrade prices. Details include recipes and materials, descriptions, Rampage skills, melodies, phials, shelling, kinsect level, bow charge levels and coatings, or bowgun ammunition and handling, as applicable. Sharpness is shown at the selected Handicraft level (Base to Lv5, on the game's 400-unit scale); **Max slot sharpness bonus** is on by default and applies the automatic sharpness increase from the weapon's Anomaly Slot expansion bonuses, while attack and element remain base values. Weapon data and icons come from your installed game (including Sunbreak), with layouts following mhrice.

### Interface and data language

The interface is available in two languages, Simplified Chinese and English. It follows the Windows display language at startup (Simplified Chinese on Chinese systems, English elsewhere, with regional variants normalized to the same language). The language menu in the top bar switches the **interface language** (follow the system or pick a language) and the **data language** (the in-game names for armor, skills, talismans and more) separately. Interface text and program messages come from an extensible translation catalog, and missing keys fall back to English. The 14 data languages are the game's text languages from your installation: English, 日本語, 简体中文, 繁體中文, 한국어, Deutsch, Français, Italiano, Español, Español (Latinoamérica), Português (Brasil), Русский, Polski, العربية.

## How it works

The game decides augments and talisman melds with pseudo-random generators: every augment cost and option and every melding method has its own generator state in the save (`FacilityDataManager.RandomSeedManual`). This tool decrypts the save, reads those states and reproduces the game's result generation, so predictions do not need the game to be running and no injection or mod is involved.

- **Qurious Crafting**: `qurious_predictor/engine.py` is the Python reference implementation; searches use its Rust port (`native/core`, loaded through PyO3), using every CPU core and simulating several million rolls per second.
- **Talismans**: reproduces the melding lottery for all 10 methods; filtering, scoring and sorting also run in Rust, at about 5 million talismans per second.
- **Set builder**: an exact branch-and-bound search adapted from mhrise-set-builder, raising the roll budget step by step and placing decorations exactly on each complete set.
- **Game data**: augment tables (weights, costs, values), skills, weapons and icons are read from your game installation and cached. No game data is distributed with this tool.

The game executable is packed, so the algorithm was reconstructed black-box by calling the game's own functions through REFramework from known generator states. See [docs/RESEARCH.md](docs/RESEARCH.md) and the scripts in [tools/probes](tools/probes).

## Accuracy

Validated against in-game recordings (`tests/test_validation.py`, `tests/test_melding.py`):

- **Qurious Crafting**: 80,000 `createResult` calls from 20,000 random generator states, covering all four options: 80,000/80,000 identical. 160 calls traced in game (including the inner lottery functions): 160/160 identical. 3 × 458 consecutive rolls exported by the "Qurious Preview and Export as csv" mod: 1,374/1,374 identical. 5 real augments done in game: 5/5 identical.
- **Talismans**: about 5,500 talismans were checked during the research, 1,960 of them kept as test data, plus 6 talismans from real Qurious Melding—Vigor melds. Every talisman matches for all 10 methods. The one exception is Qurious Melding—Cyclus when its second skill falls back to an unsaved generator (about 1 in 100, flagged by the interface).
- **Known gap**: every recording used augments with cost 10. The generators for costs 12–20 follow the game's enum layout (`CustomBuildup_01_01` … `CustomBuildup_06_04`) but have not been confirmed in game yet.

## Credits

This project is based on [Gustavo-Ragazzi/mhrise-qurious-predictor](https://github.com/Gustavo-Ragazzi/mhrise-qurious-predictor); thanks to its author and contributors. The upstream credits also apply:

- Save decryption and PAK/RSZ readers: [mhrise-exporter](https://github.com/Gustavo-Ragazzi/mhrise-exporter), which ports [jinghaihan/mhrise-save-converter](https://github.com/jinghaihan/mhrise-save-converter) (MIT) and [wwylele/mhrice](https://github.com/wwylele/mhrice) (MIT/Apache-2.0); icon formats and the skill icon location also come from mhrice.
- RSZ type layouts: [kvasszn/ree-save-editor](https://github.com/kvasszn/ree-save-editor) and [alphazolam/RE_RSZ](https://github.com/alphazolam/RE_RSZ) (melding tables of the final game version).
- [REFramework](https://github.com/praydog/REFramework), used for the research probes.
- The set search, weapon layouts and armor upgrade tables follow [Gustavo-Ragazzi/mhrise-set-builder](https://github.com/Gustavo-Ragazzi/mhrise-set-builder).
- [PyO3](https://pyo3.rs), [maturin](https://www.maturin.rs) and [rayon](https://github.com/rayon-rs/rayon) (MIT/Apache-2.0), used by the Rust engine.
- The "Qurious Preview and Export as csv" REFramework mod (Nexus Mods), used as ground truth.
- Armor rarity colors and decoration jewel icons follow the presentation on mhdatalab.
- Simplified Chinese interface, documentation and skill value translation, the i18n framework and its catalogs: added by this edition, based on upstream v0.27.7.

## License

MIT, see [LICENSE](LICENSE). The original project is copyright its authors and contributors; additions and modifications in this edition are also released under the MIT License. When redistributing (including packaged executables), keep [LICENSE](LICENSE) and all copyright notices. Monster Hunter Rise © CAPCOM. This is an unofficial fan tool; no game data is distributed, and everything is read from your own installation.
