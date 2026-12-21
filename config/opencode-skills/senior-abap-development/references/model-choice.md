# ABAP model choice

Moved from `SKILL.md` §3. Read when choosing between the models below.

- **Classic report** — requested SE38/SA38 reports, batch tasks, operational lists, classic systems/packages. Selection screen, ABAP SQL, presentation suited to the need.
- **SALV** — prefer `CL_SALV_TABLE` for read-only tabular display when its functions suffice. **ALV Grid** only when editing/interaction justifies it; verify release support and keep data selection/processing separate from presentation.
- **Classes and function modules** — classes own cohesive OO logic and testable services. Use or create FMs for existing integration contracts, RFC/update-task behavior, function groups, or a stated user need; verify signature and processing type.
- **Enhancements** — prefer released BAdIs, enhancement spots, explicit extension points. Implicit enhancements only when no supported point exists, with the exact location, upgrade risk and ownership verified.
- **Clean Core / ABAP Cloud** — use released APIs and the supported extension model. Check language version, API state and ATC evidence. State explicitly when a classic requirement conflicts with cloud restrictions.
- **CDS and RAP** — for transactional business objects and service-backed applications when they fit the requirement and release. Design persistence, CDS model, behavior, authorization, service exposure and tests as one stack. Do not introduce RAP merely to modernize a standalone report.

Class-based methods are the first choice for new logic. `FORM`/`PERFORM` is a
documented fallback, not a default: use it when maintaining existing procedural code,
when the target convention or a framework requires a subroutine-style routine, when
the live toolchain cannot create a class-based include, or when a proven
compatibility/performance constraint leaves no equivalent. Record the reason with the
object. Do not launch an unrelated refactor.

Clean Core Level is the **lowest level used inside the extension** (A released/stable,
B wrapper/adapter, C internal/unreleased, D modification or `noAPI` debt). Level D
must be remediated or escalated immediately; a mixed usage is never simply "clean".

For concrete released replacements (`CL_ABAP_AUTHORIZATION`, `cl_abap_context_info`,
`cl_system_uuid`, `cl_numberrange_runtime`, `I_*` CDS views, and classic statement
alternatives), read [released-alternatives.md](released-alternatives.md).
