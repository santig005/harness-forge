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
/plugin marketplace add <este repo: ruta local o owner/repo en GitHub>
/plugin install dna@harness-forge
/plugin install hackathon@harness-forge
```

## Una hackathon en la práctica

El evento arranca a las 9:00. Creas una carpeta vacía, abres Claude Code ahí y corres:

```
/hackathon:kickoff . https://<reglas> https://<página de evaluación> ./slides-kickoff.pdf
```

Unos quince minutos después el repo tiene los deadlines, las reglas citadas textualmente, la
rúbrica, un plan con checkpoints y un `AGENTS.md` corto que lee el agente de cada integrante.
Después `/hackathon:ideate`, construir, `/hackathon:checkpoint` en cada checkpoint,
`/hackathon:pitch` y `/dna:retro` al terminar.

**Eventos de "nada prearmado":** el pack solo escribe archivos de proceso, nunca código del
producto; el kickoff cita la política del evento y genera menos cuando es estricta o ambigua.
Mantén este repo público y declara su uso en la entrega.

## Contribuir

Cada regla cita el hecho del que salió, los archivos para agentes se mantienen cortos y las
lecciones entran por [`lessons/`](lessons/) como pull requests revisados. Ver [AGENTS.md](AGENTS.md).
