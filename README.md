# Practice notebooks for the Claude Certified Architect – Professional exam

These Python notebooks go with a study guide for the Claude Certified Architect – Professional exam (CCAR-P), Anthropic's certification for people who design and run systems built on Claude. Each notebook belongs to one lesson of the guide. It gives you a situation, asks you to predict a result, then runs a short example so you can check your reasoning.

The exercises run on your own computer with saved results. They need no account, API key or cloud service. Each notebook also has a section with real code for the Claude API and the Claude Agent SDK. If you want that section to call Claude, [add your own API key](#call-claude-yourself).

## Notebooks

### Module 0: Orientation

| Lesson | What you practice | Read, watch or listen |
| --- | --- | --- |
| [0.1 · Professional Is Not a Harder Foundations Exam](notebooks/lesson-0.1-professional-is-not-a-harder-foundations-exam.ipynb) | See what the Professional exam adds to the Foundations exam, check what you already know and set a pace for each question. | [Article](https://rickhigh.substack.com/p/anthropic-claude-certified-architect) · [Video](https://youtu.be/sgqCb1lvHXw) · [Podcast](https://rickhigh.substack.com/p/module-0-lesson-1-anthropic-claude) |
| [0.2 · Seventy Items, Sixty Scored, One Scaled Score](notebooks/lesson-0.2-seventy-items-sixty-scored-one-scaled-score.ipynb) | Read a score report, see why strong subject results do not change a failing total, and plan 120 minutes for 70 questions. | [Article](https://rickhigh.substack.com/p/anthropic-claude-certified-architect-21c) · [Video](https://rickhigh.substack.com/p/the-720-myth-anthropic-claude-certified) · [Podcast](https://rickhigh.substack.com/p/module-0-lesson-2-anthropic-certified) |
| [0.3 · Study by Weight, Not by Comfort](notebooks/lesson-0.3-study-by-weight-not-by-comfort.ipynb) | Rate yourself on the 39 exam objectives and turn the ratings into a study schedule. | [Article](https://rickhigh.substack.com/p/lesson-03-study-by-weight-not-by-ab4) · [Video](https://rickhigh.substack.com/p/study-by-weight-not-by-comfort-ccar) · [Podcast](https://rickhigh.substack.com/p/lesson-03-study-by-weight-not-by) |

### Module 1: Domain 1, Solution Design and Architecture

| Lesson | What you practice | Read, watch or listen |
| --- | --- | --- |
| [1.1 · Task Delegation Between Claude and Humans](notebooks/lesson-1.1-task-delegation-between-claude-and-humans.ipynb) | Decide which claims-processing steps Claude can do alone, which need human review and who may send a denial. | [Article](https://rickhigh.substack.com/p/lesson-11-task-delegation-between) · [Video](https://rickhigh.substack.com/p/task-delegation-between-claude-and) · [Podcast](https://rickhigh.substack.com/p/lesson-11-who-takes-the-fall-for) |
| [1.2 · End-to-End Architecture Evaluation](notebooks/lesson-1.2-end-to-end-architecture-evaluation.ipynb) | Compare capacity limits in one unit, find the component that fails first, and trace where private tenant data can leak. | [Article](https://rickhigh.substack.com/p/lesson-12-end-to-end-architecture) · [Video](https://rickhigh.substack.com/p/end-to-end-architecture-evaluation) · [Podcast](https://rickhigh.substack.com/p/lesson-12-invisible-failure-points) |
| [1.3 · Architectural Pattern Selection](notebooks/lesson-1.3-architectural-pattern-selection.ipynb) | Choose between a workflow, an agent, a single Claude call and Skills, and keep required checks in code. | [Article](https://rickhigh.substack.com/p/lesson-13-architectural-pattern-selection) · [Video](https://rickhigh.substack.com/p/architectural-pattern-selection-ccar) · [Podcast](https://rickhigh.substack.com/p/lesson-13-drawing-delegation-boundaries) |
| [1.4 · Orchestrator and Subagent Decomposition](notebooks/lesson-1.4-orchestrator-and-subagent-decomposition.ipynb) | Check that subagent assignments cover every task, then recover from a failure without repeating finished work. | Coming soon |
| [1.5 · Value-Based Architectural Decisions](notebooks/lesson-1.5-value-based-architectural-decisions.ipynb) | Compare designs on total cost and deadlines, and find which limit changes the decision. | Coming soon |
| [1.6 · Deployment Surface and Agent Runtime Selection](notebooks/lesson-1.6-deployment-surface-and-agent-runtime-selection.ipynb) | Choose where to run Claude and which software manages conversations when data must stay in the European Union. | Coming soon |

Select a notebook to read it on GitHub with its saved results. To change an example and run it again, follow the [setup steps](#run-the-notebooks).

New to the exam? Work through the notebooks in order. You can also start with any one of them, because each explains the terms it uses.

## Where these notebooks come from

[Spillwave Solutions](https://github.com/SpillwaveSolutions) is writing the study guide and publishing its lessons on [Substack](https://rickhigh.substack.com). The article explains the topic, and the notebook lets you work through the examples yourself. Some lessons also have a video or a podcast episode. The tables above link to each one when it is out. Some Substack posts need a subscription. The notebooks here do not.

The guide has 46 lessons in nine modules, numbered 0 to 8. Module 0 is the orientation: what the exam asks, how it is scored and how to plan your study. Modules 1 to 7 each cover the exam domain with the same number. Module 8 has a capstone and a practice exam. This repository has the notebooks for the modules released to date. Some notebooks mention a later lesson. If it is not in the tables, its notebook is not here yet, and you can finish the current exercise without it.

**These notebooks are drafts.** They will change as readers find problems and as the exam changes.

## Run the notebooks

You need Python 3.11 or newer. Installing the packages requires internet access. After that, the exercises run offline.

1. On this page, select **Code**, then **Download ZIP**. Extract the whole folder.
2. Open a terminal in the extracted folder, the one that contains this README.
3. Run the commands for your system.

   macOS or Linux:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r notebooks/requirements.txt jupyterlab
   python -m jupyter lab
   ```

   Windows, in PowerShell:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r notebooks\requirements.txt jupyterlab
   .\.venv\Scripts\python.exe -m jupyter lab
   ```

4. In JupyterLab, open the `notebooks` folder and double-click a lesson.
5. Under **Kernel**, choose **Restart Kernel and Run All Cells**. The first result should say `Run mode: offline replay (default)`, and the other cells should finish without errors.
6. Try your own input. In the Lesson 0.3 notebook, find Listing 0.3.4. Change `HOURS = 6` to `HOURS = 12`, predict the new schedule, and run all the cells again.

You can change other numbers too, but many cells check their results against the lesson with a line that starts with `assert`. If you see `AssertionError` after a change, your number no longer gives the result that line expects. The notebook is not broken. Undo the change, or download a fresh copy, to get the original back.

If you prefer Visual Studio Code, install its Python and Jupyter extensions, run every command above except the last one, and open the folder. Open a notebook, choose **Select Kernel** and pick the `.venv` environment.

If the first cell reports `No module named 'ccarp_settings'`, the notebook was moved away from its helper file. Keep `ccarp_settings.py` in the same folder as the notebooks.

## Call Claude yourself

This part is optional, and each call costs money. Each notebook has a section whose title starts with “Addendum”, with examples for the Claude API and the Claude Agent SDK. Without a key, the examples show saved results.

1. Install the two extra packages in the same environment: `python -m pip install -r notebooks/requirements-live.txt`. On Windows, start the command with `.\.venv\Scripts\python.exe`.
2. In the `notebooks` folder, copy [.env.example](notebooks/.env.example) to a new file named `.env`. A file browser may hide names that start with a dot.
3. In `.env`, put your key after `ANTHROPIC_API_KEY=` and change `CCARP_LIVE=0` to `CCARP_LIVE=1`. You can create a key in the [Claude Console](https://platform.claude.com/settings/keys). Set a low monthly spend limit there first.
4. Open a notebook, then restart the kernel and run all cells. To check your setup, start with Lesson 1.2, where Listing 1.2.6 should report the live mode. With live calls on, every notebook you run makes its own paid calls.

Keep `.env` private. Git ignores it in this repository. Never paste the key into a notebook, because a saved notebook keeps what you typed. To go back to saved results, change `CCARP_LIVE` to 0 and restart the kernel.

## Report a problem

If a result differs from the saved one, a step does not work or an explanation is unclear, [open an issue](https://github.com/SpillwaveSolutions/CCAR-P-companion-notebooks/issues/new). Name the lesson and the listing number, such as Listing 0.2.3, and say what you expected to see.

## About the exam facts

The notebooks follow version 1.1 of the exam guide, effective December 7, 2026, which lists 39 objectives. An earlier edition from November 2026 is also labeled version 1.1 but lists 38. Anthropic can change the exam, so read the current exam guide on Anthropic's certification page before you book.

This is an unofficial study guide. Anthropic did not write, review or endorse it. Claude and Anthropic are trademarks of Anthropic. The practice questions were written for this guide and are not official exam questions. The people, companies and score reports in the examples are fictional.

## License

You can reuse the code under the MIT License. You can share and adapt the explanations and practice questions under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), which requires credit to Spillwave Solutions and does not allow commercial use. See [LICENSE](LICENSE) for what each license covers. Text quoted from Anthropic and other sources belongs to its owners.
