"""Architecture generation — adapted from Vue frontend src/api/generator.js.

Author: 卡卡夫的 AI 探险
"""

from kakafu_novel.utils import llm
from kakafu_novel.utils import prompts


def generate_architecture(
    project: dict,
    api_config: dict,
    on_progress: callable = None,
) -> dict:
    """Generate novel architecture (core seed, character dynamics, world building, plot architecture)."""
    results = {
        "coreSeed": project.get("coreSeed", ""),
        "characterDynamics": project.get("characterDynamics", ""),
        "worldBuilding": project.get("worldBuilding", ""),
        "plotArchitecture": project.get("plotArchitecture", ""),
        "characterState": project.get("characterState", ""),
    }

    def _format_genre(genre) -> str:
        if isinstance(genre, list):
            return " / ".join(genre)
        return genre or ""

    params = {
        "title": project.get("title", ""),
        "topic": project.get("topic", ""),
        "genre": _format_genre(project.get("genre", "")),
        "language": project.get("language", "zh"),
        "channel": project.get("channel", "male"),
        "numberOfChapters": project.get("numberOfChapters", 10),
        "wordNumber": project.get("wordNumber", 2000),
        "userGuidance": project.get("userGuidance", ""),
    }

    def progress(msg: str, step: int = 0, total: int = 5):
        if on_progress:
            on_progress(msg, step, total)

    # Step 1: Core seed
    if not results["coreSeed"]:
        progress("Generating core seed...", 1, 5)
        results["coreSeed"] = llm.clean_response(
            llm.chat_completion(api_config, prompts.core_seed_prompt(params))
        )

    # Step 2: Character dynamics
    if not results["characterDynamics"]:
        progress("Generating character system...", 2, 5)
        results["characterDynamics"] = llm.clean_response(
            llm.chat_completion(api_config, prompts.character_dynamics_prompt({
                **params, "coreSeed": results["coreSeed"]
            }))
        )

    # Step 2.5: Character state
    if not results["characterState"] and results["characterDynamics"]:
        progress("Generating character state...", 2.5, 5)
        results["characterState"] = llm.clean_response(
            llm.chat_completion(api_config, prompts.character_state_prompt({
                "language": params["language"],
                "characterDynamics": results["characterDynamics"],
            }))
        )

    # Step 3: World building
    if not results["worldBuilding"]:
        progress("Building world...", 3, 5)
        results["worldBuilding"] = llm.clean_response(
            llm.chat_completion(api_config, prompts.world_building_prompt({
                **params, "coreSeed": results["coreSeed"]
            }))
        )

    # Step 4: Plot architecture
    if not results["plotArchitecture"]:
        progress("Designing plot architecture...", 4, 5)
        results["plotArchitecture"] = llm.clean_response(
            llm.chat_completion(api_config, prompts.plot_architecture_prompt({
                **params,
                "coreSeed": results["coreSeed"],
                "characterDynamics": results["characterDynamics"],
                "worldBuilding": results["worldBuilding"],
            }))
        )

    progress("Architecture generation complete!", 5, 5)
    project.update(results)
    project["architectureGenerated"] = True
    return project


def generate_architecture_with_save(
    project_path: str,
    api_config: dict,
    on_progress: callable = None,
) -> dict:
    """Generate architecture and save to file."""
    from kakafu_novel.utils import file_utils
    project = file_utils.load_project(project_path)
    project = generate_architecture(project, api_config, on_progress)
    file_utils.save_project(project, project_path)
    return project
