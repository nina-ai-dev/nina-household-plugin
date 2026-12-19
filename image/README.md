# The household's image

What she runs when the household plugin is installed: twenty members under one director. The home's (devices, air,
comfort, scenes, agenda, glow, routines, told), her own (timers, music, habits, temperament, escalate) and her
personality's (situations, commitments, attention, social, curiosity, self_model, persona).

It came here from nina-office-worker on 2026-12-19, byte for byte (that repository is now nina-personality-plugin, and ships her
personality's image alone). It is still named `office`, its director `office_director`, its fixtures `office-*`, and
its test map is a studio: those names change at a planned recertification, not before, since a renamed image is
another image.

- `domains/`: the composition, its units (copies: `domains/SOURCES.md` says from where) and the built image it ships
  (`domains/build/office.image.v-<hash>`, one of `domains/image.golden`'s lines). `domains/ontology` is a link to
  nina-narratives' beside this checkout, never a copy.
- `certify.sh`: its certification (the image against `image.golden`, the twelve cognition chapters, the radio and
  arrival scenarios), run by `.github/workflows/image.yml`. `scenarios/`, `contracts/`, `world/`: its fixtures.
- `scripts/build_paths.py`: the shipped build without a machine's paths.

When her ontology changes, this image is rebuilt and a line added to `domains/image.golden` (nina-live checks an
image's ontology units against her own and refuses another's).
