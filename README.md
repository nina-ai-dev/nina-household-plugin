# nina-household-plugin: Nina in a home

A premises plugin for [Nina](https://github.com/nina-ai-dev/nina-live): installed on a home's machine, it makes her
the household's. It carries no code and no process: only rules, text and data.

- `charter/house.md`: who she is in a home (the house's slots of her core charter: intro, practical, caring,
  reports, languages, roles, cards).
- `domains/iface/home.llp`, `domains/shared/`: the home's abstract interface and map slots. A provider's device
  packages plug into them: Home Assistant today (`nina-ha-plugin`, `provides: home:`), as Google provides her Agenda.
- `principals.yaml`, `day.yaml`, `initiative.yaml`, `moods.yaml`: the household's people, day, initiative and what
  a mood means for its devices. Nina reads them as she learns each; until then her own defaults apply.

Which premises binds a machine is its config's `role:` (`house` here, `office` for the Office Worker plugin). Both can
be installed; the user chooses.

Design: nina-narratives `methodology/PREMISES-AND-ROLES.md` and `methodology/SKILLS-AND-PROVIDERS.md`.
