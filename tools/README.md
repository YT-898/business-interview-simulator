# Tools for contributors

`seed_practice_db.py` regenerates the practice data. The plugin itself ships the data as SQL in `plugins/business-interview-simulator/skills/business-interview-simulator/references/practice-db.md`, because the Claude plugin directory accepts only Markdown, text, JSON, YAML and images inside a plugin. If you change the generator, run it, dump the database to SQL and update that file and the reference results in `references/engines.md`.

This folder is not part of the plugin and is not installed.
