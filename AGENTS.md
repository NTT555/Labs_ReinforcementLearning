# Project Rules: Reinforcement Learning Labs

## 0. Scope & Lab Independence
- Treat each `labs/labXX/` as an independent assignment. Identify the active lab from the user's request or the notebook being edited before making changes.
- Apply these common workspace conventions to the active lab only. Its own `docs/` defines its algorithms, environments, experiments, and deliverables; do not carry requirements or hyperparameters over from another lab.
- Keep lab-specific code, results, plots, and checkpoints inside the active lab. Do not import from another lab or require its notebook, trained models, outputs, or prior execution. Shared `src/` utilities and root `docs/` references remain available.
- Do not implement, run, or modify other labs unless the user requests work on them. Preserve unrelated changes made by other team members.
- Reuse shared utilities without changing them for lab-specific behavior. If a shared utility must change, preserve existing callers and check the affected shared behavior; do not rewrite or retrain other labs to finish the active lab.

## 1. Workflow & Core Principles
- Follow the Vibe Coding Core Loop within the active lab: Describe -> Generate -> Review -> Run -> Test -> Refactor -> Commit (when Git is available; include only task-related changes).
- Make small, atomic changes. Never rewrite unrelated files.
- Always read the lab instructions and reference materials in `labs/labXX/docs/` BEFORE writing any code.
- Refer to the root `docs/` folder for general course textbooks, slides, and mathematical formulas when needed.

## 2. Architecture & Code Standards
- All experiments and explanations must be in Jupyter Notebooks (`labs/labXX/labXX.ipynb`).
- General utilities (seeding, logging, plotting) belong in `src/utils.py` and `src/plotting.py`. Reuse them instead of duplicating them in notebooks. Lab-specific algorithms and helpers stay in that lab's notebook; similar code in separate assignments does not require a shared abstraction.
- Reuse an existing shared utility when it fits the task; importing or using every shared utility is not required.
- Write concise comments or docstrings only when they add verified information that the code does not make clear, such as purpose, assumptions, or reasons for a choice. Do not claim correctness, performance, convergence, or successful validation without evidence. Put teaching explanations in notebook Markdown cells.
- When changing code, update or remove comments that no longer match it. Verify existing comments against the implementation and the active lab's instructions before relying on them.
- Always call `set_seed()` from `src/utils.py` in the first code cell of every notebook for reproducibility.
- `set_seed()` does not seed Gymnasium environments. After creating each environment, use `env.reset(seed=seed)` with the experiment seed; also call `env.action_space.seed(seed)` when sampling actions with `env.action_space.sample()`.
- Seed each environment once at initialization. For subsequent episodes, use `env.reset()` without a seed unless the experiment explicitly requires repeating the same initial state.
- Use these sections in the active notebook; add subsections for its own exercises and adapt the training section for sampling or planning when appropriate:
  1. Setup & Seed
  2. Environment Setup
  3. Algorithm Implementation
  4. Training Loop
  5. Evaluation & Visualization (save plots to `outputs/`)

## 3. Environment & Dependencies
- Python environment managed via Anaconda.
- Core libraries: `numpy`, `gymnasium`, `matplotlib`, `torch` (when Deep RL is required).
- Root `requirements.txt` contains shared dependencies. If a lab needs additional packages, record them in `labs/labXX/requirements.txt` and install them only for that lab; do not add them to every lab's requirements. Use a separate Conda environment when lab dependency versions conflict.
- Use a separate notebook kernel for each lab and run it with the lab directory as its working directory. Do not depend on variables or kernel state from another notebook. IDE choice must not require machine-specific absolute paths in project files.

## 4. Completion Criteria
- Restart the active lab's kernel and run all its notebook cells successfully, without relying on state from previous runs or another lab. Do not run all lab notebooks as a completion requirement.
- Include the results required by the lab instructions and explain the findings.
- Save plots to the lab's `outputs/` directory (`labs/labXX/outputs/`).

## 5. Rules Across IDEs
- This root `AGENTS.md` is the single source of project rules. IDE-specific instruction files should point here instead of duplicating rules or adding requirements to all labs.
- Open the workspace root in the IDE so its instruction files are discoverable, and name the active lab in the prompt. If only a lab folder is open or the tool does not load project instructions, explicitly attach/read `../../AGENTS.md` before working.
- When updating the root `AI_USAGE.md`, change only the active lab's entry and preserve other members' entries.

## 6. Branches & Review
- Before editing, create or switch to a task branch, such as `lab02/q-learning` or `docs/update-rules`. Do not commit or push directly to `main`.
- Push changes only to the task branch and open a Pull Request targeting `main`. Include the change's purpose, validation performed, and any remaining limitations.
- Another project member must review and approve the Pull Request before it is merged. Agents must not approve their own changes or merge the Pull Request without an explicit instruction from the maintainer after review.
- Do not force-push to `main` or bypass branch protection. These file-based rules guide contributors and agents; enforcement against direct pushes also requires GitHub branch protection or an active ruleset.

## 7. Commit Standards
- Use `<type>: <short description>` for commit messages. Use `feat`, `fix`, `docs`, `refactor`, `test`, or `chore`; name the affected lab when relevant, for example `feat: implement Q-learning for lab02` or `docs: update AI usage log`.
- Keep each commit focused on one independent change, including the related code, callers, and checks needed to make it complete. Exclude unrelated files and other members' work.
- Before committing code, run and check the affected behavior within the active lab. For documentation-only changes, review the content and diff; notebook execution is not required. If execution is blocked by missing dependencies or resources, record what remains unverified and why in the commit body; do not claim checks passed or the lab is complete.
- Review the staged file list and diff before committing, including notebook outputs. Do not commit `.env`, tokens, passwords, private keys, or other secrets. Use `.gitignore` for local environment files, caches, and unnecessary large outputs. Create `.env.example` only when environment variables are actually used, and include placeholders only.
- Keep required course materials and lab assignment PDFs tracked even if they are large. Do not ignore all large files indiscriminately. Adding an already tracked file to `.gitignore` does not stop Git tracking it; review tracked files separately.
