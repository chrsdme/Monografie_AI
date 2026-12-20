## B.9. Fisa de configurare pentru primul repo

| Element | Codex CLI | Claude Code |
|---|---|---|
| Reguli de proiect | `AGENTS.md` | `CLAUDE.md` sau `AGENTS.md` in conditiile din 6.9 |
| Configurare de proiect | `.codex/config.toml` pentru un proiect de incredere | `.claude/settings.json` |
| Skill de proiect | `.agents/skills/check-docs/SKILL.md` | `.claude/skills/check-docs/SKILL.md` |
| Agent de proiect | Definitie TOML in `.codex/agents/` | Markdown cu frontmatter in `.claude/agents/` |
| Pluginuri | `/plugins` in sesiune | `/plugin` in sesiune |

In shell, `git status --short` si `git diff` observa repository-ul indiferent de client. In sesiune, Codex documenteaza `/status` si `/permissions`, iar Claude Code documenteaza `/help`, `/permissions`, `/diff` si `/resume`. Verifica lista oferita de clientul tau inainte sa folosesti o comanda dintr-o fisa externa. Comenzile din aplicatia desktop ChatGPT au o referinta separata de CLI [S121, S122, S123, S124, S125, S126, S162, S163].

Un skill original pentru exercitiu poate incepe asa. Salveaza-l sub calea clientului tau si probeaza-l dupa reincarcarea configuratiei.

```markdown
---
name: check-docs
description: Check the runbook link in the lab README and report the result.
---

Read README.md and docs/runbook.md.
Run the lab check command and report its exit code.
Return the observed link target and any mismatch.
Leave project files unchanged.
```

Acopera trei campuri intr-o definitie de agent: ce primeste, ce unelte pot rula sub politica aplicata si ce rezultat trebuie sa predea. Incepe cu un rol de citire si aprobare pentru efecte. Tine secretele in mecanismul de autentificare al clientului, iar setarile personale in aria locala documentata.

