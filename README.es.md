# harness-forge

[English](README.md) · **Español**

Un **ADN** compartido y **packs** por tipo de proyecto que dejan listo el harness de un proyecto
nuevo en minutos: cómo investigar, decidir, recortar alcance, verificar y aprender, más las reglas
del dominio. Se distribuye como marketplace de plugins de Claude Code; los skills siguen el formato
abierto SKILL.md, así que Codex, Cursor y otras herramientas también los leen.

| Plugin | Qué le da a un proyecto |
|---|---|
| [`dna`](dna/) | [Principios](dna/PRINCIPLES.md), `/dna:discover`, `/dna:decide`, `/dna:scope`, `/dna:verify`, `/dna:retro` y un agente `reviewer` independiente |
| [`hackathon`](packs/hackathon/) | `/hackathon:kickoff`, `/hackathon:ideate`, `/hackathon:checkpoint`, `/hackathon:pitch` y un agente `judge` que califica con la rúbrica del propio evento |
| [`video`](packs/video/) | `/video:kickoff`, `/video:reference`, `/video:storyboard`, `/video:qa`, un agente `viewer` y un probe que mide cualquier video |

Lo siguiente: el forge (el "papá"), que crea packs nuevos y convierte las
retros de los proyectos en mejoras revisadas. Ver [docs/design.md](docs/design.md).

## Instalar

En Claude Code:

```
/plugin marketplace add santig005/harness-forge
/plugin install hackathon@harness-forge
```

Al instalar un pack se instala también `dna`, del que depende. Para el pack de video, usa
`video@harness-forge`.

## Una hackathon en la práctica

El evento arranca a las 9:00. Creas una carpeta vacía, abres Claude Code ahí y corres:

```
/hackathon:kickoff . https://<reglas> https://<página de evaluación> ./slides-kickoff.pdf
```

Al terminar, el repo tiene los deadlines, las reglas citadas textualmente, la rúbrica, un plan con
checkpoints y un `AGENTS.md` corto que lee el agente de cada integrante. La meta es que tome entre 10
y 15 minutos; el ensayo cronometrado sigue pendiente en el [roadmap](docs/design.md#roadmap).
Después `/hackathon:ideate`, construir, `/hackathon:checkpoint` en cada checkpoint,
`/hackathon:pitch` y `/dna:retro` al terminar.

### Qué escribe un kickoff

**Ejemplo, no es un evento real.** Inventamos una hackathon de 24 horas y su equipo de dos personas, y
seguimos a mano los pasos del skill de kickoff sobre sus páginas de reglas y evaluación. Estos son
fragmentos de tres de los diez archivos que salieron (el repo generado queda en inglés por defecto):

`EVENT.md`, datos con su fuente:

| When | What | Source |
|---|---|---|
| Wed 23 Dec 17:00 | Demo video upload, **one hour before the freeze** | rules §1 |
| Wed 23 Dec 18:00 | **Code freeze** | rules §1 |

| Rule | Verbatim text | Source |
|---|---|---|
| Pre-built policy | "All project code must be written after the opening. Public libraries and frameworks are allowed." | rules §2 |

`PLAN.md`, checkpoints calculados hacia atrás desde los deadlines sobre las horas en que abre la sede:

| When | Checkpoint | Owner | Done |
|---|---|---|---|
| Tue 19:30 | Decision made, scope written, environment running for everyone | Dev A | |
| Tue 23:00 | Skeleton: core flow verified end to end | Dev A | |
| Wed 14:15 | **Feature freeze**: only fixes, polish and deliverables from here | Dev B | |
| Wed 16:30 | Demo recorded (upload closes 17:00), deliverables drafted, pitch rehearsed once | Dev B | |
| Wed 18:00 | **Code freeze**: everything on the remote main branch | Dev A | |

`AGENTS.md`, tres de sus diez reglas duras (el archivo tiene 38 líneas):

```markdown
1. **Code freeze: Wed 23 Dec 2026, 18:00 UTC-5.** Nothing is pushed after it. Demo video: 17:00. Submission form: 18:30.
7. **Only code written after the opening** (rules §2). Public libraries are fine; no code from older projects.
9. **Log every AI tool and prompt** in `AI_USAGE.md` and `prompts/` as you go (rules §3).
```

Cada dato apunta a su fuente, y lo que las reglas no responden (aquí, si un equipo puede ganar los dos
premios) va a una lista de preguntas para los organizadores en vez de adivinarse.

**Eventos de "nada prearmado":** el pack solo escribe archivos de proceso, nunca código del
producto; el kickoff cita la política del evento y genera menos cuando es estricta o ambigua.
Mantén este repo público y declara su uso en la entrega.

## Contribuir

Cada regla cita el hecho del que salió, los archivos para agentes se mantienen cortos y las
lecciones entran por [`lessons/`](lessons/) como pull requests revisados. Ver [AGENTS.md](AGENTS.md).

`python scripts/check.py` corre las mismas revisiones que el CI: manifests, frontmatter de los skills, y
las rutas y comandos que menciona la documentación. Solo necesita Python 3.9 o superior.

## Licencia

[MIT](LICENSE)
